"""在独立 ChimeraX 进程中逐份重开 CXS，检查实际原料、相机与四个独立显隐开关。"""
import json
from pathlib import Path
import subprocess


def verify(work, root):
    """暂时移走本次 SDF、红点和伪键输入，并在独立进程里检查四个自包含会话。"""
    launcher = work / "verify-native.py"
    report_path = work / "reopening.json"
    report_path.unlink(missing_ok=True)
    (work / "reopen-error.txt").unlink(missing_ok=True)
    launcher.write_text(
        "from pathlib import Path\nimport runpy, traceback\n"
        f"work=Path({work.as_posix()!r})\n"
        f"source={Path(__file__).as_posix()!r}\n"
        "try:\n runpy.run_path(source)['inspect_sessions'](session, work)\n"
        "except BaseException:\n (work/'reopen-error.txt').write_text(traceback.format_exc(),encoding='utf8')\n raise\n",
        encoding="utf8")
    inputs = [work / f for f in ("h.sdf", "side.cmm", "main.cmm", "side.pb", "main.pb")]
    hidden = []
    try:
        for path in inputs:
            path.rename(path.with_suffix(".held-" + path.suffix[1:]))
            hidden.append(path)
        subprocess.run(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
                        str(root / "TOOLS/chimerax/run_chimerax.ps1"), "-CxcPath", str(launcher),
                        "-LogPrefix", str(work / "reopen")], check=True)
        error_path = work / "reopen-error.txt"
        if error_path.is_file():
            raise RuntimeError(error_path.read_text(encoding="utf8"))
        if not report_path.is_file():
            raise RuntimeError("ChimeraX 未生成本次会话重开记录")
        from PIL import Image
        import hashlib
        import numpy as np

        report = json.loads(report_path.read_text(encoding="utf8"))
        rgb_hashes = set()
        for panel in ("g", "h", "i"):
            with Image.open(work / (panel + ".png")) as first, Image.open(work / ("reopened-" + panel + ".png")) as reopened:
                rgb = np.asarray(first.convert("RGB")).astype(int)
                pixels = rgb.astype(np.uint8).tobytes()
                if first.size != (1620, 810) or reopened.convert("RGB").tobytes() != pixels or first.size != reopened.size:
                    raise ValueError("重开渲染与原生导出有像素差异：" + panel)
                red, green, blue = rgb.transpose(2, 0, 1)
                painted = int((rgb.min(2) < 225).sum())
                clashes = int(((red > 1.7 * green) & (red > 1.7 * blue) & (abs(green-blue) < 30)).sum())
                reference = int(((green > 1.4*red) & (blue > 1.4*red) & (abs(green-blue) < 40)).sum())
                predictions = {"g": (red > 1.2*green) & (green > 1.3*blue),
                               "h": (blue > 1.35*red) & (blue > 1.15*green),
                               "i": (red > 1.18*green) & (blue > 1.2*green) & (abs(red-blue)<65)}
                method = int(predictions[panel].sum())
                if painted < 10000 or method < 1000 or reference < 300 or (panel == "i") != (clashes > 80):
                    raise ValueError(f"{panel} 的结构像素、方法色、参考色或红点异常：{painted}, {method}, {reference}, {clashes}")
                report[panel]["rendered_pixels"] = dict(structure=painted, method=method, reference=reference, clash_red=clashes)
                report[panel]["reopened_rgb_sha256"] = hashlib.sha256(pixels).hexdigest()
                rgb_hashes.add(report[panel]["reopened_rgb_sha256"])
        if len(rgb_hashes) != 3:
            raise ValueError("三格的导出必须各自呈现对应姿态")
        report_path.write_text(json.dumps(report, indent=2), encoding="utf8")
    finally:
        for path in hidden:
            path.with_suffix(".held-" + path.suffix[1:]).rename(path)


def inspect_sessions(session, work):
    """读取 CXS 内真正的受体、五份 FAD、完整网格、各组原子对应关系和绘制可见性。"""
    from chimerax.core.commands import run
    import hashlib
    import itertools
    import numpy as np

    data = json.loads((work / "sources.json").read_text(encoding="utf8"))
    expected = np.load(work / "expected.npz", allow_pickle=False)
    report = {}
    for panel in ("initial", "g", "h", "i"):
        run(session, "close all")
        run(session, f'open "{(work / (panel + ".cxs")).as_posix()}"')
        run(session, "wait 2")
        models = {m.id[0]: m for m in session.models.list() if len(m.id) == 1}
        assert set(range(1, 16)) <= set(models), list(models)
        fields = {1:"receptor", 3:"gt", 4:"official", 5:"legacy", 6:"build", 8:"tuned"}
        for mid, field in fields.items():
            np.testing.assert_allclose(models[mid].atoms.scene_coords, expected[field], rtol=0, atol=0.00012)
        volume = models[2].data
        matrix = volume.full_matrix()
        assert matrix.shape == (238, 238, 238) and matrix.dtype.name == "float32"
        assert hashlib.sha256(matrix.tobytes()).hexdigest() == data["matrix_sha256"]
        np.testing.assert_allclose(volume.origin, data["map_origin"], atol=1e-6)
        np.testing.assert_allclose(volume.step, data["map_step"], atol=1e-6)
        np.testing.assert_allclose(models[2].scene_position.matrix, np.eye(4)[:3], atol=1e-6)
        # 从内嵌地图当前保留的等值三角面逐边重建坐标对，保证独立细棒网是同一份三维几何。
        from chimerax.markers.cmd import _masked_edges
        assert not models[2].display
        run(session, "show #2 models")
        run(session, "wait 2")
        surface = models[2].surfaces[0]
        assert abs(surface.level - data["contour"]) < 1e-7 and tuple(models[2].region[2]) == (1,1,1)
        assert not models[2].rendering_options.square_mesh and not models[2].rendering_options.mesh_lighting
        from chimerax.surface.zone import zoning
        zone = zoning(surface)
        assert zone is not None and abs(zone.distance - 2) < 1e-6
        np.testing.assert_allclose(zone.points, expected["gt"], atol=1e-4, rtol=0)
        local_vertices = surface.scene_position * surface.vertices
        def endpoints(a, b):
            return tuple(sorted((tuple(np.rint(10000*a).astype(int)), tuple(np.rint(10000*b).astype(int)))))
        surface_edges = {endpoints(local_vertices[u], local_vertices[v]) for u,v in _masked_edges(surface)}
        mesh_edges = {endpoints(a.scene_coord, b.scene_coord) for a,b in (link.atoms for link in models[15].bonds)}
        assert len(surface_edges) > 100 and mesh_edges == surface_edges, (len(mesh_edges), len(surface_edges))
        run(session, "hide #2 models")
        receptor_index = {a:i for i, a in enumerate(models[1].atoms)}
        ligand_index = {a:i for i, a in enumerate(models[6].atoms)}
        pair_lists = {}
        for group, mid in (("side", 11), ("main", 12), ("all", 7)):
            pairs = []
            for pb in models[mid].pseudobonds:
                a, b = pb.atoms
                if a.structure is models[1]:
                    a, b = b, a
                pairs.append((ligand_index[a], receptor_index[b]))
            needed = data["pairs"]["side"] + data["pairs"]["main"] if group == "all" else data["pairs"][group]
            assert sorted(pairs) == sorted(map(tuple, needed)), (panel, group, pairs)
            pair_lists[group] = len(pairs)
            if mid in (11, 12):
                xyz = expected["receptor"][sorted({j for _, j in pairs})]
                np.testing.assert_allclose(models[mid - 2].atoms.scene_coords, xyz, atol=1e-4, rtol=0)
        shown = sorted(k for k, m in models.items() if m.display)
        target = dict(initial=[1,3], g=[1,3,4,13,15], h=[1,3,8,13,15], i=[1,3,6,9,10,11,12,13,15])[panel]
        assert shown == target, (shown, target)
        camera = session.main_view.camera.position.matrix.tolist()
        if panel in ("h","i"):
            np.testing.assert_allclose(camera, report["g"]["camera"], atol=1e-6)
        # 从 CXS 对象重新读取实际键半径，覆盖可切换的两组侧链及隐藏的细网。
        checked_radii = {3: .18, 13: .105, 14: .105, 15: .043}
        if panel != "initial":
            checked_radii.update({1: .13, {"g":4, "h":8, "i":6}[panel]: .24})
        radii = {}
        for mid, radius in checked_radii.items():
            values = models[mid].bonds.radii
            assert len(values) > 0
            np.testing.assert_allclose(values, radius, atol=1e-6)
            radii[str(mid)] = float(values[0])
        np.testing.assert_allclose(models[15].atoms.colors[:,3]/255, .82, atol=1/255)
        np.testing.assert_allclose(models[15].bonds.colors[:,3]/255, .82, atol=1/255)
        if panel == "initial":
            run(session, f'save "{(work / "initial.png").as_posix()}" width 720 height 500 supersample 2')
        else:
            needed = {(f"C{c}", n, k) for segment in data["cartoon"] for c,n,k in segment}
            shown_cartoon = {(r.chain_id, r.number, r.ss_type) for r in models[1].residues if r.ribbon_display}
            assert shown_cartoon == needed, (shown_cartoon - needed, needed - shown_cartoon)
            optional = {(r.chain_id, r.number) for r in models[14].residues if r.ribbon_display}
            pocket = {(f"C{c}", n) for c,n in data["other"]}
            assert pocket <= optional | {(c,n) for c,n,_ in shown_cartoon}
            run(session, f'save "{(work / ("reopened-" + panel + ".png")).as_posix()}" width 1620 height 810 supersample 2')
            np.testing.assert_allclose(session.main_view.camera.field_width, data["field_width_A"], atol=0.001)
        report[panel] = dict(shown=shown, atom_counts={str(k): len(models[k].atoms) for k in fields},
                             map_shape=list(matrix.shape), map_sha256=data["matrix_sha256"],
                             map_origin=np.asarray(volume.origin).tolist(),
                             map_step=np.asarray(volume.step).tolist(), pairs=pair_lists, camera=camera,
                             mesh_edges=len(surface_edges), mesh_radius_A=float(models[15].bonds.radii[0]),
                             zone_radius_A=float(zone.distance), contour=float(surface.level),
                             field_width_A=float(session.main_view.camera.field_width) if panel != "initial" else None,
                             stick_radii_A=radii, mesh_opacity=int(models[15].bonds.colors[0,3]) / 255)
        if panel != "initial":
            report[panel]["cartoon_segments_C0"] = [[segment[0][1],segment[-1][1]] for segment in data["cartoon"]]
        if panel == "h":
            for name, selection in [("density-off", "#1,3,8,13"), ("mesh-only", "#15"), ("pose-only", "#8"),
                                    ("reference-only", "#3")]:
                run(session, "hide models")
                run(session, f"show {selection} models")
                run(session, "wait 2")
                run(session, f'save "{(work / (name + ".png")).as_posix()}" width 1620 height 810 supersample 2')
        if panel == "i":
            eyes = range(9, 16)
            for options in itertools.product((False, True), repeat=len(eyes)):
                for mid, enabled in zip(eyes, options):
                    run(session, f'{"show" if enabled else "hide"} #{mid} models')
                run(session, "wait 1")
                assert tuple(models[mid].visible for mid in eyes) == options
                for mid, expected_count in ((11,5),(12,9)):
                    if models[mid].visible:
                        assert len(models[mid]._shown_pbonds(models[mid].pseudobonds)) == expected_count
            report[panel]["independent_eye_states"] = 16
            report[panel]["eye_states_9_to_15"] = 2 ** len(eyes)
    (work / "reopening.json").write_text(json.dumps(report, indent=2), encoding="utf8")


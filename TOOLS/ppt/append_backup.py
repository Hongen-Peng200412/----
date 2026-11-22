"""将一次已构建的三批注候选页追加到 BACKUP。逐一核对旧页部件、原生渲染与新页图片后方可替换图集。

命令参数包含病例目录、单页候选、基准图集、预期 SHA 和验收工作目录。stage 生成并验证候选图集；publish 仅发布已有且仍与基准匹配的候选。
"""

import argparse
from copy import copy
from datetime import datetime,timezone
import hashlib
import json
from pathlib import Path
import os
import posixpath
import shutil
import subprocess
import sys
from zipfile import ZipFile, ZIP_DEFLATED

import numpy as np
from PIL import Image

PAPER=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(PAPER))
from TOOLS.ppt.deck import Deck, XML, P, R, comment_text, xml_bytes


def digest(raw):
    """取得容器部件或文件原始字节的 SHA-256。"""
    return hashlib.sha256(raw).hexdigest()


def image_receipt_keys(paths):
    """同页不同病例可以有同名 PNG；仅在重名时保留其直接父目录，返回图路径到收据名的对应。"""
    filenames=[p.name for p in paths]
    keys={p:(p.name if filenames.count(p.name)==1 else p.parent.name+"/"+p.name) for p in paths}
    assert len(set(keys.values()))==len(paths)
    return keys


def export_pages(work, manifests, name):
    """用 PowerPoint 自身以只读方式打开各图集，将明确指名的页导出为 1600 像素宽的 PNG。"""
    manifest=work/(name+".json")
    manifest.write_text(json.dumps(manifests,ensure_ascii=False),encoding="utf-8")
    subprocess.run(["powershell.exe","-NoProfile","-ExecutionPolicy","Bypass","-File",str(PAPER/"TOOLS/ppt/export_slide.ps1"),
                    "-ManifestPath",str(manifest),"-WidthPx","1600"],check=True)


def compare_pages(reference, observed):
    """比较全部像素；返回已验证相等的 RGB 像素数、尺寸与哈希。"""
    a=np.asarray(Image.open(reference).convert("RGB"))
    b=np.asarray(Image.open(observed).convert("RGB"))
    if not np.array_equal(a,b):
        raise ValueError(f"PowerPoint 导出与基准不同：{reference.name}，{observed.name}")
    return dict(width=a.shape[1],height=a.shape[0],rgb_pixels_different=0,raw_rgb_sha256=digest(a.tobytes()))


def append_page(deck, candidate, stable, picture_files, destination):
    """向现有幻灯片列表追加一份带 PNG、备注和现代批注的候选，保留已有作者部件原字节。"""
    source=Deck(deck)
    new=Deck(candidate)
    assert len(new.slides)==1 and stable in new.figures and stable not in source.figures
    page=len(source.slides)+1
    s=source.data
    add=new.data
    result=dict(s)
    slide=f"ppt/slides/slide{page}.xml"
    notes=f"ppt/notesSlides/notesSlide{page}.xml"
    cm,=new.slides[0].comments
    assert all(k not in s for k in (slide,notes,cm))
    assert new.slides[0].part=="ppt/slides/slide1.xml" and len(new.comments(cm))==3
    result[slide],result[notes]=add[new.slides[0].part],add["ppt/notesSlides/notesSlide1.xml"]
    # 图集的装订元数据仅追加新页面关联及新部件类型，已有页 XML、嵌入图片、备注及批注均不重新序列化。
    pres="ppt/presentation.xml"
    relation="ppt/_rels/presentation.xml.rels"
    types="[Content_Types].xml"
    props="docProps/app.xml"
    st=XML.fromstring(s[pres])
    pages=st.find(f"{{{P}}}sldIdLst")
    pid=str(1+max(int(n.get("id")) for n in pages))
    rel=XML.fromstring(s[relation])
    rid="rId"+str(1+max(int(r.get("Id")[3:]) for r in rel))
    XML.SubElement(pages,f"{{{P}}}sldId",id=pid,attrib={f"{{{R}}}id":rid})
    XML.SubElement(rel,rel[0].tag,Id=rid,Type=R+"/slide",Target=f"slides/slide{page}.xml")
    result[pres],result[relation]=xml_bytes(st),xml_bytes(rel)
    ct=XML.fromstring(s[types])
    tag=next(v.tag for v in ct if v.get("PartName"))
    listed={v.get("PartName"):v.get("ContentType") for v in XML.fromstring(add[types]) if v.get("PartName")}
    for dst,src in ((slide,new.slides[0].part),(notes,"ppt/notesSlides/notesSlide1.xml"),(cm,cm)):
        XML.SubElement(ct,tag,PartName="/"+dst,ContentType=listed["/"+src])
    result[types]=xml_bytes(ct)
    comments=XML.fromstring(add[cm])
    authors={v.get("id") for v in XML.fromstring(s["ppt/authors.xml"])}
    assert all(v.get("authorId") in authors for v in comments)
    for mark in comments.xpath('//*[local-name()="sldMk"]'):
        mark.set("sldId",pid)
    result[cm]=xml_bytes(comments)
    # 独立候选使用自己的媒体编号。按原 PNG 的全部字节为新页命名，并重定向新页自己的关系。
    photos={digest(p.read_bytes()):p for p in picture_files}
    image_keys=image_receipt_keys(picture_files)
    used={}
    relations=XML.fromstring(add["ppt/slides/_rels/slide1.xml.rels"])
    for r in relations:
        kind=r.get("Type").split("/")[-1]
        target=r.get("Target")
        if kind=="image":
            raw=add[posixpath.normpath(posixpath.join("ppt/slides",target))]
            sha=digest(raw)
            name=image_keys[photos[sha]]
            media=f"ppt/media/{stable}-{name.replace('/','-')}"
            assert media not in result
            result[media]=raw
            r.set("Target","../media/"+Path(media).name)
            used[name]=dict(member=media,sha256=sha)
        elif kind=="notesSlide":
            r.set("Target",f"../notesSlides/notesSlide{page}.xml")
        elif kind=="slideLayout":
            assert target=="../slideLayouts/slideLayout7.xml"
        else:
            assert kind=="comments"
    assert len(used)==len(photos)
    result[f"ppt/slides/_rels/slide{page}.xml.rels"]=xml_bytes(relations)
    notesrel=XML.fromstring(add["ppt/notesSlides/_rels/notesSlide1.xml.rels"])
    for r in notesrel:
        if r.get("Type").endswith("/slide"):
            r.set("Target",f"../slides/slide{page}.xml")
    result[f"ppt/notesSlides/_rels/notesSlide{page}.xml.rels"]=xml_bytes(notesrel)
    prop=XML.fromstring(s[props])
    for field in ("Slides","Notes"):
        node,=prop.xpath(f'/*/*[local-name()="{field}"]')
        assert int(node.text)==page-1
        node.text=str(page)
    heading,=prop.xpath('//*[local-name()="HeadingPairs"]/*')
    assert int(heading[-1][0].text)==page-1
    heading[-1][0].text=str(page)
    titles,=prop.xpath('//*[local-name()="TitlesOfParts"]/*')
    titles.set("size",str(len(titles)+1))
    texts=XML.fromstring(result[slide]).xpath('//*[local-name()="t"]/text()')
    XML.SubElement(titles,titles[0].tag).text=texts[0]
    result[props]=xml_bytes(prop)
    changed={pres,relation,types,props}
    assert {k for k,v in s.items() if v!=result[k]}==changed
    with ZipFile(deck) as previous, ZipFile(destination,"x",ZIP_DEFLATED,compresslevel=5) as output:
        output.comment=previous.comment
        for item in previous.infolist():
            output.writestr(copy(item),result[item.filename])
        for k in sorted(set(result)-set(s)):
            output.writestr(k,result[k])
    with ZipFile(destination) as output:
        assert not output.testzip() and len(output.namelist())==len(set(output.namelist())) and all(output.read(k)==v for k,v in result.items())
    final=Deck(destination)
    assert len(final.slides)==page and final.figures[stable].page==page and len(final.figures)==len(source.figures)+1
    for a,b in zip(source.slides,final.slides):
        assert (a.part,a.names,a.comments)==(b.part,b.names,b.comments)
    assert [comment_text(v) for v in final.comments(cm)][0]=="@@"+stable
    note=" ".join(XML.fromstring(result[notes]).xpath('//*[local-name()="t"]/text()'))
    assert "ENGLISH:" in note and any("\u4e00"<=c<="\u9fff" for c in note)
    return dict(stable_figure=stable,page=page,source_page_numbers_before=page-1,source_sha256_before=digest(deck.read_bytes()),
                published_sha256=digest(destination.read_bytes()),standalone_candidate_sha256=digest(candidate.read_bytes()),
                scientific_images=used,existing_members_unchanged={k:digest(v) for k,v in s.items() if k not in changed},
                append_only_global_metadata=sorted(changed),new_members=sorted(set(result)-set(s)),notes_copied_from_candidate_verbatim=True)


def publish_verified(deck, staged, backup, old_sha, new_sha):
    """把已验收的新图集发布到 deck。若替换已经成功，核对旧版备份后直接进入重开与收据步骤。"""
    current_sha = digest(deck.read_bytes())
    if current_sha == new_sha:
        if not backup.is_file() or digest(backup.read_bytes()) != old_sha:
            raise ValueError("图集已更新，但本次旧版备份与发布基准不符。")
        return
    if current_sha != old_sha or not staged.is_file() or digest(staged.read_bytes()) != new_sha:
        raise ValueError("正式图集或暂存图集与本次发布收据不符。")
    # 若上次复制备份时中断，只从仍匹配旧 SHA 的正式文件重新取原字节。
    if not backup.is_file() or digest(backup.read_bytes()) != old_sha:
        shutil.copy2(deck, backup)
    if digest(backup.read_bytes()) != old_sha or digest(deck.read_bytes()) != old_sha:
        raise ValueError("替换前旧版图集发生变化。")
    os.replace(staged, deck)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("图集验收依赖 Python 断言，请用普通模式运行。")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=("stage","publish"))
    parser.add_argument("--figure",type=Path,required=True,help="本病例图代码目录，含 figure.json。")
    parser.add_argument("--candidate",type=Path,required=True,help="本病例已正式构建的单页候选 PPTX。")
    parser.add_argument("--deck",type=Path,required=True,help="本次授权追加的既有图集。")
    parser.add_argument("--baseline-sha",required=True,help="本次独占追加时的既有图集 SHA-256。")
    parser.add_argument("--work",type=Path,required=True,help="两阶段共用的核验临时目录。")
    parser.add_argument("--png",type=Path,nargs="+",required=True,help="候选页实际采用的逐张 PNG。")
    args=parser.parse_args()
    fig,candidate,deck,work=(p.resolve() for p in (args.figure,args.candidate,args.deck,args.work))
    stable,=json.loads((fig/"figure.json").read_text(encoding="utf-8"))["figures"]
    work.mkdir(parents=True,exist_ok=True)
    staged=work/"verified.pptx"
    report_path=work/"publication.json"
    if args.action=="stage":
        assert digest(deck.read_bytes())==args.baseline_sha
        if any(work.iterdir()):
            raise FileExistsError("请为本次待发布页面指定空的验收目录。")
        report=append_page(deck,candidate,stable,args.png,staged)
        page=report["page"]
        manifests=[]
        for path,indices,prefix in ((deck,range(1,page),"original"),(staged,range(1,page+1),"staged"),(candidate,[1],"single")):
            manifests.append(dict(path=str(path),slides=[dict(page=i,output=str(work/f"{prefix}-{i}.png")) for i in indices]))
        export_pages(work,manifests,"stage_exports")
        for i in range(1,page+1):
            compare_pages(work/(f"original-{i}.png" if i<page else "single-1.png"),work/f"staged-{i}.png")
        assert digest(deck.read_bytes())==args.baseline_sha
        report.update(presentation=deck.name,created_utc=datetime.now(timezone.utc).isoformat())
        report_path.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    else:
        report=json.loads(report_path.read_text(encoding="utf-8"))
        assert report["source_sha256_before"]==args.baseline_sha and report["stable_figure"]==stable
        assert report["standalone_candidate_sha256"]==digest(candidate.read_bytes())
        assert {key:digest(p.read_bytes()) for p,key in image_receipt_keys(args.png).items()}=={k:v["sha256"] for k,v in report["scientific_images"].items()}
        publish_verified(deck, staged, work/"previous.pptx", args.baseline_sha, report["published_sha256"])
        page=report["page"]
        export_pages(work,[dict(path=str(deck),slides=[dict(page=i,output=str(work/f"official-{i}.png")) for i in range(1,page+1)])],"published_exports")
        report["read_only_powerpoint_exports"]=[dict(page=i,reference="previous formal page" if i<page else "independent one-slide candidate",
            **compare_pages(work/(f"original-{i}.png" if i<page else "single-1.png"),work/f"official-{i}.png")) for i in range(1,page+1)]
        assert digest(deck.read_bytes())==report["published_sha256"]
        shutil.copy2(work/f"official-{page}.png",fig/"publication.png")
        report.update(official_page_png="publication.png",official_page_png_sha256=digest((fig/"publication.png").read_bytes()),
                      reopened_official_utc=datetime.now(timezone.utc).isoformat())
        (fig/"publication.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(stable,report["page"],report["published_sha256"])

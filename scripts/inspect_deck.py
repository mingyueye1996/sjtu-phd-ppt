"""List slides in presentation order, including hidden slides and native solid fills."""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
from posixpath import join, normpath
from zipfile import ZipFile
import xml.etree.ElementTree as ET

NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}


def describe(path):
    with ZipFile(path) as archive:
        presentation = ET.fromstring(archive.read("ppt/presentation.xml"))
        relationships = ET.fromstring(archive.read("ppt/_rels/presentation.xml.rels"))
        targets = {item.get("Id"): item.get("Target") for item in relationships}
        pages = []
        fills = Counter()
        for node in presentation.findall("p:sldIdLst/p:sldId", NS):
            target = targets[node.get("{%s}id" % NS["r"])]
            part = normpath(join("ppt", target)).lstrip("/")
            slide = ET.fromstring(archive.read(part))
            hidden = slide.get("show", "1") in {"0", "false", "off"}
            labels = []
            for shape in slide.findall(".//p:sp", NS):
                label = "".join(t.text or "" for t in shape.findall("p:txBody/a:p/a:r/a:t", NS))
                if label.strip() and not label.strip().isdigit():
                    labels.append(label.strip())
            pages.append((hidden, labels[0] if labels else "（检查版式中的标题）"))
            for selector in (".//p:spPr/a:solidFill/a:srgbClr", ".//a:tcPr/a:solidFill/a:srgbClr"):
                fills.update(n.get("val", "").upper() for n in slide.findall(selector, NS))
        return pages, fills


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("pptx", type=Path)
    pages, fills = describe(parser.parse_args().pptx)
    hidden = sum(flag for flag, _ in pages)
    print(f"正文 {len(pages)-hidden} 页，隐藏 {hidden} 页")
    for i, (flag, title) in enumerate(pages, 1):
        print(f"{i:02d}  {'隐藏' if flag else '正文'}  {title}")
    print("原生实心填充（含数据图形，主题色需另查）")
    print("  ".join(f"#{color} × {count}" for color, count in fills.most_common()))

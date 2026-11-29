"""Post-process footers for WPS compatibility per toc.md:
- Roman-section footer instrText gets 'PAGE \\* ROMAN \\* MERGEFORMAT'
- Arabic-section footer instrText gets 'PAGE \\* arabic \\* MERGEFORMAT'
- Remove empty <w:pgNumType/> from document.xml
docx-js emits separate footer XML files per section (footer2 = TOC section,
footer3 = body section, in creation order). We patch by inspecting which
section references which footer via document.xml order.
"""
import re
import shutil
import zipfile

SRC = "/home/z/my-project/download/Buildathon_Track_Selection_Report.docx"
TMP = "/home/z/my-project/scripts/report_build/_patched.docx"

with zipfile.ZipFile(SRC) as z:
    names = z.namelist()
    data = {n: z.read(n) for n in names}

doc = data["word/document.xml"].decode("utf-8")

# 1. Remove empty pgNumType (cover section artifact)
before = doc.count("<w:pgNumType/>")
doc = doc.replace("<w:pgNumType/>", "")
print(f"Removed {before} empty <w:pgNumType/> elements")

# 2. Determine footer order: sectPr blocks appear in document order:
#    section1 (cover, no footer ref), section2 (TOC, roman), section3 (body, arabic)
sect_prs = re.findall(r"<w:sectPr.*?</w:sectPr>", doc, re.S)
print(f"Found {len(sect_prs)} sectPr blocks")
footer_refs = []  # (footer rId, fmt) in section order
for i, sp in enumerate(sect_prs):
    fmt = None
    m = re.search(r'<w:pgNumType[^>]*w:fmt="([^"]+)"', sp)
    if m:
        fmt = m.group(1)
    refs = re.findall(r'<w:footerReference[^>]*r:id="(rId\d+)"', sp)
    footer_refs.append((i, fmt, refs))
    print(f"  section {i}: fmt={fmt} footerRefs={refs}")

# Map rId -> footer file via document.xml.rels
rels = data["word/_rels/document.xml.rels"].decode("utf-8")
rid_to_target = dict(re.findall(r'Id="(rId\d+)"[^>]*Target="([^"]+)"', rels))

def patch_footer(fname, fmt_switch):
    key = "word/" + fname
    xml = data[key].decode("utf-8")
    # docx-js emits instrText containing PAGE (may be split into runs); patch any bare PAGE instruction
    new_xml, n = re.subn(
        r"(<w:instrText[^>]*>)\s*PAGE\s*(</w:instrText>)",
        rf"\1 PAGE \\* {fmt_switch} \\* MERGEFORMAT \2",
        xml,
    )
    if n == 0:
        # instrText may be like ' PAGE ' with xml:space preserve; try looser
        new_xml, n = re.subn(
            r"(<w:instrText[^>]*>)([^<]*\bPAGE\b[^<]*)(</w:instrText>)",
            rf"\1 PAGE \\* {fmt_switch} \\* MERGEFORMAT \3",
            xml,
        )
    data[key] = new_xml.encode("utf-8")
    print(f"  patched {fname} with \\* {fmt_switch} ({n} fields)")

for i, fmt, refs in footer_refs:
    for rid in refs:
        target = rid_to_target.get(rid, "")
        fname = target.split("/")[-1]
        if fmt == "upperRoman":
            patch_footer(fname, "ROMAN")
        elif fmt == "decimal":
            patch_footer(fname, "arabic")
        else:
            print(f"  section {i} footer {target}: no explicit fmt, leaving unchanged")

data["word/document.xml"] = doc.encode("utf-8")

with zipfile.ZipFile(TMP, "w", zipfile.ZIP_DEFLATED) as z:
    for n, d in data.items():
        z.writestr(n, d)
shutil.move(TMP, SRC)
print("Footer patch complete:", SRC)

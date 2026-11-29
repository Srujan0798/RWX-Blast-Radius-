"""Dedupe TOC placeholder entries: add_toc_placeholders.py can leave a
malformed first entry duplicated before the complete one. Among consecutive
TOC1/TOC2/TOC3 paragraphs with identical visible text, keep only the last.
"""
import re
import shutil
import zipfile

SRC = "/home/z/my-project/download/Buildathon_Track_Selection_Report.docx"
TMP = "/home/z/my-project/scripts/report_build/_dedup.docx"

with zipfile.ZipFile(SRC) as z:
    data = {n: z.read(n) for n in z.namelist()}

doc = data["word/document.xml"].decode("utf-8")

paras = re.findall(r"<w:p\b.*?</w:p>", doc, re.S)
toc_blocks = []
for p in paras:
    if re.search(r'w:pStyle w:val="TOC[123]"', p):
        txt = "".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", p))
        toc_blocks.append((p, txt.strip()))

print(f"TOC paragraphs found: {len(toc_blocks)}")
kept = []
removed = 0
for p, txt in toc_blocks:
    dup = False
    if kept and txt:
        kp, ktxt = kept[-1]
        if txt == ktxt:
            dup = True
        elif txt.startswith(ktxt) and txt[len(ktxt):].isdigit() \
                and kp.count("PAGEREF") > 0 and p.count("PAGEREF") == 0:
            dup = True
    if dup:
        removed += 1
        print(f"  removed duplicate entry: {txt[:60]}")
        doc = doc.replace(p, "", 1)
        continue
    kept.append((p, txt))

data["word/document.xml"] = doc.encode("utf-8")
with zipfile.ZipFile(TMP, "w", zipfile.ZIP_DEFLATED) as z:
    for n, d in data.items():
        z.writestr(n, d)
shutil.move(TMP, SRC)
print(f"Dedupe complete: removed {removed} duplicate(s)")

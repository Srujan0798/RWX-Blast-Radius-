#!/usr/bin/env python3
"""Patch footer PAGE fields with explicit format switches (WPS compat) and
remove empty <w:pgNumType/> from cover section."""
import sys, re, zipfile, shutil
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"

path = sys.argv[1]
zin = zipfile.ZipFile(path)
items = {n: zin.read(n) for n in zin.namelist()}
zin.close()

doc = items["word/document.xml"].decode("utf-8")
doc_patched = doc.replace("<w:pgNumType/>", "")

rels = ET.fromstring(items["word/_rels/document.xml.rels"])
relmap = {rel.get("Id"): rel.get("Target") for rel in rels}

root = ET.fromstring(items["word/document.xml"])
roman_targets, arabic_targets = set(), set()
for sect in root.iter(W + "sectPr"):
    pg = sect.find(W + "pgNumType")
    fmt = pg.get(W + "fmt") if pg is not None else None
    for fr in sect.findall(W + "footerReference"):
        rid = fr.get(R + "id")
        target = relmap.get(rid)
        if not target:
            continue
        fname = "word/" + target.lstrip("/")
        if fmt == "upperRoman":
            roman_targets.add(fname)
        elif fmt == "decimal":
            arabic_targets.add(fname)

def patch_footer(name, switch):
    x = items[name].decode("utf-8")
    x = re.sub(r"(<w:instrText[^>]*>)\s*PAGE\s*(</w:instrText>)",
               r"\1 PAGE \\* " + switch + r" \\* MERGEFORMAT \2", x)
    items[name] = x.encode("utf-8")

for n in roman_targets:
    if n in items:
        patch_footer(n, "ROMAN")
for n in arabic_targets:
    if n in items:
        patch_footer(n, "arabic")

items["word/document.xml"] = doc_patched.encode("utf-8")
tmp = path + ".tmp"
zout = zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED)
for n, d in items.items():
    zout.writestr(n, d)
zout.close()
shutil.move(tmp, path)
print("Roman footers:", sorted(roman_targets))
print("Arabic footers:", sorted(arabic_targets))
print("pgNumType empty tags removed:", doc.count("<w:pgNumType/>"))

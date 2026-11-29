#!/usr/bin/env python3
"""Remove the duplicate first TOC entry that add_toc_placeholders leaves inside
the field-start paragraph (the hyperlink copy before the plain placeholder list)."""
import sys, re, zipfile, shutil

path = sys.argv[1]
zin = zipfile.ZipFile(path)
items = {n: zin.read(n) for n in zin.namelist()}
zin.close()

x = items["word/document.xml"].decode("utf-8")

# Locate the TOC field paragraph: begin + instrText TOC + separate ... </w:p>
# Within that paragraph, drop the <w:hyperlink ...>...</w:hyperlink> block.
pat = re.compile(
    r'(<w:fldChar w:fldCharType="separate"/></w:r>)(<w:hyperlink .*?</w:hyperlink>)',
    re.S,
)
m = pat.search(x)
if not m:
    print("No duplicate hyperlink entry found after TOC separate - nothing to do")
    sys.exit(0)
removed = m.group(2)
x = x[:m.start(2)] + x[m.end(2):]

items["word/document.xml"] = x.encode("utf-8")
tmp = path + ".tmp"
zout = zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED)
for n, d in items.items():
    zout.writestr(n, d)
zout.close()
shutil.move(tmp, path)
print("Removed duplicate TOC hyperlink entry (", removed[:80], "... )")

#!/usr/bin/env python3
"""Extract Next.js flight (RSC) payload from joinbuilders.org HTML pages.

Usage: extract_flight.py <html_file> <out_file>
Writes the concatenated, unescaped flight stream to out_file and prints
a quick structural summary (chunk ids found, byte sizes).
"""
import json
import re
import sys


def extract(html: str) -> str:
    # Flight chunks appear as: self.__next_f.push([1,"...string..."])
    pat = re.compile(r'self\.__next_f\.push\((\[.*?\])\)\s*;?\s*</script>', re.S)
    out = []
    for m in re.finditer(r'self\.__next_f\.push\(', html):
        start = m.end()
        # Find the matching bracket for the push argument
        depth = 0
        i = start
        instr = False
        esc = False
        while i < len(html):
            c = html[i]
            if instr:
                if esc:
                    esc = False
                elif c == '\\':
                    esc = True
                elif c == '"':
                    instr = False
            else:
                if c == '"':
                    instr = True
                elif c == '[':
                    depth += 1
                elif c == ']':
                    depth -= 1
                    if depth == 0:
                        break
            i += 1
        arg = html[start:i + 1]
        try:
            arr = json.loads(arg)
        except json.JSONDecodeError:
            continue
        # arr is typically [1, "escaped string"]
        if len(arr) >= 2 and isinstance(arr[1], str):
            out.append(arr[1])
        elif len(arr) >= 2 and isinstance(arr[1], dict):
            out.append(json.dumps(arr[1]))
    return ''.join(out)


def main():
    src, dst = sys.argv[1], sys.argv[2]
    html = open(src, encoding='utf-8', errors='replace').read()
    stream = extract(html)
    open(dst, 'w', encoding='utf-8').write(stream)
    print(f"{src}: extracted {len(stream)} chars of flight stream -> {dst}")
    # Flight format lines look like:  <chunkid>:<json>  or  <chunkid>:T<text>, ...
    ids = re.findall(r'(?m)^([0-9a-f]+):', stream)
    print(f"chunk ids: {len(ids)}; unique: {len(set(ids))}")


if __name__ == '__main__':
    main()

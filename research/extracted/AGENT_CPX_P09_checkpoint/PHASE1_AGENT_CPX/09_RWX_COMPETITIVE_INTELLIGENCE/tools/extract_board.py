"""Extract the embedded track JSON objects from a saved official page (Next.js RSC payload). Read-only; no requests."""
import json, re, sys
def extract(path):
    h = open(path, encoding="utf-8").read()
    # the payload is a JS string literal with \" escapes; undo one level
    u = h.replace('\\\\"', '\u0000').replace('\\"', '"').replace('\u0000', '\\"')
    dec = json.JSONDecoder(); out = {}
    for m in re.finditer(r'\{"key":"([a-z0-9-]+)","open"', u):
        try:
            obj, _ = dec.raw_decode(u, m.start())
        except json.JSONDecodeError:
            continue
        out.setdefault(obj["key"], obj)
    return out
if __name__ == "__main__":
    o = extract(sys.argv[1])
    for k, v in o.items():
        print(k, {kk: (len(vv) if isinstance(vv, list) else vv) for kk, vv in v.items() if kk != "tie_rule"})
    if len(sys.argv) > 2:
        json.dump(o, open(sys.argv[2], "w"), indent=1, ensure_ascii=False)

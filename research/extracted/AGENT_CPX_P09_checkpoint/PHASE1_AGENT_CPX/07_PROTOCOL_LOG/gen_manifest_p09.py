"""Regenerate MANIFEST.json (read-only walk + write of MANIFEST.json only). Keeps the original protocol tag of existing files; marks changed files as updated in the current protocol (unchanged files keep their previous tag)."""
import hashlib, json, os, datetime
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
old = json.load(open(os.path.join(root, "07_PROTOCOL_LOG/MANIFEST_P08_v1.0.json")))
prev = {f["path"]: f for f in old["files"]}
files = []
for d, _, fs in os.walk(root):
    for n in fs:
        p = os.path.relpath(os.path.join(d, n), root)
        if p == "MANIFEST.json" or "__pycache__" in p: continue
        b = open(os.path.join(root, p), "rb").read(); h = hashlib.sha256(b).hexdigest()
        if p in prev:
            tag = prev[p]["protocol"].split(" (")[0]
            tag = prev[p]["protocol"] if prev[p]["sha256"] == h else f"{tag} (updated P09)"
        else:
            tag = "P09"
        files.append({"path": p, "bytes": len(b), "sha256": h, "protocol": tag})
files.sort(key=lambda f: f["path"])
m = {"agent_id": "CPX", "specialization": "Empirical Verification & Proof-of-Work", "track": "RWX Blast Radius",
     "protocols_completed": ["P01", "P02", "P03", "P04", "P05", "P06", "P07", "P08", "P09"], "dossier_version": "P09 v1.0",
     "generated_utc": datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%MZ"),
     "previous_manifest": "07_PROTOCOL_LOG/MANIFEST_P08_v1.0.json", "file_count": len(files), "files": files}
json.dump(m, open(os.path.join(root, "MANIFEST.json"), "w"), indent=1, ensure_ascii=False)
print(m["file_count"], m["generated_utc"])

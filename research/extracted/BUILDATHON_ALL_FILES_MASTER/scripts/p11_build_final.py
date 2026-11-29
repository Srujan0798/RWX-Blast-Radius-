# -*- coding: utf-8 -*-
"""P11 builder: AGENT_A1..A7_PHASE1_FINAL archives.

Assembles the canonical P11 §13 structure from the preserved A1 dossier (P01-P10),
writes the P11 layer (per-agent profiles/verdicts, consolidated sourcebook, Phase 2
handoff, registers), generates MANIFEST.json + SHA256SUMS.txt, seals ZIPs into
/home/z/my-project/download/, and runs integrity validation.
"""
import os, sys, json, hashlib, shutil, zipfile, datetime, re
from datetime import timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import p11_content_core as CORE
import p11_content_phase2 as P2

SRC = "/home/z/my-project/download/PHASE1_AGENT_A1"
BUILD_ROOT = "/home/z/my-project/build_p11"
OUT = "/home/z/my-project/download"

# canonical dir <- source dir  (source dirs are copied whole; nothing is dropped)
DIR_MAP = {
    "02_OFFICIAL_COMPETITION_INTELLIGENCE/RWX_OFFICIAL_INTELLIGENCE": "08_RWX_OFFICIAL_INTELLIGENCE",
    "02_OFFICIAL_COMPETITION_INTELLIGENCE/COMPETITION_WIDE_INTELLIGENCE_HISTORICAL_P02": "08_OFFICIAL_COMPETITION_INTELLIGENCE",
    "02_OFFICIAL_COMPETITION_INTELLIGENCE/SOURCES_AND_SNAPSHOTS": "01_OFFICIAL_SOURCES",
    "03_COMPETITIVE_INTELLIGENCE/RWX_COMPETITIVE_INTELLIGENCE": "09_RWX_COMPETITIVE_INTELLIGENCE",
    "03_COMPETITIVE_INTELLIGENCE/INTELLIGENCE_RECORDS": "04_INTELLIGENCE_RECORDS",
    "04_CAPABILITY_AND_RESOURCE_MAPPING/RWX_CAPABILITY_AND_RESOURCE_MAPPING": "10_RWX_CAPABILITY_AND_RESOURCE_MAPPING",
    "04_CAPABILITY_AND_RESOURCE_MAPPING/CAPABILITY_CONTEXT": "02_CAPABILITY_CONTEXT",
    "05_RESEARCH_AND_ALGORITHMS/RWX_RESEARCH_AND_ALGORITHM_INTELLIGENCE": "11_RWX_RESEARCH_AND_ALGORITHM_INTELLIGENCE",
    "06_AGENTIC_HARNESS_ARCHITECTURE/AGENTIC_HARNESS_AND_ORCHESTRATION": "12_AGENTIC_HARNESS_AND_ORCHESTRATION",
    "07_WINNING_TECHNICAL_ARCHITECTURE/RWX_WINNING_ARCHITECTURES": "13_RWX_WINNING_ARCHITECTURES",
    "08_INTEGRATED_SYSTEM_DESIGN/INTEGRATED_RWX_SYSTEM_ARCHITECTURE": "14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE",
    "09_EXPERIMENTAL_VALIDATION/RWX_EXPERIMENTAL_VALIDATION": "15_RWX_EXPERIMENTAL_VALIDATION",
    "10_ADVERSARIAL_AUDIT/RWX_ADVERSARIAL_AND_RED_TEAM": "16_RWX_ADVERSARIAL_AND_RED_TEAM",
    "12_SOURCE_AND_EVIDENCE/METHODOLOGY": "03_RESEARCH_METHODOLOGY",
}

FILE_MAP = {
    "13_DECISIONS_AND_RISKS/DECISIONS.md": "05_DECISION_LEDGER/DECISIONS.md",
    "13_DECISIONS_AND_RISKS/RISKS.md": "06_RISK_REGISTER/RISKS.md",
    "13_DECISIONS_AND_RISKS/FMEA.csv": "16_RWX_ADVERSARIAL_AND_RED_TEAM/11_FMEA_REGISTER.csv",
    "13_DECISIONS_AND_RISKS/DISAGREEMENTS.md": "16_RWX_ADVERSARIAL_AND_RED_TEAM/14_COUNCIL_DISAGREEMENT_REGISTER.md",
    "12_SOURCE_AND_EVIDENCE/SOURCE_REGISTER.csv": "01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv",
    "01_PROTOCOL_HISTORY/EXECUTION_HISTORY.md": "07_PROTOCOL_LOG/EXECUTION_HISTORY.md",
}

HANDOFF = {
    "11_PHASE2_ENGINEERING_HANDOFF/ENVIRONMENT_SETUP.md": P2.ENV_SETUP,
    "11_PHASE2_ENGINEERING_HANDOFF/STARTER_INSPECTION_PLAN.md": P2.STARTER_INSPECTION,
    "11_PHASE2_ENGINEERING_HANDOFF/BASELINE_REPRODUCTION.md": P2.BASELINE_REPRO,
    "11_PHASE2_ENGINEERING_HANDOFF/IMPLEMENTATION_SEQUENCE.md": P2.IMPL_SEQUENCE,
    "11_PHASE2_ENGINEERING_HANDOFF/AGENT_ALLOCATION.md": P2.AGENT_ALLOCATION,
    "11_PHASE2_ENGINEERING_HANDOFF/VALIDATION_GATES.md": P2.VALIDATION_GATES,
    "11_PHASE2_ENGINEERING_HANDOFF/TASK_DAG.md": P2.TASK_DAG,
    "11_PHASE2_ENGINEERING_HANDOFF/SUBMISSION_CHECKLIST.md": P2.SUBMISSION_CHECKLIST,
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def build_agent(agent_id):
    root = os.path.join(BUILD_ROOT, "AGENT_%s_PHASE1_FINAL" % agent_id)
    if os.path.exists(root):
        shutil.rmtree(root)
    os.makedirs(root)

    # 00_AGENT_PROFILE
    prof = os.path.join(root, "00_AGENT_PROFILE")
    os.makedirs(prof, exist_ok=True)
    if CORE.AGENTS[agent_id]["holder"]:
        for fn in ("IDENTITY.md", "RESPONSIBILITIES.md", "RESEARCH_CHARTER.md"):
            shutil.copy2(os.path.join(SRC, "00_AGENT_PROFILE", fn), os.path.join(prof, fn))
    else:
        w(os.path.join(prof, "IDENTITY.md"), CORE.fill(CORE.IDENTITY_TMPL, agent_id))
        w(os.path.join(prof, "RESPONSIBILITIES.md"),
          CORE.fill(CORE.RESPONSIBILITIES_TMPL, agent_id).replace("__MAPS__", CORE.AGENTS[agent_id]["maps_to_ag"]))
        w(os.path.join(prof, "RESEARCH_CHARTER.md"), CORE.fill(CORE.CHARTER_TMPL, agent_id))
    w(os.path.join(prof, "COMPLETION_STATUS.md"), CORE.build_completion_status(agent_id))

    # 01_PROTOCOL_HISTORY
    CORE.write_protocol_history(root, agent_id)

    # canonical dir copies
    for dst, src in DIR_MAP.items():
        shutil.copytree(os.path.join(SRC, src), os.path.join(root, dst))

    # canonical file copies
    for dst, src in FILE_MAP.items():
        os.makedirs(os.path.dirname(os.path.join(root, dst)), exist_ok=True)
        shutil.copy2(os.path.join(SRC, src), os.path.join(root, dst))

    # 02 sourcebook
    w(os.path.join(root, "02_OFFICIAL_COMPETITION_INTELLIGENCE", "P11_CONSOLIDATED_SOURCEBOOK.md"),
      P2.SOURCEBOOK.replace("__AGENT__", agent_id))

    # 11 handoff
    for rel, text in HANDOFF.items():
        w(os.path.join(root, rel), text)

    # 12 evidence + license
    w(os.path.join(root, "12_SOURCE_AND_EVIDENCE", "EVIDENCE_REGISTER.csv"), P2.EVIDENCE_REGISTER)
    w(os.path.join(root, "12_SOURCE_AND_EVIDENCE", "LICENSE_AUDIT.md"), P2.LICENSE_AUDIT)

    # 13 corrections index
    w(os.path.join(root, "13_DECISIONS_AND_RISKS", "CORRECTIONS_INDEX.md"), P2.CORRECTIONS_INDEX)

    # root docs
    w(os.path.join(root, "README.md"), CORE.fill(CORE.README_TMPL, agent_id))
    w(os.path.join(root, "EXECUTIVE_SUMMARY.md"), CORE.fill(CORE.EXEC_SUMMARY_TMPL, agent_id))
    return root


def quality_gate(root):
    problems = []
    all_files = []
    for dp, _dns, fns in os.walk(root):
        for fn in fns:
            all_files.append(os.path.join(dp, fn))
    # empty files
    empties = [p for p in all_files if os.path.getsize(p) == 0]
    if empties:
        problems.append("EMPTY FILES: " + ", ".join(os.path.relpath(p, root) for p in empties))
    # leftover template tokens in generated + dossier text files
    tokens = re.compile(r"__AGENT__|__LANE__|__VERDICT|__STRONGEST__|__REJECTED__|__UNCERTAINTY__|__EXPERIMENT__|__ARCH__|__BACKUP__|__RISKS__|__CONF__|__PROVENANCE__|__AUDIT_ROWS__|__MAPS__|__ROLES__|__DATE__")
    # NOTE: the bare word PLACEHOLDER is a legitimate term in the council risk register
    # (R-007 'PLACEHOLDER OR TEMPLATE LEAKAGE...'), so it is not scanned as a token.
    pat_ph = re.compile(r"\bTODO\b|\bFIXME\b|\bXXX\b|【|____|\bTO_BE_COMPLETED\b")
    pat_secret = re.compile(r"sk-[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}|BEGIN [A-Z ]*PRIVATE KEY|-----BEGIN|api[_-]?key\s*[=:]\s*['\"][A-Za-z0-9]{16,}", re.I)
    hits = []
    for p in all_files:
        if not p.endswith((".md", ".csv", ".json", ".txt", ".py", ".html")):
            continue
        rel = os.path.relpath(p, root)
        try:
            text = open(p, encoding="utf-8", errors="ignore").read()
        except Exception:
            continue
        for m in tokens.finditer(text):
            hits.append(("TEMPLATE_TOKEN", rel, m.group(0)))
        # placeholder/secret scan: skip verbatim external evidence (snapshots + kit)
        if rel.startswith(("02_OFFICIAL_COMPETITION_INTELLIGENCE/SOURCES_AND_SNAPSHOTS/",)):
            continue
        for m in pat_ph.finditer(text):
            hits.append(("PLACEHOLDER", rel, m.group(0)))
        for m in pat_secret.finditer(text):
            hits.append(("SECRET?", rel, m.group(0)))
    for kind, rel, frag in hits:
        problems.append("%s in %s: %s" % (kind, rel, frag))
    return problems


def seal(root, agent_id):
    # manifest over all files except MANIFEST.json itself
    files = []
    total = 0
    for dp, _dns, fns in os.walk(root):
        for fn in sorted(fns):
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, root)
            if rel == "MANIFEST.json":
                continue
            st = os.stat(p)
            files.append({"path": rel, "bytes": st.st_size, "sha256": sha256(p),
                          "modified_utc": datetime.datetime.fromtimestamp(st.st_mtime, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")})
            total += st.st_size
    problems = quality_gate(root)
    manifest = {
        "manifest_version": "1.1",
        "agent": agent_id,
        "agent_lane": CORE.AGENTS[agent_id]["lane"],
        "protocol": "P11",
        "phase": "Phase 1 - Final Consolidation",
        "mission": "Builders Buildathon 2026 - RWX - Blast Radius",
        "dossier_root": "AGENT_%s_PHASE1_FINAL/" % agent_id,
        "generated_at_utc": datetime.datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "generator_script": "/home/z/my-project/scripts/p11_build_final.py",
        "file_count": len(files) + 2,
        "total_bytes_dossier": total,
        "hash_algorithm": "sha256",
        "note": "files[] does not list MANIFEST.json or SHA256SUMS.txt (self-referential); file_count includes both.",
        "provenance": ("physical dossier holder (A1)" if CORE.AGENTS[agent_id]["holder"]
                       else "lane consolidation of the shared council dossier; see 00_AGENT_PROFILE/COMPLETION_STATUS.md"),
        "quality_gate": {"passed": not problems, "problems": problems},
        "files": files,
    }
    w(os.path.join(root, "MANIFEST.json"), json.dumps(manifest, indent=2, ensure_ascii=False))

    # SHA256SUMS.txt (all files except itself)
    lines = []
    for dp, _dns, fns in os.walk(root):
        for fn in sorted(fns):
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, root)
            if rel == "SHA256SUMS.txt":
                continue
            lines.append("%s  %s" % (sha256(p), rel))
    w(os.path.join(root, "SHA256SUMS.txt"), "\n".join(lines) + "\n")
    return problems


def zip_agent(root, agent_id):
    zpath = os.path.join(OUT, "AGENT_%s_PHASE1_FINAL.zip" % agent_id)
    if os.path.exists(zpath):
        os.remove(zpath)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for dp, _dns, fns in os.walk(root):
            for fn in sorted(fns):
                p = os.path.join(dp, fn)
                z.write(p, os.path.join("AGENT_%s_PHASE1_FINAL" % agent_id, os.path.relpath(p, root)))
    return zpath


def validate(zpath, agent_id):
    res = {"agent": agent_id, "zip": zpath, "ok": True, "msgs": []}
    with zipfile.ZipFile(zpath) as z:
        bad = z.testzip()
        if bad:
            res["ok"] = False
            res["msgs"].append("testzip FAILED at %s" % bad)
        names = z.namelist()
        res["files_in_zip"] = len(names)
        mani = json.loads(z.read("AGENT_%s_PHASE1_FINAL/MANIFEST.json" % agent_id).decode("utf-8"))
        res["manifest_count"] = mani["file_count"]
        res["quality_gate"] = mani["quality_gate"]
        if mani["quality_gate"]["problems"]:
            res["ok"] = False
        # count match: files in zip == manifest file_count (which includes MANIFEST.json)
        if len(names) != mani["file_count"]:
            res["ok"] = False
            res["msgs"].append("COUNT MISMATCH zip=%d manifest=%d" % (len(names), mani["file_count"]))
        # sha256 re-verification of every manifest entry against zip content
        mism = []
        for ent in mani["files"]:
            h = hashlib.sha256(z.read("AGENT_%s_PHASE1_FINAL/%s" % (agent_id, ent["path"]))).hexdigest()
            if h != ent["sha256"]:
                mism.append(ent["path"])
        if mism:
            res["ok"] = False
            res["msgs"].append("SHA MISMATCH: %s" % ", ".join(mism[:5]))
        # SHA256SUMS.txt internal consistency
        sums = z.read("AGENT_%s_PHASE1_FINAL/SHA256SUMS.txt" % agent_id).decode("utf-8")
        n_sums = 0
        for line in sums.strip().splitlines():
            h, rel = line.split("  ", 1)
            got = hashlib.sha256(z.read("AGENT_%s_PHASE1_FINAL/%s" % (agent_id, rel))).hexdigest()
            n_sums += 1
            if got != h:
                res["ok"] = False
                res["msgs"].append("SUMS MISMATCH %s" % rel)
        res["sums_entries"] = n_sums
    res["zip_bytes"] = os.path.getsize(zpath)
    res["zip_sha256"] = sha256(zpath)
    return res


def main():
    results = []
    for aid in CORE.AGENT_ORDER:
        root = build_agent(aid)
        problems = seal(root, aid)
        zpath = zip_agent(root, aid)
        v = validate(zpath, aid)
        if problems:
            v["ok"] = False
            v["msgs"].extend(problems[:5])
        results.append(v)
        print("%s: zip=%d files=%d bytes=%d ok=%s" % (aid, v["files_in_zip"], v["manifest_count"], v["zip_bytes"], v["ok"]))
        for m in v["msgs"]:
            print("   !! " + m)
    print("\nZIP SHA256 (outer archives):")
    for r in results:
        print("  AGENT_%s_PHASE1_FINAL.zip  %s" % (r["agent"], r["zip_sha256"]))
    ok = all(r["ok"] for r in results)
    print("\nOVERALL: %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

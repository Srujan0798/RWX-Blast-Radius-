#!/usr/bin/env python3
"""Build MANIFEST.json for the PHASE1_AGENT_A1 dossier, run a pre-seal quality gate,
and seal a checkpoint ZIP. Usage: build_manifest_A1.py [P01|P02|...] (default P02).
Each protocol checkpoint is a separate ZIP; earlier checkpoints are never overwritten."""

import hashlib
import json
import os
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

DOSSIER = Path("/home/z/my-project/download/PHASE1_AGENT_A1")
CHECKPOINT = sys.argv[1] if len(sys.argv) > 1 else "P02"
ZIP_PATH = Path(f"/home/z/my-project/download/AGENT_A1_PHASE1_{CHECKPOINT}.zip")
SCRIPT = Path(__file__).resolve()

REQUIRED_DIRS = [
    "00_AGENT_PROFILE", "01_OFFICIAL_SOURCES", "02_CAPABILITY_CONTEXT",
    "03_RESEARCH_METHODOLOGY", "04_INTELLIGENCE_RECORDS", "05_DECISION_LEDGER",
    "06_RISK_REGISTER", "07_PROTOCOL_LOG", "08_OFFICIAL_COMPETITION_INTELLIGENCE",
    "08_RWX_OFFICIAL_INTELLIGENCE",
]

REQUIRED_FILES = [
    "README.md", "MANIFEST.json",
    "00_AGENT_PROFILE/IDENTITY.md",
    "00_AGENT_PROFILE/RESPONSIBILITIES.md",
    "00_AGENT_PROFILE/RESEARCH_CHARTER.md",
    "01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv",
    "01_OFFICIAL_SOURCES/SOURCE_VALIDATION.md",
    "02_CAPABILITY_CONTEXT/NINE_PART_ARCHITECTURE.md",
    "02_CAPABILITY_CONTEXT/HARDWARE_CONTEXT.md",
    "02_CAPABILITY_CONTEXT/RELEVANT_SKILLS.md",
    "03_RESEARCH_METHODOLOGY/RESEARCH_PLAN.md",
    "03_RESEARCH_METHODOLOGY/VERIFICATION_RULES.md",
    "03_RESEARCH_METHODOLOGY/EVIDENCE_STANDARD.md",
    "05_DECISION_LEDGER/DECISIONS.md",
    "06_RISK_REGISTER/RISKS.md",
    "07_PROTOCOL_LOG/EXECUTION_HISTORY.md",
    "08_OFFICIAL_COMPETITION_INTELLIGENCE/00_EXECUTIVE_SUMMARY.md",
    "08_OFFICIAL_COMPETITION_INTELLIGENCE/01_COMPETITION_WIDE_RULES.md",
    "08_OFFICIAL_COMPETITION_INTELLIGENCE/02_RWX_BLAST_RADIUS_SPEC.md",
    "08_OFFICIAL_COMPETITION_INTELLIGENCE/03_SHOPPING_SESSIONS_SPEC.md",
    "08_OFFICIAL_COMPETITION_INTELLIGENCE/04_MECH_ROYALE_SPEC.md",
    "08_OFFICIAL_COMPETITION_INTELLIGENCE/05_CROSS_TRACK_MATRIX.md",
    "08_OFFICIAL_COMPETITION_INTELLIGENCE/06_RUNTIME_AND_PACKAGING_MATRIX.md",
    "08_OFFICIAL_COMPETITION_INTELLIGENCE/07_SCORING_AND_FINAL_EVALUATION.md",
    "08_OFFICIAL_COMPETITION_INTELLIGENCE/08_RESTRICTIONS_AND_DISQUALIFICATION.md",
    "08_OFFICIAL_COMPETITION_INTELLIGENCE/09_AMBIGUITIES_AND_MISSING_INFORMATION.md",
    "08_OFFICIAL_COMPETITION_INTELLIGENCE/10_SOURCE_TRACEABILITY.csv",
    "08_RWX_OFFICIAL_INTELLIGENCE/00_EXECUTIVE_SUMMARY.md",
    "08_RWX_OFFICIAL_INTELLIGENCE/01_OFFICIAL_CHALLENGE_SPEC.md",
    "08_RWX_OFFICIAL_INTELLIGENCE/02_SCORING_MATHEMATICS.md",
    "08_RWX_OFFICIAL_INTELLIGENCE/03_INPUT_CONTRACT.md",
    "08_RWX_OFFICIAL_INTELLIGENCE/04_OUTPUT_CONTRACT.md",
    "08_RWX_OFFICIAL_INTELLIGENCE/05_FAILURE_SEMANTICS.md",
    "08_RWX_OFFICIAL_INTELLIGENCE/06_ALLOWED_AND_PROHIBITED_ANALYSIS.md",
    "08_RWX_OFFICIAL_INTELLIGENCE/07_BUILD_AND_RUNTIME_LIMITS.md",
    "08_RWX_OFFICIAL_INTELLIGENCE/08_FINAL_EVALUATION.md",
    "08_RWX_OFFICIAL_INTELLIGENCE/09_REQUIREMENTS_TRACEABILITY.md",
    "08_RWX_OFFICIAL_INTELLIGENCE/10_UNRESOLVED_QUESTIONS.md",
    "08_RWX_OFFICIAL_INTELLIGENCE/11_ENGINEERING_IMPLICATIONS.md",
    "08_RWX_OFFICIAL_INTELLIGENCE/12_SOURCE_REGISTER.csv",
]

# Tokens that indicate template leakage. NOTE: "NaN" is excluded because the P02
# protocol specs legitimately discuss JSON NaN semantics; spreadsheet-style leftover
# checks for NaN do not apply to markdown specification documents.
PLACEHOLDER_TOKENS = ["TODO", "FIXME", "<INSERT", "[INSERT", "XXX", "placeholder-removed",
                      "undefined", "待补充", "【"]
TEXT_EXTS = {".md", ".csv", ".json", ".txt"}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def collect_files():
    files = []
    for root, dirs, names in os.walk(DOSSIER):
        dirs.sort()
        for name in sorted(names):
            p = Path(root) / name
            rel = p.relative_to(DOSSIER).as_posix()
            if rel == "MANIFEST.json":
                continue  # manifest lists everything except itself
            files.append(rel)
    return files


def quality_gate(files):
    problems = []
    for d in REQUIRED_DIRS:
        if not (DOSSIER / d).is_dir():
            problems.append(f"missing required directory: {d}")
    for f in REQUIRED_FILES:
        if f == "MANIFEST.json":
            continue
        p = DOSSIER / f
        if not p.is_file():
            problems.append(f"missing required file: {f}")
        elif p.stat().st_size == 0:
            problems.append(f"empty required file: {f}")
    for rel in files:
        p = DOSSIER / rel
        if p.suffix.lower() in TEXT_EXTS:
            text = p.read_text(encoding="utf-8", errors="replace")
            for tok in PLACEHOLDER_TOKENS:
                if tok in text:
                    problems.append(f"placeholder token '{tok}' found in {rel}")
    intel = list((DOSSIER / "04_INTELLIGENCE_RECORDS").glob("*.md"))
    if not intel:
        problems.append("no intelligence records present")
    return problems


def main():
    files = collect_files()
    entries = []
    total = 0
    for rel in files:
        p = DOSSIER / rel
        size = p.stat().st_size
        total += size
        entries.append({
            "path": rel,
            "bytes": size,
            "sha256": sha256(p),
            "modified_utc": datetime.fromtimestamp(
                p.stat().st_mtime, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        })

    problems = quality_gate(files)

    manifest = {
        "manifest_version": "1.0",
        "agent": "A1",
        "agent_specialization": "Track Strategy and Feasibility Analysis",
        "protocol": "P01",
        "phase": "Phase 1 - Online Intelligence Collection",
        "mission": "Builders Buildathon 2026",
        "dossier_root": "PHASE1_AGENT_A1/",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "generator_script": str(SCRIPT),
        "file_count": len(entries) + 1,  # +1 for MANIFEST.json itself (not self-listed)
        "total_bytes_dossier": total,
        "hash_algorithm": "sha256",
        "note": "MANIFEST.json does not list itself; file_count includes it.",
        "quality_gate": {"passed": not problems, "problems": problems},
        "files": entries,
    }
    (DOSSIER / "MANIFEST.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"MANIFEST.json written: {len(entries)} files listed (+manifest itself), "
          f"{total} bytes, gate passed={not problems}")
    for pr in problems:
        print("  PROBLEM:", pr)
    if problems:
        sys.exit(1)

    # Seal ZIP
    with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in files + ["MANIFEST.json"]:
            z.write(DOSSIER / rel, arcname=f"PHASE1_AGENT_A1/{rel}")
    with zipfile.ZipFile(ZIP_PATH) as z:
        names = z.namelist()
        bad = z.testzip()
        zsize = sum(i.file_size for i in z.infolist())
    print(f"ZIP written: {ZIP_PATH} ({ZIP_PATH.stat().st_size} bytes compressed, "
          f"{zsize} bytes payload, {len(names)} entries, corrupt-entry={bad})")

    # Readback verification from the archive itself
    with zipfile.ZipFile(ZIP_PATH) as z:
        m = json.loads(z.read("PHASE1_AGENT_A1/MANIFEST.json"))
        zip_names = sorted(names)
        expected = sorted(["PHASE1_AGENT_A1/MANIFEST.json"]
                          + ["PHASE1_AGENT_A1/" + e["path"] for e in entries])
        print("Readback: manifest readable inside zip, gate passed=",
              m["quality_gate"]["passed"], ", zip contents match disk=", zip_names == expected,
              sep="")


if __name__ == "__main__":
    main()

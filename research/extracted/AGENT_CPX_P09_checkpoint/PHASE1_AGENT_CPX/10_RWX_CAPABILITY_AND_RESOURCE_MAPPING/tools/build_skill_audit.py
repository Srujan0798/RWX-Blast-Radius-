"""Builds 02_THIRTY_SKILL_AUDIT.csv from evidence/skill_audit_raw.json (GitHub API metadata, retrieved
2026-11-21T10:35Z) plus the P04 judgements below. Judgements are the author's (INFERENCE) unless a
source/experiment is named. Usage: python tools/build_skill_audit.py"""
import csv, json, ast
raw = json.load(open("evidence/skill_audit_raw.json"))
E = {int(e["n"]): e for e in raw["entries"]}
# n: (functionality, compatibility, agent, rwx_responsibility, benefit_metric, complexity, verdict, reason)
J = {
1:("Methodology skills: brainstorm, write plan, subagent-driven development, TDD red-green-refactor, code review (README)","COMPATIBLE: Claude Code/Codex plugin; markdown skills; no runtime code in product","Execution: coding agent; Senior: technical planner","Test-first changes to selector, packer and labeller; plan files per DAG node","≥80% of Phase 2 product commits land with a test that failed before the change (git log audit)","Low (plugin install, ~0 config)","ADAPT","Use only the TDD + plan + subagent-driven subset; overlaps Agent Skills (#6) — pick one (Superpowers chosen: wider harness support per README)"),
2:("Small composable engineering skills (grilling, TDD, diagnosis, triage) from author's .agents directory","COMPATIBLE: Claude Code plugin / npx skills","—","none distinct from #1","—","Low","IGNORE","Duplicates #1 discipline; adding a second methodology adds instruction conflicts without a measurable task"),
3:("Large harness system: 72 agents, 328 skills, hooks, memory, AgentShield security scanning (README)","COMPATIBLE but heavy: Node/Bun/Python/Docker deps; npx installer","—","(possible) hook patterns as reference only","—","High (setup touches global agent config)","REJECTED","Footprint and global config changes are out of proportion to a ~29 h build; we need 2 hooks, which are documented natively (S-077)"),
4:("Single CLAUDE.md with 4 principles: think before coding, simplicity, surgical changes, goal-driven execution (README)","COMPATIBLE: one markdown file; works in any harness that reads AGENTS.md/CLAUDE.md","All coding agents","Keep selector diffs minimal and reviewable; avoid speculative abstraction in a ≤20 MB, stdlib-only product","Median changed lines per product commit; reviewer-rejected 'unrequested change' count = 0","Very low (copy one file)","ACTIVATE","Zero install cost, directly supports auditability rule 08/06 §6.3. License not declared in API (NONE) → copy the ideas into our own CLAUDE.md, do not vendor the file"),
5:("'Laziest senior dev': prefers deleting/minimal code, /ponytail-review, keeps tests for risky logic; self-reported benchmarks (README, not independently verified)","COMPATIBLE: plugin; markdown","Senior: critical reviewer","Second-opinion review that flags unneeded complexity in selector/packer","Lines removed vs added in review-accepted changes; product LOC stays ≤ target","Low","ADAPT","Optional review lens only; its benchmarks are self-reported (PUBLICLY AVAILABLE claim, not evidence)"),
6:("Lifecycle skills /spec /plan /build /test /review /ship (README)","COMPATIBLE: npx skills add","—","same as #1","—","Low","IGNORE","Functionally overlaps #1; keep one methodology to avoid conflicting instructions"),
7:("Reverse-engineering of binaries, JS bundles, .NET, websites (README)","Not relevant: sqlglot is readable Python source","—","none","—","Medium","REJECTED","No binary/obfuscated target in RWX"),
8:("Deterministic tree-sitter AST → knowledge graph (calls, imports, inherits, references); optional LLM semantic layer; EXTRACTED vs INFERRED edges (README; E-P4-2)","VERIFIED in sandbox (E-P4-2): installs via uv, AST-only run on sqlglot/ in ~10 s wall, 5,838 nodes / 21,658 edges / 6.86 MB, byte-identical across 2 runs; 2,632 edges are heuristic INFERRED","Specialist: static-analysis; Specialist: graph","Dev-time exploration of sqlglot (where is a symbol read, which dialect inherits what) to design read-site rules (O-4) and to cross-check our own maps","# disagreements between Graphify import/inherit edges and our stdlib maps that lead to a fixed map bug (target: every disagreement explained)","Low (one CLI)","ACTIVATE","Dev-time only. Product maps must come from our own stdlib builder (E-P4-1: 74.6 KB, deterministic). INFERRED edges must never enter a shipped map. Do not enable the LLM layer (cost, non-determinism)"),
9:("Agent web/social reading CLI (Twitter, Reddit, YouTube, web)","Not relevant","—","none","—","Medium","REJECTED","No social/web reading task in Phase 2; official pages are read directly"),
10:("Multi-agent LLM pipeline producing .ua/knowledge-graph.json and a dashboard (README)","COMPATIBLE but LLM-derived graph","—","(would duplicate #8)","—","Medium–High (token use per file)","REJECTED","LLM-derived edges are non-deterministic and costly; #8 AST mode covers the need deterministically (E-P4-2)"),
11:("Job search automation","Not relevant","—","none","—","—","REJECTED","Out of domain"),
12:("Topic research across Reddit/X/YouTube over the last 30 days","Not relevant","—","none","—","—","REJECTED","Competitor monitoring was done in P03 with direct sources; social chatter is not evidence"),
13:("Opinionated role skills /office-hours /review /qa /ship /autoplan; needs Bun ≥1.3.3; README reports its own eval with no bug-fix gain (58 vs 61 of 99)","COMPATIBLE: git clone + setup; Bun dependency","Senior: critical reviewer","Adversarial review of exclusion rules before G2/G3","# accepted review findings that change a rule or a test (count per gate)","Medium","ADAPT","Use the /review prompt pattern only (copy text, no install needed). Do not claim productivity gain: its own README shows none on bug fixing"),
14:("Terse-output skill + local proxy to cut tokens (README)","COMPATIBLE","—","(optional) cost control for long agent sessions","tokens per task (only if cost becomes a blocker)","Low","IGNORE","Terse output risks dropping evidence labels that our protocol requires; no measured need yet"),
15:("Persistent session memory via observer agent; web viewer; sign-in/trial; telemetry on by default (README)","COMPATIBLE but privacy-relevant","—","(would duplicate dossier ledgers)","—","Medium","REJECTED","Git dossier is the source of truth (01 §8); default telemetry conflicts with keeping strategy private before the deadline (R-18)"),
16:("Compresses tool outputs/logs/files before they reach the model (pip headroom-ai)","COMPATIBLE: Python package, local","Execution: benchmark ops","(optional) compress long pytest logs fed to agents","context tokens per labelling-failure triage; adopt only if logs exceed context","Low","ADAPT","Optional; pytest `-q` plus our own summariser may be enough. Adopt only after a measured context overflow"),
17:("Meta-prompting/spec-driven workflow; repo archived, README says moved to open-gsd/gsd-core","Archived (API archived=True)","—","none","—","Medium","REJECTED","Archived/moved; process overhead not justified in the window"),
18:("Agile AI-driven development method with persona agents (npx bmad-method install)","COMPATIBLE","—","none","—","High (process roles, docs)","REJECTED","Heavy process for a small product; our protocol already defines roles (04)"),
19:("UI/UX design intelligence","Not relevant (CLI product, no UI)","—","none","—","—","REJECTED","No UI in RWX"),
20:("Front-end art direction skills","Not relevant","—","none","—","—","REJECTED","No UI"),
21:("Turns ideas/codebases into interactive architecture diagrams (README)","COMPATIBLE (npx skills)","Execution: documentation","(optional) README architecture figure","—","Low","IGNORE","#24 covers static diagrams with fewer dependencies; one diagram tool is enough"),
22:("Design vocabulary for front-end","Not relevant","—","none","—","—","REJECTED","No UI"),
23:("Generates PowerPoint decks","Not relevant","—","none","—","—","REJECTED","No deck deliverable in RWX"),
24:("Editorial HTML+SVG diagrams (README)","COMPATIBLE","Execution: documentation","One pipeline diagram for README/COMPLIANCE.md (patch → maps → decision → packer → stdout)","reviewer can explain the pipeline from the diagram alone (yes/no at G3)","Low","ADAPT","Docs only; output is a static SVG committed to the repo, not a build step"),
25:("Official Agent Skills repository (document skills, examples, spec)","COMPATIBLE","Senior: strategic architect","Reference for writing our own 2–3 project skills in the standard format","—","Very low","REFERENCE","Use as format reference; no skill from it maps to an RWX task"),
26:("Agentic video production (AGPL-3.0)","Not relevant","—","none","—","—","REJECTED","Out of domain; AGPL"),
27:("HTML-based AI video","Not relevant","—","none","—","—","REJECTED","Out of domain"),
28:("Removes signs of AI writing","Not relevant","—","none","—","—","REJECTED","Our docs must stay literal and evidence-tagged, not stylised"),
29:("Answer-first output style skill","Not relevant","—","none","—","—","IGNORE","Style only; no measurable engineering effect"),
30:("Marketing skills (CRO, copywriting)","Not relevant","—","none","—","—","REJECTED","Out of domain"),
}
cols = ["n","skill","url","availability_class","functionality_from_readme","environment_platforms","install_method","compatibility","dependencies_readme_keyword_signals","license","stars","pushed_at_utc","archived","responsible_agent","rwx_responsibility","expected_benefit_metric","integration_complexity","verdict","verdict_reason","product_time","source_id","retrieved_utc"]
rows = []
for n in range(1, 31):
    e = E[n]; j = J[n]
    plat, deps, inst = (e[k] or [] for k in ("platforms", "deps", "install_lines"))
    avail = "PUBLICLY AVAILABLE; installed on team Mac: UNTESTED"
    if n == 8: avail = "PUBLICLY AVAILABLE; VERIFIED AVAILABLE in sandbox (E-P4-2); team Mac: UNTESTED"
    if n == 17: avail = "PUBLICLY AVAILABLE (archived; moved to open-gsd/gsd-core)"
    rows.append({"n":n,"skill":e["name"],"url":e["url"],"availability_class":avail,"functionality_from_readme":j[0],
        "environment_platforms":"; ".join(plat) or "not stated","install_method":(inst[0] if inst else "not stated in README excerpt"),
        "compatibility":j[1],"dependencies_readme_keyword_signals":"; ".join(deps) or "none stated","license":e["license"] if e["license"] not in (None,"None") else "not declared (API)",
        "stars":str(e["stars"]),"pushed_at_utc":e["pushed_at"],"archived":str(e["archived"]),"responsible_agent":j[2],"rwx_responsibility":j[3],
        "expected_benefit_metric":j[4],"integration_complexity":j[5],"verdict":j[6],"verdict_reason":j[7],
        "product_time":"NO — never ships","source_id":f"S-{39+n:03d}","retrieved_utc":raw["retrieved_utc"]})
with open("02_THIRTY_SKILL_AUDIT.csv","w",newline="",encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
from collections import Counter
print(Counter(r["verdict"] for r in rows))

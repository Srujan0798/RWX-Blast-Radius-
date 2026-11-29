// Content part 2: sections 9-16

const SEC_B = [
  // ---------------- 9. Agent harness evaluation ----------------
  { t: "h1", x: "9. Agent Harness Evaluation" },
  { t: "p", x: "The protocol asks which harness architectures and runtime ideas are worth transferring. Four harness families were evaluated on transferable properties rather than brand: the Claude Code family (agent loop, skills, subagents, hooks, permission isolation), the OpenAI Codex CLI family (sandboxed execution with approval gates), the Aider family (repo-map grounded editing with a tight commit loop), and the SWE-agent research family (bounded tool-use trajectories with explicit observation windows). All four are real, actively maintained systems; the evaluation below deliberately ignores feature lists and scores only what changes our outcome in 33 hours." },
  { t: "p", x: "The properties that transfer are five. First, an evaluation loop as the spine: every harness above improves artifacts by running a fast, trusted checker repeatedly; our checker is the official Blast Radius scoring harness on the 30 sample commits, and it must run in minutes, locally, before anything else is built. Second, bounded subagent contracts: tasks with explicit inputs, outputs and acceptance criteria, delegated to cheaper models, with the premium model reserved for architecture and adversarial review; this is exactly the protocol's Mode 2 and is implemented directly rather than through a framework. Third, persistent state as plain files: the five ledgers from protocol Section 7 (PROJECT_STATE, TASK_GRAPH, RESEARCH_LEDGER, BENCHMARK_LEDGER, DECISION_LEDGER) live in the repository as the single source of truth; this borrows the persistent-memory idea from the Claude-Mem class of tools without installing any of them. Fourth, execution isolation: git worktrees or branches per implementation attempt, containers for anything that runs competition code, and a single integration branch that only accepts verified score improvements. Fifth, permissions and recovery: never let an autonomous agent push a submission; submission is a human-or-chief-architect action recorded in the DECISION_LEDGER." },
  { t: "p", x: "The decision is a minimal effective harness: one orchestrating premium model as chief architect, three to four bounded specialist agents, the local scorer as the evaluation spine, and ledger files for state. The target loop is PLAN, DELEGATE, EXECUTE, TEST, OBSERVE, REVIEW, IMPROVE with a hard rule from the protocol: every iteration must produce a measured composite delta on the local harness or a written reason to stop. The harness work item is capped at 3 hours including the scorer wrapper; anything beyond that is coordination overhead wearing a costume." },

  // ---------------- 10. Seven-mode architecture ----------------
  { t: "h1", x: "10. Seven-Mode Architecture" },
  { t: "p", x: "The seven modes are instantiated for the primary track as one coordinated system with a single architectural authority. Each mode below has a bounded time budget and a concrete output; where a mode earns no budget in this sprint, the architecture says so explicitly rather than pretending ceremony is strategy." },
  {
    t: "table",
    title: "Table 6: Mode-by-mode instantiation for the Blast Radius sprint",
    small: true,
    header: ["Mode", "Instantiation for this sprint", "Time budget", "Output"],
    widths: [17, 50, 12, 21],
    rows: [
      ["1. Council of Kangs", "Two to three independent premium models each draft a selection policy and attack the cost model (worker fee, clean-commit detection, CPU charging) without seeing each other's drafts; the chief architect resolves disagreements by running both variants on the 30 sample commits and keeping the measured winner", "90 min round 1 + 30 min final review", "Resolved policy decisions with measurement-backed rejections"],
      ["2. Hierarchical orchestration", "Senior tier: chief architect, research lead, technical decision-maker, adversarial reviewer. Specialist tier: systems engineer (maps), algorithm designer (oracle), optimization specialist (scheduler), compliance auditor. Execution tier: implementation workers, test writers, benchmark operator", "Continuous", "Task contracts per Section 11"],
      ["3. Research integration", "Six verified sources feed five decisions (Section 7); ledger records claim, implementation and measured effect", "2 h, capped", "RESEARCH_LEDGER rows tied to code"],
      ["4. Skills and plugins", "One activation (Graphify, dev-time visualization), seven concept adaptations, twenty-two ignores (Section 8); zero framework installs inside the product", "0.5 h", "Skill plan; no product dependency"],
      ["5. Harness engineering", "Local official scorer as the loop spine; ledger files for state; worktree isolation; submission gate controlled by the chief architect", "3 h", "One-command run: select, score, record"],
      ["6. Graph engineering", "Import graph over the pinned source; bipartite test-to-covered-lines map; fixture dependency edges; changed-line to function to test reachability closure. No graph technology where a table wins: the maps are arrays and dictionaries, not a graph database", "Core work", "The selector itself"],
      ["7. Dual-layer integration", "Development-time: council, research, harness, skills, as above. Product-time: a deterministic, offline selector and scheduler with no LLM anywhere in the runtime path; the runtime envelope (2 cores, 3 minutes, no network) forbids it and the scoring rule charges CPU, so the product is pure systems code", "Continuous", "Compliant submission artifact"],
    ],
  },
  { t: "p", x: "The architecture's load-bearing decision is Mode 7. It is tempting to embed intelligence in the submitted artifact; the runtime constraints and the CPU-charging rule make that a direct score loss even where it is technically possible. Development-time intelligence maximizes engineering productivity; product-time engineering maximizes the score. The product is a deterministic program with two inputs (the patch diff, the precomputed maps) and one output (worker assignments), and every ambitious idea in this report lives upstream of it." },

  // ---------------- 11. Agent hierarchy and task assignments ----------------
  { t: "h1", x: "11. Agent Hierarchy and Task Assignments" },
  { t: "p", x: "The task graph below is the sprint's operating contract. Each task has one owner, bounded inputs and outputs, explicit acceptance criteria and dependencies; hours are relative to the sprint anchor H+0 (2026-11-21, 08:00 UTC). The chief architect is the single writer of PROJECT_STATE and the only agent permitted to merge into the integration branch or trigger a submission. Concurrency is capped at three active specialist agents at any time; the historical failure mode of seven parallel agents producing seven disconnected systems is explicitly engineered against." },
  {
    t: "table",
    title: "Table 7: Task graph with owners, acceptance criteria and dependencies",
    small: true,
    header: ["ID", "Owner (tier)", "Bounded task", "Acceptance criteria", "Due", "Needs"],
    widths: [6, 14, 31, 29, 9, 11],
    rows: [
      ["T0", "Council (senior)", "Independent policy drafts and cost-model attack (Mode 1)", "Two or more written policy drafts; every disagreement resolved by a measured run or a cited rule", "H+2", "-"],
      ["T1", "Benchmark operator (execution)", "Download blast-radius-sample.tar.gz; stand up the environment in linux/amd64 Docker; reproduce the official scorer", "Local composite within 2 percent of the organizer baseline 1614.1 s on the 30 sample commits", "H+2", "T0"],
      ["T2", "Systems engineer (specialist)", "Build-time map generator: pinned sqlglot, coverage-instrumented test run, import graph, fixture map, packed into the image", "Maps cover 100 percent of test files; image build under 10 min; map size fits the 64 MB /tmp and 4 GB runtime envelope", "H+6", "T1"],
      ["T3", "Implementation worker (execution)", "Selector v1: diff parsing, changed-line to test lookup, transitive expansion", "Zero misses on all 30 sample commits; composite at or below 600 s", "H+8", "T2"],
      ["T4", "Optimization specialist (specialist)", "Duration-aware worker packing; worker-count sweep (1, 2, 3, 4, 8) on the real suite", "Busiest-worker time minimized per commit; worker fee at the measured optimum; selector CPU under 10 s per batch", "H+12", "T3"],
      ["T5", "Algorithm designer (specialist)", "Clean-commit oracle with one-directional conservatism", "100 percent precision on sample clean commits and on a synthetic docs/whitespace/config suite; any doubtful patch selects tests", "H+14", "T2"],
      ["T6", "Adversarial reviewer (senior)", "Synthetic patch suite: at least 40 patches across 8 or more change kinds not represented in the samples (new test files, moved code, new modules, dialect fixtures, packaging, comments, whitespace, deletions)", "Zero misses of the suite's known-failing patches; composite regression bounded; every failure root-caused into the selector", "H+22", "T3, T5"],
      ["T7", "Compliance auditor (senior)", "Map every implementation element onto the allowed and prohibited clauses of the official rules", "Written audit with a clause-by-clause verdict; any borderline mechanism removed or justified", "H+20", "T3"],
      ["T8", "Benchmark operator (execution)", "Submission operations and leaderboard watch", "First valid submission by H+10; every material improvement submitted; frozen rebuild verified from a fresh clone by H+31", "H+10 onward", "T3"],
    ],
  },

  // ---------------- 12. Development and product integration plan ----------------
  { t: "h1", x: "12. Development and Product Integration Plan" },
  { t: "h2", x: "12.1 Build stage (free; 4 cores, 8 GB, 10 minutes, network allowed)" },
  { t: "p", x: "The build produces one image containing everything the runtime needs. Its steps are: pin the repository at the official commit; install the pinned sqlglot; run the test suite once under coverage instrumentation in parallel to fit the 10-minute cap, measuring wall time at gate G1; serialize the covered-line map, per-test durations, import graph and fixture map into compact binary artifacts embedded in the image; and verify the image size stays inside the 20 MB repository and 64 MB /tmp constraints. Per-test duration data from this same run feeds the scheduler for free: selecting the cheapest tests that cover the changed lines is a direct score lever that no build-time cost." },
  { t: "h2", x: "12.2 Run stage (scored; 2 cores, 4 GB, 3 minutes, no network)" },
  { t: "p", x: "Per commit, the runtime: parse the diff into changed line ranges; classify changed files (source, test, fixture, configuration, documentation); if the clean-commit oracle proves no executed or read byte is touched, return an empty selection at zero cost; otherwise select tests by intersecting changed lines with the covered-line map, expand along the import graph and fixture edges, and union with the dependency-based selection from import reachability; pack the selected tests onto two workers by longest-processing-time balancing so the busiest worker's wall time is minimized; and emit the worker assignments. A fallback ladder protects against the unknown: if the patch touches packaging, configuration or anything outside the map's coverage, the policy selects all tests for that commit (roughly 54 seconds at baseline rates), which is cheaper than a 300-second miss whenever the miss probability exceeds about 18 percent. The whole runtime targets under 10 CPU-seconds for the batch." },
  { t: "h2", x: "12.3 Product-time architecture and governance" },
  { t: "p", x: "The submitted artifact is deterministic and offline: no model inference, no network, no hidden state between runs, compliant with the user-nobody, read-only-disk, 64 MB /tmp environment, rebuilt from a public repository with pinned versions. Governance follows protocol Section 7 exactly: PROJECT_STATE (selected track, objective, deadline, architecture, latest working commit, current benchmark score, outstanding failures, risks, next decisions) held by the chief architect; TASK_GRAPH per Table 7; RESEARCH_LEDGER per Section 7; BENCHMARK_LEDGER with one row per local run and per official submission (commit, dataset, evaluator, correctness, runtime, memory, composite); DECISION_LEDGER with one row per non-trivial choice (decision, alternatives, evidence, rejected options, reason, reconsideration conditions). Agents work in isolated worktrees; only verified score improvements enter the integration branch." },

  // ---------------- 13. First proof-of-work experiment ----------------
  { t: "h1", x: "13. First Proof-of-Work Experiment" },
  { t: "p", x: "Per protocol Section 9, full-scale development does not begin until a minimal feasibility proof exists. The primary gate is a six-hour, six-step experiment on Blast Radius; the backup gates are one line each and exist to make the switch decision cheap rather than heroic. The smallest valid working experiment outranks any additional architecture work, so the gates below are the first things the team runs, ahead of any framework or policy polish." },
  {
    t: "table",
    title: "Table 8: Proof-of-work gates with numeric acceptance criteria",
    small: true,
    header: ["Gate", "Track", "Steps", "Numeric acceptance"],
    widths: [8, 16, 50, 26],
    rows: [
      ["G1 (H+0 to H+2)", "Blast Radius", "Download the sample tarball; read SCORING.md; build the linux/amd64 image; run the official harness on the 30 sample commits with a run-everything baseline", "Composite reproduces 1614.1 s within 2 percent; harness wall time under 3 minutes"],
      ["G2 (H+2 to H+6)", "Blast Radius", "Generate maps (coverage, imports, fixtures); run selector v1 on all 30 commits; sweep worker counts 1, 2, 3, 4, 8 on three representative commits", "Zero missed commits; composite at or below 600 s; measured optimal worker count with the busiest-worker metric"],
      ["G3 (H+6 to H+10)", "Blast Radius", "Clean-commit oracle v0 on synthetic trivial patches plus the sample clean commits; first official submission", "Oracle precision 100 percent on the known-clean set; first valid submission lands by H+10 (tie-break advantage is real: equal scores rank the earlier submission first)"],
      ["G-SS (contingency)", "Shopping Sessions", "Run a starter; pass all 36 fixtures; validate the 1M dev set with make check-dev; measure composite on generated 20M and 60M sets", "All fixtures green; dev-set row counts identical; runtime scaling measured and under the 3-minute cap with margin"],
      ["G-MR (contingency)", "Mech Royale", "Build the kit's starter; pass check/check.py; run the practice evaluator twice", "Conformance passes; placement and 50 ms response-time reliability measured"],
    ],
  },
  { t: "p", x: "The go/no-go rule is mechanical: G1 or G2 failing its acceptance at its deadline invokes switch condition SC-1; both gates passing commits the team to the primary until the cutoff. The gates also produce the two numbers the council argued about in T0: the true cost of the clean-commit oracle's mistakes, and the shape of the worker-fee curve on the real suite rather than on theory." },

  // ---------------- 14. Execution and submission timeline ----------------
  { t: "h1", x: "14. Execution and Submission Timeline" },
  { t: "p", x: "The timeline anchors at H+0 = 08:00 UTC on Saturday, November 21, 2026, assuming the council's independent work (T0) began at 06:30 UTC. The cutoff is 16:00 UTC on Sunday, November 22 (H+32); the closing ceremony follows at 12:00 PM Eastern. Two scheduling rules are non-negotiable: the first valid submission lands as early as possible because equal scores rank the earlier submission first; and the last 90 minutes are a freeze window in which only a verified, rebuilt-from-scratch image may be re-submitted, never new behavior." },
  {
    t: "table",
    title: "Table 9: Sprint timeline in UTC",
    small: true,
    header: ["Window (UTC)", "Phase", "Work", "Exit condition"],
    widths: [20, 18, 42, 20],
    rows: [
      ["Nov 21, 06:30-08:00", "Council round 1 (T0)", "Independent policy drafts; cost-model attack; chief architect resolves by rule and plan", "Resolved decisions feed T1-T5"],
      ["Nov 21, 08:00-10:00", "Gate G1", "Sample environment up; baseline reproduced; scorer wrapper online", "G1 acceptance met"],
      ["Nov 21, 10:00-14:00", "Gate G2: maps and selector v1", "Coverage, import and fixture maps; selector v1 on 30 commits; worker sweep", "G2 acceptance met"],
      ["Nov 21, 14:00-18:00", "Oracle and scheduler", "Clean-commit oracle v0; duration-aware packing; selector CPU budget enforced", "Composite at or below 250 s locally"],
      ["Nov 21, by 18:00 (H+10)", "First submission", "First valid official submission via T8", "Score visible on the official leaderboard"],
      ["Nov 21, 18:00-Nov 22, 06:00", "Adversarial loop (T6, T7)", "40-patch synthetic suite; compliance audit; iterate; submit every material improvement", "Zero misses on synthetic suite; composite trending under 170 s"],
      ["Nov 22, 06:00-14:30", "Stability and margin", "Three-run variance check; 15 percent margin below the live top-5 boundary; final policy pick recorded in DECISION_LEDGER", "Variance under 30 s across runs"],
      ["Nov 22, 14:30-16:00", "Freeze", "Rebuild from a fresh public clone; verify image, pins and score; last safe submission", "Rebuilt image reproduces the frozen score"],
      ["Nov 22, 16:00", "Cutoff", "No further submissions", "-"],
      ["Nov 22, after 16:00", "Final scoring", "Top 5 re-scored on unseen commits, 5 runs each, middle total replaces the first score", "Winner decided by the official rule"],
    ],
  },

  // ---------------- 15. Risks and failure conditions ----------------
  { t: "h1", x: "15. Risks and Failure Conditions" },
  { t: "p", x: "The register below lists the risks that can actually change the outcome, each with a tripwire that converts monitoring into action. Severity reflects score impact; likelihood reflects the sprint context (33 hours, two people, live leaderboard)." },
  {
    t: "table",
    title: "Table 10: Risk register",
    small: true,
    header: ["ID", "Risk", "Sev.", "Like.", "Mitigation", "Tripwire"],
    widths: [5, 30, 7, 8, 30, 20],
    rows: [
      ["R1", "Top-5 boundary tightens as quiet teams post strong scores late", "Med", "High", "Submit early and often; target 150 s or better rather than the current 160.2 s boundary; re-pull the leaderboard before each submission", "Boundary under 120 s triggers SC-2 review"],
      ["R2", "Unseen change kinds break the selector; one miss costs 300 s", "High", "Med", "Union of coverage-based and dependency-based selection; conservative fallback ladder; 40-patch adversarial suite spanning kinds absent from the samples", "Any synthetic-suite miss root-caused before the next submission"],
      ["R3", "Coverage run exceeds the 10-minute build cap", "Med", "Med", "Parallel coverage execution; shard and merge; measure at G2; trim the test runtime used for instrumentation", "Build over 8 min at G2 reprioritizes T2"],
      ["R4", "Map size violates 64 MB /tmp or slows the 3-minute batch", "Low", "Med", "Compact binary serialization; lazy per-commit loading; maps sized in megabytes by construction", "Runtime memory over 2 GB or load over 5 s"],
      ["R5", "Official score variance across the 3-run median hides the gate", "Med", "Med", "Design for a 15 percent margin under the boundary; check variance at the stability phase", "Spread over 30 s freezes feature work"],
      ["R6", "Tie-break disadvantage as a late entrant", "Med", "High", "First submission by H+10; every material improvement submitted immediately; the final's 1-second tie bands reward earlier timestamps", "Any tied composite after submission"],
      ["R7", "Coordination overhead of the multi-agent protocol exceeds its value in 33 hours", "High", "Med", "Cap at three concurrent specialist agents; one chief architect as the single writer; every iteration returns a measured delta", "Two consecutive iterations without a score delta"],
      ["R8", "Sunk-cost drift toward Shopping Sessions' pleasant engineering", "Med", "Med", "Backup status is formal; G-SS runs only on SC-1; the council reviews track focus at H+6 and H+22", "Any SS commit after H+10 without SC-1"],
      ["R9", "Compliance misread voids the entry (no patch-to-test lookup; public repo; rebuilt image)", "High", "Low", "T7 clause-by-clause audit; conservative reading of the co-change idea (excluded by default); repo public with pinned versions from the first push", "Any audit finding above minor"],
    ],
  },

  // ---------------- 16. Red-team verdict ----------------
  { t: "h1", x: "16. Red-Team Verdict" },
  { t: "p", x: "This section argues against the primary selection as strongly as the evidence allows, per protocol Section 10. **Objection 1: the gate is a moving target and we are late.** Five incumbents hold sub-161-second scores and have been iterating since November 20; a quiet cohort of the other 160 teams may post sub-140 composites in the final hours. **Rebuttal:** the observed field contains about five valid scores total, which means the hard part is producing a compliant selector at all; our own gate math (G1, G2) measures our trajectory against the live boundary every two to four hours, and the final re-score on unseen commits resets the contest among the top five anyway. **Objection 2: unseen change kinds can delete our score with one 300-second miss.** **Rebuttal:** the miss cliff is symmetric; incumbents tuned on the sample distribution face it too, and our design bias, over-inclusion plus a proven clean-commit oracle plus a full-suite fallback ladder, converts their edge into fragility. The policy that is 10 percent worse on the samples and structurally robust to unseen kinds is exactly the policy this final format pays." },
  { t: "p", x: "**Objection 3: our graph model could miss relevant relationships.** True in theory: a patch can change behavior through channels no coverage map captures (data files, import-time side effects, packaging). **Mitigation:** the union of coverage-based and dependency-based selection, the fixture map, the one-directionally conservative oracle, and the fallback ladder; residual risk is priced in R2 and bounded by the 54-second full-suite fallback, which beats a 300-second miss whenever miss probability exceeds about 18 percent. **Objection 4: the agent hierarchy could cost more than it returns in 33 hours.** Agreed as a failure mode; the architecture caps concurrency at three, makes the chief architect the single writer, and demotes any iteration that fails to produce a measured delta (R7). **Objection 5: Shopping Sessions is genuinely the better long-term investment and the more verifiable engineering.** Accepted, and the scorecard says the same on long-term value (9.0 versus 8.0); under a 33-hour, winner-takes-all constraint against a five-team incumbent cluster at 0.06-second spacing, however, its first-place path is close to closed, which is why it is the backup and not the primary. If the team's true objective were learning rather than the prize, the ranking would reverse, and the chief architect should say explicitly which objective governs." },
  { t: "p", x: "**Verdict: the primary selection stands.** RWX - Blast Radius is the only candidate whose structure converts disciplined engineering into score continuously, whose effective field is small, whose final format rewards exactly the generalization behavior our methods produce, and whose hardware envelope matches ours trivially. The recommendation is falsified by any of the four switch conditions in Section 4 firing, most plausibly SC-1 on a failed G1/G2 or SC-2 on a runaway boundary; it is strengthened by every hour in which the top-5 boundary stays above 140 seconds while our composite falls. The seven modes operate here as one system: the council set the policy, the research ledgers grounded it, the graph engineering is the product, the harness is the loop that improves it, and the skill ecosystem was pruned to the two ideas that survive a 33-hour, correctness-bound, winner-takes-all sprint. The deciding metric remains the final official score; this report exists to maximize its expected value, and it will be wrong in exactly one observable way: the leaderboard on Sunday at 16:00 UTC." },
];

module.exports = { SEC_B };

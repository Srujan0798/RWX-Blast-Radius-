# Ambiguities and Missing Information

**Evidence Type:** [UNRESOLVED] / [INFERENCE]
**Date:** 2026-11-21

---

## A. Blast Radius Ambiguities

### A1: "A change that only adds a comment is not promised to be harmless."
**Official Text:** "A change that only adds a comment is not promised to be harmless." [SRC-002]
**Ambiguity:** Does this mean comments CAN break tests (e.g., by changing line numbers in error messages), or is it a disclaimer that the organizers won't guarantee comment-only changes are in the "run nothing" category?
**Impact:** LOW — Comment-only changes are rare in practice; our selector should handle them by not over-selecting.
**Resolution:** Treat comment-only changes as potentially breaking (select some tests) rather than guaranteed harmless.

### A2: Exact composition of "unseen commit types" in final
**Official Text:** "At the cutoff, your chosen commit is scored on unseen commits, including kinds of change not in practice." [SRC-002]
**Ambiguity:** What "kinds of change" are not in the sample set? Are there structural categories (e.g., new dialect additions, expression type changes, optimizer changes) that are underrepresented?
**Impact:** HIGH — Static analysis blind spots may be more severe for unseen commit types.
**Resolution:** Cannot resolve without organizer clarification. Mitigate by building the most general static analysis possible and using coverage as a safety net.

### A3: "Top entries are read" — what does this mean?
**Official Text:** "Top entries are read." [SRC-002, Rules section]
**Ambiguity:** Does this mean organizers manually review top entries' code? Does it mean they are re-scored with additional scrutiny? Does it mean they are checked for rule violations?
**Impact:** MEDIUM — If manual review checks for prohibited lookup tables, our approach must be clearly defensible as general static analysis.
**Resolution:** Design the selector to be obviously general-purpose. Document the approach in README. Avoid any structure that could be interpreted as patch-specific memorization.

### A4: CPU time measurement granularity
**Official Text:** "Your program's CPU seconds are added to the total" [SRC-002]
**Ambiguity:** Is this wall-clock time or CPU time? Is it per-process or includes child processes (e.g., pytest invocations)?
**Impact:** MEDIUM — If pytest test runs during decision-making are charged, this affects whether we can afford dynamic analysis at runtime.
**Resolution:** Assume wall-clock or process-tree CPU time. Minimize subprocess calls during the decision phase. Precompute everything possible at build time.

---

## B. Shopping Sessions Ambiguities

### B1: "About 20% variability across scoring machines"
**Official Text:** "Practice times can vary by up to about 20% across scoring machines, so small gaps on the practice board are not meaningful." [SRC-003]
**Ambiguity:** Does this apply to the final retiming on idle machines too? Or is the idle-machine retiming more stable?
**Impact:** HIGH — If final retiming is also variable, a 0.16s gap may not be meaningful even in the final.
**Resolution:** Cannot resolve. Design for robust performance, not edge-case optimization.

### B2: Exact Parquet encoding requirements
**Official Text:** "Any integer width and any Parquet string encoding is accepted; `day` must be a Parquet `DATE`." [SRC-003-RULES]
**Ambiguity:** Are there any other implicit requirements (e.g., nullability, column ordering within files, row group sizes) that could cause rejection?
**Impact:** LOW — The rules are explicit about flexibility.
**Resolution:** Follow the specification exactly. Use standard Parquet writers (DuckDB, Polars, PyArrow) which produce valid output.

### B3: "Wrong table scores nothing" — what constitutes "wrong"?
**Official Text:** "A wrong table, a crash, or hitting the memory, disk, stdout, or time limit stops the submission." [SRC-003]
**Ambiguity:** Is "wrong" defined as any row difference from expected? Are there partial credit conditions?
**Impact:** MEDIUM — Understanding the strictness helps prioritize correctness over speed.
**Resolution:** Assume binary: any difference = wrong = 0 score. Use the 36 fixtures and dev set for validation.

---

## C. Mech Royale Ambiguities

### C1: Protocol.md truncation
**Status:** The fetched protocol.md was truncated at section 5 (Messages / obs content). Sections 6+ covering weapons, projectiles, vision, sound, NPCs, zone behavior, pickups, and upgrades were not captured.
**Impact:** HIGH — Incomplete game mechanics knowledge.
**Resolution:** The starter kit (`mechfight-kit.tar.gz`) contains the complete protocol.md and JSON schema. Download and inspect for full specification.

### C2: "Organizers may adjust match counts before the final starts"
**Official Text:** "Organizers may adjust match counts before the final starts, never after." [SRC-004]
**Ambiguity:** By how much might match counts change? What is the range?
**Impact:** LOW — Match count changes affect variance but not expected mean for a well-designed bot.
**Resolution:** Design bot to be robust to match count variation.

### C3: Expert house bot behavior details
**Official Text:** "15 house bots (4 easy, 4 medium, 4 hard, 3 expert) acting as one squad: they share vision, never fight each other, and hunt you weakest first." [SRC-004]
**Ambiguity:** What are the specific behavioral differences between easy, medium, hard, and expert bots? Are their movement patterns, aiming accuracy, and weapon selection documented?
**Impact:** MEDIUM — Understanding opponent behavior helps design counter-strategies.
**Resolution:** Not officially documented. May be inferred from practice matches or starter kit. However, since final uses real qualifier bots (not house bots), this knowledge has limited transfer value.

### C4: Map data format
**Official Text:** "map files mounted read-only at `/arena`" with files `["v2/world.json", "v2/terrain.i16"]` [SRC-004-PROTO]
**Ambiguity:** What is the exact format of `terrain.i16`? How is the world geometry represented?
**Impact:** MEDIUM — Navigation and pathfinding depend on understanding the map format.
**Resolution:** The starter kit contains the map files and likely parsing code. Download kit for inspection.

---

## D. Cross-Track Missing Information

### D1: Exact sqlglot test count and runtime distribution
**Status:** Not available from official sources. The tests.json inside blast-radius-sample.tar.gz contains this data.
**Impact:** MEDIUM — Needed for worker scheduling optimization.
**Resolution:** Will be available once starter kit is downloaded (PROTOCOL-01).

### D2: Exact distribution of commit types in sample set
**Status:** Not available from official sources. The 30 sample patches contain this data.
**Impact:** MEDIUM — Helps validate risk stratification assumptions.
**Resolution:** Will be available once starter kit is downloaded and patches are analyzed.

### D3: Shopping Sessions hidden data characteristics
**Status:** The exact distribution of edge cases (whale users, long chains, cross-midnight sessions) in hidden practice and final data is unknown.
**Impact:** HIGH — Algorithm design must be robust to worst-case distributions.
**Resolution:** Use the generator to produce challenging test cases. Validate against 36 fixtures.

---

## Summary of Critical Unresolved Items

| ID | Track | Issue | Impact | Action |
|---|---|---|---|---|
| A2 | Blast Radius | Unseen commit types in final | HIGH | Build general static analysis + coverage safety net |
| A3 | Blast Radius | "Top entries are read" meaning | MEDIUM | Design obviously general-purpose selector |
| B1 | Shopping Sessions | 20% variability in final retiming | HIGH | Design for robust performance, not edge optimization |
| C1 | Mech Royale | Protocol.md sections 6+ missing | HIGH | Download starter kit for complete spec |
| D3 | Shopping Sessions | Hidden data edge case distribution | HIGH | Use generator for stress testing |

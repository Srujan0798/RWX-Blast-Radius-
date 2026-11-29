# Restrictions and Disqualification Conditions

**Evidence Type:** [VERIFIED FACT]
**Sources:** SRC-002, SRC-003, SRC-004, SRC-001
**Date:** 2026-11-21

---

## Competition-Wide Disqualification Conditions

1. **Code sharing between teams:** "A submission with the same repository, commit or archive as another team's is disqualified, the later one." [VERIFIED FACT]

2. **Private repository at results time:** "An entry we cannot fetch or restore for the final scores nothing." [VERIFIED FACT]

3. **Missing commits:** "Keep your repository public, with every commit you submitted still in it, until results are published." [VERIFIED FACT]

4. **Non-MIT license:** "Anything built in this hackathon must be released under the MIT License." [VERIFIED FACT]

5. **Failure to explain top entries:** "Top entries are compared, and you may be asked to explain yours." [VERIFIED FACT]

---

## Blast Radius — Specific Restrictions

### Prohibited (Disqualification Risk)
1. **Patch-to-failing-test lookup tables:** "No answers worked out ahead of time and looked up by patch: no table from a patch, or from a kind of edit, to the tests it breaks." [VERIFIED FACT]
   - No memorized mappings from patch hash to test set
   - No memorized mappings from edit type to test set
   - No pre-computed answers keyed by patch content

2. **Downloading from team-controlled addresses:** "Nothing from an address your team controls, because the final rebuilds every image after the cutoff." [VERIFIED FACT]

3. **Submodules and LFS:** "Git submodules and Git LFS files are not fetched." [VERIFIED FACT]

### Permitted
1. Coverage maps built from the pinned commit
2. Import maps built from the pinned commit
3. Fixture maps built from the pinned commit
4. Build-time test execution to generate maps
5. Any language, any libraries, any AI

### Rejection Conditions (Not Disqualification, But No Score)
1. More than 8 workers for a commit
2. Duplicate test numbers in a commit
3. Test numbers not in tests.json
4. Non-JSON output on stdout
5. More than 2 MB total stdout output
6. Crash, timeout, memory limit overrun
7. Failed build
8. Broken rule in output format

---

## Shopping Sessions — Specific Restrictions

### Prohibited
1. **Data in repository:** "Keep the repository at most 50 MB with no data checked in, because the dataset is mounted at run time." [VERIFIED FACT]

### Rejection Conditions
1. Wrong table (binary correctness failure)
2. Crash
3. Memory limit exceeded
4. Disk limit exceeded (50 GB /output+/scratch)
5. stdout limit exceeded (50 MB)
6. Time limit exceeded (5 min practice, 3 min final)
7. Failed dev set validation (shows differing rows)

---

## Mech Royale — Specific Restrictions

### Prohibited
1. **Root-dependent installations:** "Install packages system-wide (not `pip install --user` or into `/root`)." [VERIFIED FACT]
2. **Disk writes outside /tmp:** "Write files only to `/tmp`." [VERIFIED FACT]
3. **Network access at runtime:** Prohibited by sandbox

### Rejection Conditions
1. Failed conformance check (check/check.py)
2. Build failure
3. More than 2% late answers during conformance check
4. Schema-invalid actions
5. Non-protocol output on stdout

### Important Note
"A bot that crashes or stops answering stays in any match as a sitting target and is scored, not rejected." [VERIFIED FACT]
This means a crash does NOT disqualify you — it just gives you 0 points for remaining matches.

---

## Boundary: Permitted vs Prohibited Analysis (Blast Radius)

The critical boundary for Blast Radius is between **general-purpose static analysis** and **patch-specific pre-computation**.

### PERMITTED
- Building a coverage map: "for each source line, which tests execute it?" — general, works for any patch
- Building an import graph: "which tests import which modules?" — general, works for any patch
- Building a call graph: "which tests call which functions?" — general, works for any patch
- Risk stratification: "this patch changes many files, run more tests" — general heuristic

### PROHIBITED
- Building a lookup table: "patch hash 0x1234 → run tests [5, 12, 88]" — specific to a patch
- Building an edit-type table: "changes to parser.py line 42 → run test_parser::test_x" — specific to a location
- Memorizing sample commit answers: "commit k7q2 breaks tests [12, 845, 901]" — specific to a commit

### The Principle
If the analysis product works for ANY patch to the codebase, it is permitted.
If the analysis product only works for specific known patches, it is prohibited.

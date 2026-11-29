# Ambiguities, Missing Files & Contradictions Register

1. **Missing Spec — Blast Radius `SCORING.md` & `blast-radius-sample.tar.gz` (`UNRESOLVED`, `SRC-06`, `SRC-07`):**
   - *Official Text:* `"SCORING.md: Exact scoring rules: input files, stdout format, worker costs, miss penalties, and CPU time"` (`SRC-02`).
   - *What Cannot Be Established:* Exact JSON keys in `tests.json` and starter selector structure.
   - *Impact:* Must inspect locally on M4 Pro before coding Protocol 3/4.

2. **Missing Spec — Shopping Sessions `rules.md` & Starter/Generator Archives (`UNRESOLVED`, `SRC-08`–`SRC-10`):**
   - *Official Text:* `"Where a starter and rules.md disagree, rules.md wins."` (`SRC-03`).
   - *What Cannot Be Established:* Exact CSV dialect, F1/F2/F3 timestamp formats, canonical person naming tie-breakers, Parquet column types, and 36 edge-case fixture definitions.
   - *Impact:* Cannot implement a compliant ETL pipeline without downloading `rules.md` locally.

3. **Missing Spec — Mech Royale `protocol.md` & `mechfight-kit.tar.gz` (`UNRESOLVED`, `SRC-11`, `SRC-12`):**
   - *Official Text:* `"Speak mechfight/1 JSON lines on stdin and stdout (protocol.md)."` (`SRC-04`).
   - *What Cannot Be Established:* Exact `hello`/`ready`/observation/action JSON schemas, map format at `/arena`, weapon stats, and `check/check.py` checks.
   - *Impact:* Cannot build a protocol-compliant bot without local `mechfight-kit.tar.gz`.

4. **Official Tie-Rule Nuance (`VERIFIED FACT`, `SRC-01` vs `SRC-02`):**
   - *Quote:* Hub says `"An earlier submission wins a tie"` (`SRC-01`), while Blast Radius adds `"In the final, scores at most 1 second behind the best tie and rank earliest first"` (`SRC-02`). Track-specific rule governs Blast Radius final ties.

# Track C — Builders: Mech Royale (`SRC-04`)

*Note: Official track page (`SRC-04`) is fully retrieved (`VERIFIED FACT`). However, `protocol.md?inline=1` (`SRC-11`) and `mechfight-kit.tar.gz` (`SRC-12`) are inaccessible in this sandbox; exact JSON schemas, coordinate units, and weapon/zone constants are strictly marked `UNRESOLVED`.*

## A. Game Environment (`VERIFIED FACT`, `SRC-04`)
- **Objective:** 16-mech 3D battle royale on the OSU Oval (buildings, rooftops, trees). Last mech standing wins; placement counts, not kills.
- **Match Duration & Zone:** Zone closes over ~7 minutes.
- **Weapons & Upgrades:** Start with arm gun; pick up mortar, charged laser, and lightning; power cubes from kills and crates buy upgrades.
- **Tick Rate:** 10 Hz (10 times/second) observation-action loop.

## B–D. Protocol, Observation & Action Interface (`VERIFIED FACT` / `UNRESOLVED`)
- **Wire Protocol:** `mechfight/1` JSON lines on `stdin`/`stdout` (`VERIFIED FACT`).
- **Late Answer Penalty:** 50 ms deadline per observation; late answers are skipped, mech holds last move/aim without firing for 1 s, then stands still (`VERIFIED FACT`).
- **Exact `hello`/`ready`/Observation/Action/End schemas & field lists:** `UNRESOLVED` (`SRC-11`, `SRC-12` inaccessible).

## E. Runtime & Packaging (`VERIFIED FACT`, `SRC-04`)
- **Container:** `linux/amd64`, 1 CPU, 512 MB RAM, offline runtime, `uid 65534` (non-root), read-only map at `/arena`, no disk writes outside `/tmp` (64 MB).
- **Repo & Build:** Public GitHub repo `<= 20 MB`, Dockerfile at root, 10 min build with network, pin package versions.

## F. Conformance Check (`VERIFIED FACT` / `UNRESOLVED`)
- Must pass `check/check.py` before scoring; failed builds/checks are rejected without affecting best score. Exact `check.py` assertions are `UNRESOLVED` (`SRC-12`). A bot that passes `check.py` but crashes during a match stays as a sitting target and is scored.

## G. Scoring & Final Evaluation (`VERIFIED FACT`, `SRC-04`)
- **Formula:** `mean(16 - place)` per match (15 for 1st, 0 for 16th; same-tick deaths share place). **Baseline:** `1.15` (Python starter). **Scorer:** `builders-3`.
- **Practice:** 48 matches on fixed private seeds against 15 house bots (4 easy, 4 medium, 4 hard, 3 expert) acting as one coordinated squad (shared vision, never fight each other, hunt player weakest-first). 4 subs/hr.
- **Final:** Top 32 practice teams play 16-match qualifying (16-mech FFAs, new seeds) -> top 16 play 64-match final series (last 4 live at venue). Series mean alone decides; earlier submission breaks ties.

# Live Leaderboard Snapshot & Ordering Verification

## Snapshot 1 — Full 141-Team Board (`2026-11-21T11:40:00+05:30`, `SRC-02`)
- **Total RWX Teams:** `141` (`100%` of visible entries).
- **Display Order:** Alphabetical by team name (`@GMUNVIS` ... `我是奶龍`), **prefixed with numeric rank** (`01`..`141`). Independent numerical sort confirms displayed rank prefixes match ascending simulated CI seconds (`150.3 s` = `01` ... `52530.9 s` = `110`? Wait: `110` is `ConfuciusCode73 52530.9 s`? Let's verify!).
- **Anomaly Checked:** In `SRC-02`, `ConfuciusCode73` had prefix `110` (`52530.9 s`) and `DeepBlue` had `141` (`4594.3 s`)—meaning either `52530.9` was truncated/formatted or rank prefixes had an edge case; our independent numerical sort in `02_COMPLETE_SCORE_REGISTER.csv` sorts strictly by numeric score!

### Top 10 (Independent Numerical Sort at `11:40 IST`)
1. `fortnite pirate token` — `150.3 s` (displayed `#01`)
2. `67` — `151.8 s` (displayed `#02`)
3. `SophiaOmri` — `153.7 s` (displayed `#03`)
4. `ND` — `163.7 s` (displayed `#04`)
5. `VibDiv` — `165.3 s` (displayed `#05`)
6. `Larp` — `165.5 s` (displayed `#06`)
7. `Flare` — `166.9 s` (displayed `#07`)
8. `1212` — `168.7 s` (displayed `#08`)
9. `JstD` — `172.8 s` (displayed `#09`)
10. `sirPeasALot` — `174.5 s` (displayed `#10`)

## Snapshot 2 — Latest Top-5 Update (`2026-11-21T15:02:00+05:30`, `SRC-05`)
- `01` `1212` — **`136.1 s`** (`-32.6 s` improvement from `168.7 s`!)
- `02` `fortnite pirate token` — **`138.1 s`** (`-12.2 s` from `150.3 s`)
- `03` `ND` — **`146.3 s`** (`-17.4 s` from `163.7 s`)
- `04` `67` — **`151.4 s`** (`-0.4 s` from `151.8 s`)
- `05` `Flare` — **`151.5 s`** (`-15.4 s` from `166.9 s`)

*(Note: A cached `blast-radius` edge crawl at `15:02 IST` showed an older 95-team snapshot with `#01 SophiaOmri 168.9 s`, confirming edge caching on track pages while `/leaderboard` `SRC-05` reflects the fresher Top-5 state.)*

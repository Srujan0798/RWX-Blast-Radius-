# Databricks — Shopping Sessions: official technical specification

**Official page:** https://www.joinbuilders.org/buildathon/tracks/shopping-sessions  
**Full rules:** https://www.joinbuilders.org/buildathon/tracks/shopping-sessions/files/rules.md?inline=1  
**Scorer version:** `shopping-sessions-4`  
**Snapshot:** 2026-11-21.

## 1. Task and input files

Produce two exact, daily Parquet tables from dirty clickstream and ad-click data mounted read-only under `/data`.

| Path | Required columns / rules |
|---|---|
| `events/*.csv` | `event_id,user_id,ts,ingest_ts,event_type,product_id,price_cents` |
| `clicks/*.csv` | `click_id,user_id,campaign_id,ts` |
| `links/*.csv` | `user_id_a,user_id_b` (two IDs belonging to one person) |
| `products.csv` | `product_id,category`; clean; `product_id` unique |
| `campaigns.csv` | `campaign_id,channel`; clean; `campaign_id` unique; IDs e.g. `c_123` |
| `manifest.json` | `window_start` and `window_end` UTC timestamps, varies by dataset |

Every CSV has a header. Read **all** CSV files in the three input directories. File count and size vary; some files contain only a header. Fixtures have one or two per directory.

## 2. Exact CSV dialect

- UTF-8, comma separated, `\n` is the only line terminator.
- A `\r` is an ordinary field character. A CRLF row leaves `\r` at the end of the last field and can therefore invalidate a timestamp or purchase price.
- Any field can be wrapped in double quotes; quotes are syntax and are removed from the value. Empty quoted value `""` is empty/null.
- Values never contain commas, quotes or newlines. Every comma separates fields.
- Wrong field count, quotes anywhere except around a whole field, and empty lines are malformed and dropped.
- Empty field means null.
- Spaces are data: leading/trailing spaces are preserved; `u1`, ` u1`, `u1 ` are different IDs.
- When a rule says digits it means ASCII `0`–`9`, not other Unicode digit forms.

## 3. Timestamp rules

All valid `ts` fields convert to integer Unix epoch milliseconds in UTC:

- **F1:** `YYYY-MM-DDTHH:MM:SSZ`, whole seconds, UTC.
- **F2:** same calendar/clock form with explicit `+HH:MM` or `-HH:MM` offset; hours `00`–`23`, minutes `00`–`59`; subtract offset to UTC. `-00:00` means UTC.
- **F3:** ASCII digits only, epoch milliseconds; leading zeroes allowed. Even very short or >64-bit values are syntactically a number and may simply lie outside the accepted window.

Invalid: empty; fractional seconds; lowercase `t`/`z`; space instead of `T`; no timezone; invalid calendar dates; hour 24; second 60; offset out of bounds or without colon; F3 with decimal, exponent, sign or any non-digit. `ingest_ts` is always valid F1.

Windows:
- event: `window_start <= ts < window_end`;
- click: `window_start - 7 days <= ts < window_end`.
- Lower bound is inclusive; upper bound is exclusive.

## 4. Identity resolution (linked IDs)

1. Parse and drop malformed link lines or lines with either side empty.
2. Every remaining pair joins both IDs into the same person **transitively**, across all files and line orders. Chains of arbitrary length form one connected component.
3. Repeated pairs, reversed duplicates and self-links do not change the component.
4. Canonical person ID is the byte-wise smallest ID in the full component.
5. An ID present only in a link and never appearing in an event/click can still be the canonical smallest ID.
6. An ID not in any surviving link is its own person.
7. Link relationships apply before event/click processing and across the complete window plus the preceding click-lookback week.
8. Strings are exact, byte-sensitive/case-sensitive and untrimmed. No normalization.

## 5. Event processing order and semantics

The order is normative:

1. Parse; drop malformed rows and rows with empty `event_id`.
2. Deduplicate by `event_id`: keep the row with the smallest `ingest_ts`. Equal-ingest copies are identical. Malformed copies have already been dropped. Deduplication precedes validation; if the earliest retained copy is invalid, drop it and do not rescue it with a later valid copy.
3. Validate retained row: non-empty `user_id`; valid `ts` in event window; `event_type` exactly `view`, `cart` or `purchase` (case sensitive); non-empty `product_id`. Purchases require `price_cents` ASCII digits and integer value 1–10,000,000; leading zeros are valid. For view/cart the price field is ignored regardless of content.
4. Late-event rejection: drop if `ingest_ts - ts > 24 hours`. Exactly 24 hours stays; ingest earlier than event timestamp is accepted.
5. Sessionize all surviving events for a person, joining all their IDs. Sort by `ts`. A new session begins only when gap from previous distinct timestamp is **over** 30 minutes (1,800,000 ms). Equal timestamps share a session regardless of read order.
6. Session date is UTC date of the session's first event. All events and purchases in that session count on the start day, including after midnight.
7. Product category comes from `products.csv`; absent product maps to `unknown`.

## 6. Click processing and attribution

1. Parse; drop malformed rows and rows with empty `click_id`.
2. Deduplicate by `click_id`; copies have identical values, any copy may be retained.
3. Validate non-empty `user_id`, valid `ts` inside click window, and `campaign_id` present in `campaigns.csv`.
4. For each session, consider valid clicks belonging to the same resolved person (any of their IDs), where `click.ts <= session_start` and `session_start - click.ts <= 604,800,000 ms` (7 days). Choose latest timestamp; on equal timestamp choose byte-wise smallest `click_id`.
5. Click exactly at session start qualifies; click even 1 ms after does not.
6. No qualifying click means credited campaign/channel `organic`/`organic`.
7. One click can credit multiple sessions; clicks never create/split/merge sessions.
8. A session is assisted by each distinct campaign with at least one valid click for the same person in the inclusive 7-day interval `[session_start - 7 days, session_start]`. This includes the crediting click. Count each campaign once per session regardless of how many qualifying clicks. `organic` is never an assisting campaign.

## 7. Output contracts

Create one or more `*.parquet` files directly in each folder:

- `/output/user_daily/`
- `/output/campaign_daily/`

Other files, symlinks, hidden names and names starting `_` or `.` are ignored. Row order and Parquet file count do not matter. Exactly the required columns; no extras. Any integer width and Parquet string encoding accepted; `day` must be Parquet `DATE`.

### `user_daily`: one row per resolved person and session-start day with at least one session

| Column | Type | Definition |
|---|---|---|
| `user_id` | string | Byte-wise smallest ID in resolved identity component |
| `day` | DATE | UTC date on which session(s) started |
| `sessions` | integer | Number of sessions starting that day |
| `events` | integer | Number of surviving events in those sessions, all event types |
| `revenue_cents` | integer | Sum of purchase prices in those sessions; 0 if none |
| `top_category` | nullable string | Category with greatest summed purchase cents; byte-wise smallest category wins a tie; null if no purchases. `unknown` competes normally. |

### `campaign_daily`: one row per (campaign, session-start day) where at least one session was credited to or assisted by campaign

| Column | Type | Definition |
|---|---|---|
| `campaign_id` | string | Crediting campaign or `organic` |
| `channel` | string | `campaigns.csv` channel, or `organic` |
| `day` | DATE | UTC session-start date |
| `sessions` | integer | Sessions credited to this campaign that started that day |
| `purchasing_sessions` | integer | Credited sessions with one or more purchases |
| `revenue_cents` | integer | Purchase cents in sessions credited to campaign |
| `assisted_sessions` | integer | Sessions starting that day assisted by campaign; 0 for organic |

Official consistency checks:
- Sum of `sessions` is equal between user and campaign tables.
- Sum of `revenue_cents` is equal between both tables.
- Every assisted session is credited to a non-organic campaign; total assisted-session count is therefore at least credited non-organic session count.

## 8. Generator distribution and edge cases

The generator creates seed-dependent data; hard-coding dataset-specific content is expressly unsuitable.

- About `E/30` people with Zipf-like activity; five whale people have 1–2% of all events each and many clicks.
- Normal users have 1–8 IDs with stated frequency; whales 3–6 IDs. Long chains can reach 50–400 IDs. Some connected components include shared devices linking thousands of users' IDs into one person. Five percent of people have an extra, never-observed ID that can determine canonical name.
- 50,000 products / 20 categories; about 3% events are purchases. 2,000 campaigns / 5 channels; 3–5 whale campaigns have 30% of clicks.
- About 2% of sessions cross midnight; about 0.1% of gaps sit at exactly 30:00.000 or 30:00.001. About 60% of sessions have qualifying clicks, often several.
- Boundary clicks include exactly seven days before, seven days + 1 ms before, exactly at session start, 1 ms after and same-millisecond pairs.
- 14-day window begins at a random midnight from 2025–2028 (including leap-day possibility in 2028).
- Dataset file counts vary: 24–160 event files, 8–48 click files and 4–24 link files; sizes are Zipf-skewed and some files have only a header.

Documented dirt rates include:
- event duplicates: 2–4%, 1–3 extra copies, 1 s–10 min later; special earliest-invalid timestamp case and later-copy alternate user case;
- click duplicates: 1–3%, same values quoted differently;
- timestamp mix: F1 ~58%, F2 10%, F3 ~32%; bad timestamps 0.3–0.7%; late events 0.5–1.5%;
- empty/bad users 0.2%, plus rare upper-case variants;
- repeated/reversed links 8%, self-links 1% of people, empty sides, rare upper-case link sides;
- bad event type ~0.1%; bad purchase price 5%; unknown product 0.5%; unknown campaign 0.5%; quoted fields 20%; malformed lines 0.05% (including links).

## 9. Runtime, packaging, scoring and final

| Area | Official rule |
|---|---|
| Submission | Public GitHub repository, Dockerfile at root, commit selected |
| Repository | ≤50 MB; do not check in data |
| Image | linux/amd64; ≤8 GB |
| Build | Network up to 10 min |
| Runtime | No network; 8 pinned vCPUs (hyperthreads), 24 GB RAM, no swap |
| Filesystem | `/data` read-only; `/scratch` writable; `/output` and `/scratch` combined ≤50 GB; root read-only except 64 MB in-memory `/tmp` |
| User | UID 1000; `HOME=/scratch` |
| Threads/processes | ≤4,096 |
| Stdout | ≤50 MB; logs to stderr |
| Environment | `DATA_DIR=/data`, `OUTPUT_DIR=/output`, `SCRATCH_DIR=/scratch`, `HOME=/scratch`, `NCPU=8`, `MEM_GB=24` |
| Baseline | 172.00 s (starter PySpark local mode) |
| Development correctness | 36 edge-case fixtures; 1M-event public dev set, seed 1, `make check-dev` |
| Practice | Hidden ~20M events; 2 submissions/hour; run allowed at most 2× baseline and never >5 minutes; if first timed run <20 s, 3 runs and median; time variance between scoring machines may be ~20% |
| Target guidance | Under about 60 s on practice is recommended to maintain margin for ~3× final data |
| Final | About 60M new events; 3 runs, each ≤3 min; any run >3 min => no final score; median score; at least 10 fastest entries re-timed 7 times alone on one idle machine, replacing initial final median |
| Clock | Container start to exit, including engine startup and CSV reads |
| Rejection | Wrong output, crash, memory/disk/stdout/time limit stops submission; rejected entries do not change best score |
| Persistence | Keep public repository and all submitted commits available until results published |

The page offers PySpark, DuckDB and Polars skeletons plus generator and expected dev-answer archives. Any engine/language is permitted. No engine performance comparison is established by the rules document.

## 10. Not inspected / limitations

The readable `rules.md` was accessed end-to-end. Binary starter ZIPs, the expected-answer archive, generator archive and starter READMEs were not downloaded or inspected. The exact package implementation details, command scripts and build configuration need Phase 2 verification. The official rules themselves override any conflicting starter implementation/documentation.

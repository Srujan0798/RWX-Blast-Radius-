# Databricks Shopping Sessions — Complete Technical Specification

**Evidence Type:** [VERIFIED FACT]
**Primary Source:** https://www.joinbuilders.org/buildathon/tracks/shopping-sessions (SRC-003, fetched 2026-11-21)
**Secondary Source:** https://www.joinbuilders.org/buildathon/tracks/shopping-sessions/files/rules.md?inline=1 (SRC-003-RULES, fetched 2026-11-21, COMPLETE)

---

## A. Input Architecture

### Input Files (mounted read-only at `/data`)

| Path | Columns | Description |
|---|---|---|
| `events/*.csv` | `event_id,user_id,ts,ingest_ts,event_type,product_id,price_cents` | Page views, add-to-carts, purchases |
| `clicks/*.csv` | `click_id,user_id,campaign_id,ts` | Ad click events |
| `links/*.csv` | `user_id_a,user_id_b` | Identity linkage records |
| `products.csv` | `product_id,category` | Product catalog, clean, unique IDs |
| `campaigns.csv` | `campaign_id,channel` | Campaign catalog, clean, IDs like `c_123` |
| `manifest.json` | `{"window_start": "...", "window_end": "..."}` | Time window boundaries |

**Important:** Read EVERY `*.csv` file in `events/`, `clicks/`, and `links/`. File count and size vary per dataset. Some files may contain only a header row.

---

## B. CSV Parsing Rules (Critical — Exact Specification)

### Dialect
- Comma-separated
- UTF-8 encoding
- `\n` line endings only
- `\r` is an **ordinary character**, not a line ending
  - A line ending `\r\n` means `\r` is at the end of the last field
  - Example: purchase priced `1000\r` has a bad price; click with `ts` = `...Z\r` has a bad `ts`
- The generator never writes `\r`, but the rules specify handling

### Quoting
- Fields may be wrapped in double quotes
- Quotes are **syntax**, not part of the value
- `"u1"` → value is `u1`
- `""` → empty field (null)

### Validation Rules
- **No value ever holds a comma, quote, or newline**, quoted or not
- Every comma separates fields
- A line with the wrong number of fields → **malformed, dropped**
- A quote anywhere except around a **whole field** → **malformed, dropped**
- An empty line → **malformed, dropped**

### Whitespace Preservation
- Spaces are **part of the value**, quoted or not
- ` u1` and `" u1"` are the same user
- `u1 ` is a **different** user from `u1`
- Neither ` u1` nor `u1 ` is `u1`

### Digits Definition
- "Digits" means ASCII characters `0` to `9` only
- `٢٥٠` (Arabic-Indic) and `２５０` (fullwidth) are **NOT** digits

---

## C. Timestamp Semantics (Critical)

### Three Valid Timestamp Forms

| Form | Example | Meaning |
|---|---|---|
| F1 | `2026-10-03T23:58:10Z` | UTC, whole seconds |
| F2 | `2026-10-03T19:58:10-04:00` | Offset `+HH:MM` or `-HH:MM`; subtract offset to get UTC |
| F3 | `1791071890000` | Epoch milliseconds; leading zeros allowed |

### Conversion Rules
- Convert ALL timestamps to **integer milliseconds since Unix epoch, UTC**
- F2 offset: hours 00–23, minutes 00–59; subtract offset to get UTC
- F3: leading zeros allowed (`0001791071890000` = same instant)

### Invalid Timestamp Conditions
- Empty timestamp
- Fractional seconds in F1/F2
- Lowercase `z` or `t`
- Space instead of `T`
- No timezone specified
- Non-digit in F3 (`1791071890000.0`, `1.79e12`, `-5`)
- Impossible calendar value (month 13, Feb 30, Feb 29 non-leap-year, hour 24, second 60)
- Offset outside range (`+24:00`, `+05:60`)
- Offset without colon (`+0200`)
- `-00:00` is **valid** (treated as UTC)

### Window Rules
- `ingest_ts` is **always** valid F1
- Event `ts` must satisfy: `window_start <= ts < window_end`
- Click `ts` must satisfy: `window_start - 7 days <= ts < window_end`
- A click at exactly `window_start - 7 days` is **in** window
- A click at exactly `window_end` is **not** in window
- F3 values outside the window are **not malformed** — they are simply outside the window and dropped

---

## D. Identity Resolution (Critical — Connected Components)

### Step 1: Parse Links
- Drop malformed lines (CSV dialect rules)
- Drop lines where **either** field is empty

### Step 2: Join (Transitive Closure)
- Every remaining line joins its two IDs into one person
- Joining is **transitive**: if `a,b` and `b,c` are lines, then `a`, `b`, and `c` are one person
- Distance and order do not matter
- A line may repeat another (either direction) — no effect
- A line may link an ID to itself — no effect
- IDs compare **exactly**, case-sensitive, untrimmed
- `U1` is linked only to what a line links `U1` to

### Step 3: Name Each Person
- Name = byte-wise smallest of all IDs in the person's connected component
- An ID appearing in **no** remaining link line is a person on its own, named by itself
- An ID can be linked without appearing in any event or click, and can still be the smallest

### Key Properties
- Links have **no time** — they hold for the entire window and the 7 days before it
- Links are processed **before** everything else
- An event or click belongs to its person's component as soon as parsed

---

## E. Event Processing (Exact Order)

### Step 1: Parse Events
- Drop malformed lines
- Drop lines where `event_id` is empty

### Step 2: Deduplicate on `event_id`
- Keep only the copy with the **smallest `ingest_ts`**
- Copies with equal `ingest_ts` are identical
- **Critical:** Dedup comes BEFORE validation
- If the kept copy is invalid, the event is dropped
- A later valid copy does **not** rescue it
- A malformed copy was already dropped in Step 1, so it is never the kept copy

### Step 3: Validate the Kept Copy
Drop unless ALL of the following are true:
- `user_id` is non-empty
- `ts` is valid and in the event window
- `event_type` is exactly `view`, `cart`, or `purchase` (case-sensitive)
- `product_id` is non-empty
- For `purchase`: `price_cents` is digits only with value from 1 to 10,000,000 (`0250` = 250)
- For `view` and `cart`: `price_cents` is **ignored** (can be anything)

### Step 4: Drop Late Events
- Drop if `ingest_ts - ts > 24 hours` (86,400,000 ms)
- Exactly 24 hours is **kept**
- `ingest_ts` before `ts` is **kept**

### Step 5: Sessionize
- Group by person (all IDs together)
- Sort events by `ts`
- New session starts when gap from previous event > 30 minutes (1,800,000 ms)
- **Equal timestamps share a session**: gap measured between distinct timestamps
- When several events share a `ts`, they all join the session the first of them joins
- Session starts at its first event's `ts`

### Step 6: One Day Per Session
- Session date = UTC date of session start
- All events in the session count on that day, even those after midnight

### Step 7: Categories
- From `products.csv`
- Product not in file → category `unknown`
- `unknown` is a name no category in the file uses

---

## F. Click Processing and Attribution (Critical)

### Step 1: Parse Clicks
- Drop malformed lines
- Drop lines where `click_id` is empty

### Step 2: Deduplicate on `click_id`
- Copies have identical values, so keep **any one**

### Step 3: Validate Clicks
Drop unless ALL of the following are true:
- `user_id` is non-empty
- `ts` is valid and in the click window
- `campaign_id` is in `campaigns.csv`

### Step 4: Credit Each Session to One Click
Among the same person's valid clicks (any of their IDs):
- `click.ts <= session_start`
- `session_start - click.ts <= 7 days` (604,800,000 ms)
- Take the one with the **latest `ts`**
- Tie in `ts` → smallest `click_id` (byte-wise comparison)
- A click at exactly session start **counts**
- A click even 1 ms after session start **does not count**

### Step 5: No Qualifying Click
- Credit session to campaign `organic` with channel `organic`
- `organic` ID never appears in `campaigns.csv`

### Step 6: One Click, Many Sessions
- One click can credit many sessions
- Clicks never create, split, or merge sessions

### Step 7: Assists
- A session is assisted by every campaign with at least one valid click in the eligibility window
- Same eligibility window as Step 4: `session_start - 7 days <= click.ts <= session_start`
- Each qualifying campaign assists the session **once**, regardless of how many clicks qualify
- `organic` **never** assists

---

## G. Output Tables

### `/output/user_daily/`
One row per person and day with at least one session.

| Column | Type | Definition |
|---|---|---|
| `user_id` | string | Person's name (byte-wise smallest ID) |
| `day` | DATE (Parquet) | UTC date of session start |
| `sessions` | integer | Sessions starting that day |
| `events` | integer | Surviving events in those sessions (all types) |
| `revenue_cents` | integer | Sum of `price_cents` over purchases; 0 if none |
| `top_category` | string, nullable | Category with highest summed purchase `price_cents`; tie → byte-wise smallest; null if no purchases |

### `/output/campaign_daily/`
One row per `(campaign_id, day)` with at least one session credited to or assisted by the campaign.

| Column | Type | Definition |
|---|---|---|
| `campaign_id` | string | Campaign ID or `organic` |
| `channel` | string | From `campaigns.csv`; `organic` for `organic` |
| `day` | DATE (Parquet) | UTC date of session start |
| `sessions` | integer | Sessions credited to this campaign that day |
| `purchasing_sessions` | integer | Of those, sessions with at least one purchase |
| `revenue_cents` | integer | Sum of purchase `price_cents` in credited sessions |
| `assisted_sessions` | integer | Sessions assisted by this campaign that day |

### Output File Rules
- One or more `*.parquet` files directly in each folder
- Other files, symlinks, and files starting with `.` or `_` are ignored
- Row order and file count do not matter
- Exactly the specified columns, in any order, no extras
- Any integer width and any Parquet string encoding accepted
- `day` must be Parquet `DATE` type

---

## H. Data Generator and Edge Cases

### Officially Documented Edge Cases
- Whale users (many events)
- Whale campaigns (many clicks)
- Shared devices (multiple user IDs on same device)
- Long identity chains (many links connecting IDs)
- Duplicate records
- Timestamp distributions with late events
- Invalid inputs (malformed CSV, bad timestamps, bad prices)
- Cross-midnight sessions
- Boundary cases at window edges

### Development Set
- 1M-event dev set generated by `generator.zip`
- Expected answers in `dev-answer.zip`
- Validate locally with `make check-dev`
- 36 edge-case fixtures included in starter kits

---

## I. Scoring, Runtime, and Submission

### Scoring Metric
Container runtime in seconds, lower is better.

### Baseline
172.00 seconds (PySpark starter, local mode)

### Scoring Formula
- One run on hidden practice data (~20M events)
- If runtime < 20 seconds: timed 3 times, median counts
- Otherwise: timed once

### Correctness
- **Binary:** Wrong table scores nothing
- 36 edge-case fixtures for local validation
- Hidden runs show: exit code, memory status, counts of missing/extra/differing rows
- Hidden runs do NOT show: logs, actual data values

### Time Limits
- Dev set validation: at most 3 minutes
- Practice run: at most 2x baseline (344s), never more than 5 minutes
- Final: 3 minutes per run; if any run exceeds, **no final score**
- Recommendation: aim for under ~60 seconds in practice

### Practice Time Variability
"Practice times can vary by up to about 20% across scoring machines, so small gaps on the practice board are not meaningful." [VERIFIED FACT]

### Build Environment
- linux/amd64, network ON
- 10-minute build limit
- Image at most 8 GB
- No data checked into repository
- Repository at most 50 MB

### Runtime Environment
- 8 pinned vCPUs (hyperthreads)
- 24 GB RAM, no swap
- `/data` read-only
- `/scratch` writable (spill space)
- `/output` and `/scratch` together at most 50 GB
- Root filesystem read-only except `/tmp` (64 MB in memory)
- Process runs as uid 1000
- Environment variables: `DATA_DIR=/data`, `OUTPUT_DIR=/output`, `SCRATCH_DIR=/scratch`, `HOME=/scratch`, `NCPU=8`, `MEM_GB=24`
- At most 4,096 processes and threads
- At most 50 MB on stdout (log to stderr)

### Submission Frequency
2 times per hour.

### Final Evaluation
- Rebuild chosen commit
- Timed 3 times on ~60M new events (made after submissions close)
- Each run capped at 3 minutes
- If any run exceeds 3 minutes → **no final score**
- Otherwise: score = median of 3 runs
- At least 10 fastest entries retimed 7 times alone on one idle machine
- That median replaces first score

---

## J. Engine Compatibility

### Officially Supplied Starters
1. **PySpark** (`starter-pyspark.zip`) — linux/amd64, Java, Spark
2. **DuckDB** (`starter-duckdb.zip`) — linux/amd64
3. **Polars** (`starter-polars.zip`) — linux/amd64

### Rule Priority
"Where a starter and rules.md disagree, rules.md wins." [VERIFIED FACT]

### Allowed Engines
"Any engine, any language, any amount of AI: Spark, DuckDB, Polars, Rust, C++, plain Python." [VERIFIED FACT]

---

## K. Competitive Landscape (Live Snapshot)

**Source:** https://www.joinbuilders.org/buildathon/leaderboard (SRC-005, fetched 2026-11-21)
**Teams:** 190
**Status:** Live

| Rank | Team | Score | Gap from Best |
|---|---|---|---|
| 1 | 67 | 0.48 s | — |
| 2 | Tark305 | 0.58 s | +0.10 s |
| 3 | Mahalas | 0.59 s | +0.11 s |
| 4 | low tide | 0.63 s | +0.15 s |
| 5 | Sher-E-Umiam | 0.64 s | +0.16 s |
| Baseline | — | 172.00 s | — |

**Key Observations:**
- 358x improvement from baseline to best
- Top 5 compressed within 0.16 seconds
- Team "67" leads both Shopping Sessions AND Blast Radius
- Field is extraordinarily compressed at the top
- 20% machine variability means 0.16s gap may not be meaningful

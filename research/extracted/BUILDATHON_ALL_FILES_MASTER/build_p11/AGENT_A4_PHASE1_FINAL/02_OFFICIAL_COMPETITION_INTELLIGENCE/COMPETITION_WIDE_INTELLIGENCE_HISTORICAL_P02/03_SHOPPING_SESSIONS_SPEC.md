# 03 — DATABRICKS SHOPPING SESSIONS: COMPLETE TECHNICAL SPECIFICATION

P02 FILE 03 | AGENT A1 | 2026-11-21
PRIMARY SOURCE: S006 rules.md (full document captured, 101 lines) + S003/S001 track page + S012b leaderboard snapshot.

## A. Input architecture

All inputs mounted READ-ONLY at /data. Every CSV has a header row. [S006 L4]

| Path | Columns | Notes |
| --- | --- | --- |
| events/*.csv | event_id,user_id,ts,ingest_ts,event_type,product_id,price_cents | Read EVERY *.csv; file count and sizes vary per dataset ("a few large files, many small ones, and some that hold only the header") |
| clicks/*.csv | click_id,user_id,campaign_id,ts | Same read-all rule |
| links/*.csv | user_id_a,user_id_b | Two IDs of one person; read all |
| products.csv | product_id,category | Clean; product_id unique |
| campaigns.csv | campaign_id,channel | Clean; campaign_id unique; IDs like c_123 |
| manifest.json | {"window_start":"2026-10-01T00:00:00Z","window_end":"2026-10-15T00:00:00Z"} | Different for every dataset [S006 L12] |

Env vars: DATA_DIR=/data, OUTPUT_DIR=/output, SCRATCH_DIR=/scratch, HOME=/scratch, NCPU=8, MEM_GB=24. [S003]

## B. CSV dialect (exact) [S006 L15]

- Comma-separated, UTF-8, \n line endings. ONLY \n ends a line: a \r is an ordinary character inside the field (a line ending \r\n leaves "\r" at the end of the last field -> bad price / bad ts downstream). Generator never writes \r.
- Any field may be wrapped in double quotes; quotes are syntax, not value ("u1" is u1; "" is empty).
- No value ever contains a comma, quote, or newline (quoted or not).
- Empty field = null.
- Malformed (dropped): wrong field count; a quote anywhere except around a whole field; empty line.
- Spaces are part of the value: " u1" and " u1" (quoted) are the same; "u1 " is another; neither equals "u1".
- "Digits" means ASCII 0-9 only; other Unicode digit characters are not digits.
- 20% of fields are randomly quoted in generated data.

## C. Timestamp semantics [S006 L17-L24]

Three accepted forms for ts (events and clicks), all converted to integer milliseconds since Unix epoch UTC:

| Form | Example | Rule |
| --- | --- | --- |
| F1 | 2026-10-03T23:58:10Z | UTC, whole seconds |
| F2 | 2026-10-03T19:58:10-04:00 | Offset +HH:MM/-HH:MM (hours 00-23, minutes 00-59); subtract to get UTC; -00:00 is UTC |
| F3 | 1791071890000 | Digits only = epoch milliseconds; leading zeros allowed |

Bad timestamps (dropped): empty; fractional seconds; lowercase z or t; space instead of T; no zone; any non-digit in F3 (e.g. "1791071890000.0", "1.79e12", "-5"); impossible calendar values (month 13, Feb 30, Feb 29 outside leap years, hour 24, second 60); offset out of range (+24:00, +05:60) or missing colon (+0200).
Special: an F3 value that is very short (86400000 = 1970-01-02) or exceeds 64-bit is NOT malformed — it is merely outside the window. ingest_ts is always valid F1.

Windows: event ts must satisfy window_start <= ts < window_end. Click ts must satisfy window_start - 7 days <= ts < window_end (a click up to 7 days before the window can credit a session inside it). A click at exactly window_start - 7 days IS in window; one at window_end is NOT.

## D. Identity resolution (connected components, not pair matching) [S006 L26-L30]

1. Parse: drop malformed lines and lines where either field is empty.
2. Join: every remaining line joins its two IDs into one person; joining is TRANSITIVE (a,b and b,c -> a,b,c one person, however many links apart, across files, any order). Repeat lines (either direction) and self-links change nothing.
3. Name each person by the BYTE-WISE SMALLEST of their IDs. An ID appearing in no remaining link line is its own person named by itself. An ID can be linked without appearing in any event/click and can still be the name.
- IDs compare exactly (case-sensitive, untrimmed) everywhere: "u1" and "U1" are different IDs and two different people unless linked.
- Links come BEFORE everything else: an event/click belongs to the person as soon as parsed, whatever its own ID. Links have no time; they hold for the whole window and the 7 days before it.
INFERENCE (implementation note): union-find / connected-component labelling over all link edges; canonical name = byte-wise min of component. Generator link structure is a tree (see I), plus device-sharing merges.

## E. Event processing — exact order [S006 L32-L38]

1. Parse: drop malformed lines and lines with empty event_id.
2. Dedup on event_id: keep ONLY the copy with the smallest ingest_ts; copies with equal ingest_ts are identical. Dedup runs BEFORE validation: if the kept copy is invalid the event is dropped — a later valid copy does NOT rescue it. (Malformed copies were already dropped in step 1, so never kept.)
3. Validate the kept copy — drop unless ALL of: user_id non-empty; ts valid and inside event window; event_type EXACTLY "view"|"cart"|"purchase" (case-sensitive); product_id non-empty. A purchase additionally needs price_cents to be digits-only with value 1..10,000,000 ("0250" = 250). For view/cart, price_cents is ignored whatever it holds.
4. Drop late events: drop if ingest_ts - ts > 24 hours. Exactly 24 hours is KEPT; ingest_ts before ts is kept.
5. Sessionize per person (ALL their IDs together), sorted by ts: a new session starts when the gap from the previous event is OVER 30 minutes (1,800,000 ms). Equal timestamps share a session: the gap is measured between DISTINCT timestamps, so events sharing a ts all join the session the first of them joins, in whatever order they were read. A session starts at its first event's ts.
6. One day per session: the UTC date of the session START. All its events and purchases count on that day, even those after midnight.
7. Categories from products.csv; a product not in the file gets category "unknown" (a name no real category uses).

## F. Session semantics summary

- Inactivity threshold: gap > 1,800,000 ms opens a new session (exactly 30:00.000 does NOT — generator emits gaps of exactly 30:00.000 and 30:00.001 as boundary traps).
- Person-level grouping: all IDs of one person merged before sessionizing.
- Events crossing midnight: belong to the session's start-date day.
- Session start timestamp: first event's ts (defines both the date and the attribution anchor).
- Purchase aggregation: purchases live in their session; revenue counted on the session's day.

## G. Click attribution [S006 L40-L47]

1. Parse: drop malformed lines and empty click_id.
2. Dedup on click_id: copies are identical, keep any one.
3. Validate: drop unless user_id non-empty; ts valid and inside CLICK window (start-7d <= ts < window_end); campaign_id present in campaigns.csv.
4. Credit each session to ONE click: among the person's valid clicks (from ANY of their IDs) with click.ts <= session_start AND session_start - click.ts <= 7 days (604,800,000 ms), take the LATEST ts; tie on ts -> SMALLEST click_id byte-wise. A click at exactly session_start counts; even 1 ms after does not.
5. No qualifying click -> session credited to campaign "organic", channel "organic" (never present in campaigns.csv).
6. One click can credit MANY sessions. Clicks never create, split, or merge sessions.
7. Assists: a session is assisted by EVERY campaign having at least one of the person's valid clicks with session_start - 7 days <= click.ts <= session_start (the same set step 4 chooses from, INCLUDING the chosen click). Each such campaign assists that session ONCE regardless of click count. "organic" never assists.
Strings are never normalized anywhere: case-sensitive, untrimmed, byte-wise ordering for all tie-breaks.

## H. Output tables (exact schemas) [S006 L49-L69]

General: one or more *.parquet files DIRECTLY in each folder; other files, symlinks, and names starting with "." or "_" (e.g. _SUCCESS, .crc) are ignored; row order and file count irrelevant; exactly these columns in any order, no extras; any integer width and any Parquet string encoding accepted; "day" must be a Parquet DATE.

### /output/user_daily/ — one row per (person, day) with at least one session

| Column | Type | Definition |
| --- | --- | --- |
| user_id | string | Person's name = byte-wise smallest of their IDs |
| day | DATE | UTC date of the sessions' start |
| sessions | integer | Sessions starting that day |
| events | integer | Surviving events in those sessions, all types |
| revenue_cents | integer | Sum of price_cents over purchases in those sessions; 0 if none |
| top_category | string, nullable | Category with highest summed purchase price in those sessions; tie -> byte-wise smallest; null with no purchases; "unknown" competes normally |

### /output/campaign_daily/ — one row per (campaign_id, day) with at least one session credited OR assisted (assist-only rows carry 0 in the three credited columns)

| Column | Type | Definition |
| --- | --- | --- |
| campaign_id | string | The campaign, or "organic" |
| channel | string | From campaigns.csv; "organic" for organic |
| day | DATE | UTC date of the sessions' start |
| sessions | integer | Sessions credited to this campaign starting that day |
| purchasing_sessions | integer | Of those, sessions with at least one purchase |
| revenue_cents | integer | Sum of purchase price in those sessions |
| assisted_sessions | integer | Sessions starting that day that this campaign assisted; 0 for "organic" |

Consistency invariants (official self-check): summed over all rows, "sessions" and "revenue_cents" are EQUAL across the two tables; every session counted in assisted_sessions was credited to some NON-organic campaign, so summed assisted_sessions >= credited non-organic sessions.

## I. Data generator and edge cases [S006 L70-L100]

CLI: generate --seed N --events E --clicks C --output DIR. Whale users, whale campaigns, window, and dirt rates change with the seed — NOTHING about a dataset can be hard-coded.

Clean structure: ~E/30 people with Zipf-like activity; 5 whale people with 1-2% of all events each and many clicks; each person has 1-8 IDs (45%/30%/13% for 1/2/3), whales 3-6; half of a person's rows use their first ID; each ID links to an earlier one (links form a TREE); 3 people plus 1-in-20,000 of the rest have 50-400 IDs chained sequentially (hundreds of links); 0.4% of people share one of 3-6 shared devices linking thousands of people into one person with interleaved sessions at full size; 5% of people have an extra ID linked but never used; 50,000 products in 20 categories (Zipf), prices 100-50,000 cents; ~3% of events are purchases; 2,000 campaigns in 5 channels; 3-5 whale campaigns take 30% of all clicks; sessions seconds-to-minutes between events, hours apart; ~2% cross midnight; ~0.1% of gaps exactly 30:00.000 or 30:00.001; ~60% of sessions have a qualifying click (often several in the prior 7 days); boundary clicks at exactly 7 days, 7 days + 1 ms before session start, exactly at it, 1 ms after it, and pairs at the same millisecond; 14-day window starting on a random midnight 2025-2028 (some windows include Feb 29, 2028); rows shuffled across 24-160 event files, 8-48 click files, 4-24 link files (per-seed draws, Zipf sizes in shuffled order, largest holds ~1/5 of rows, 1-3 header-only files).

Dirt table (rates drawn per seed when given as a range):

| Dirt | Rate | Details |
| --- | --- | --- |
| Event duplicates | 2-4% | 1-3 extra copies, ingested 1 s - 10 min later; in 2% of duplicated events only the EARLIEST copy has a bad ts; ~1 in 64 duplicated events: later copies name a DIFFERENT user |
| Click duplicates | 1-3% | Identical values, quoted differently |
| Timestamp forms | F1 ~58%, F2 10%, F3 ~32% | Offsets -10:00..+12:00, some change the date; ts with milliseconds can only be F3 |
| Bad timestamps | 0.3-0.7% | Every bad form above, including just outside the window |
| Late events | 0.5-1.5% | Ingested 24 h - 5 days after ts; some at exactly 24 h and 24 h + 1 s |
| Bad user | 0.2% of events and clicks | Empty user_id; ~1 in 200,000 rows with an upper-cased ID |
| Link dirt | per link | 8% repeated either way; 1% self-links; a side empty at the bad-user rate (drops the line); 1 in 2,000 sides upper-cased -> a DIFFERENT ID that sorts BEFORE every lower-case one; either can split a person in two |
| Bad type | 0.1% | Unknown values and case variants ("Purchase", "cart ") |
| Bad price | 5% of purchases | Decimal, signed, zero, empty, over 10,000,000 |
| Unknown product | 0.5% | Not in products.csv, including case variants; a tenth of these empty |
| Unknown campaign | 0.5% of clicks | Not in campaigns.csv, including case variants |
| Quoted fields | 20% | Random fields wrapped in quotes |
| Malformed lines | 0.05% | Wrong field count, unbalanced quotes, an empty ID, empty lines (links too) |

## J. Scoring, runtime, and submission

- Metric: run time (start to exit), lower better. Baseline 172.00 s (PySpark local starter). Scorer version shopping-sessions-4. [S003; S012b]
- Practice procedure: "We build your Dockerfile, check it on the dev set, and time it once in a fresh container on hidden practice data (about 20 million events). Runs under 20 seconds are timed 3 times and scored on the median." [S012b, verbatim]
- Final procedure: "At the cutoff, we rebuild your chosen commit (your best, unless you pick another) and time it 3 times on about 60 million new events made after submissions close, each run capped at 3 minutes. If any run goes over 3 minutes, you get no final score; otherwise your score is the median." [S012b, verbatim]
- Correctness gate: checked on the 1M-event dev set (seed 1, expected answers in dev-answer.zip) and 36 edge-case fixtures ("starter implementations need to pass"); final runs on hidden data are also correctness-gated ("fastest correct pipeline wins" [S003]).
- Practice cap: practice runs may take at most 2x baseline time and never more than 5 minutes. Final cap: 3 minutes per run, no score if exceeded (a CLIFF — homepage: "Aim for under about 60 seconds in practice" as safety margin [S001 L40]).
- Envelope: image linux/amd64 max 8 GB; runs 8 pinned vCPUs (hyperthreads), 24 GB, no swap, no network; /data read-only; /scratch + /output max 50 GB; /tmp 64 MB; uid 1000; max 4,096 processes+threads; stdout max 50 MB (log to stderr). [S003]
- Submission: 2 per hour. Ties: earlier submission first.
- Live frontier (2026-11-21 snapshot): 163 teams; best visible 0.89 s (20 submissions); next 1.01, 1.29, 1.37, 1.48 s; most active @GMUNVIS 2.63 s at 120 submissions. [S012b; volatile]

## K. Engine compatibility

Official starters supplied: starter-pyspark.zip, starter-duckdb.zip, starter-polars.zip. "Any engine, any language, any amount of AI: Spark, DuckDB, Polars, Rust, C++, plain Python." "Where a starter and rules.md disagree, rules.md wins." [S003]
No engine is declared faster; no reproducible comparison exists in official material (UNRESOLVED until measured — belongs to P09, not asserted here).

# Track B — Databricks: Shopping Sessions (`SRC-03`)

*Note: Official track page (`SRC-03`) is fully retrieved (`VERIFIED FACT`). However, `rules.md?inline=1` (`SRC-08`) and starter/generator archives (`SRC-09`, `SRC-10`) are inaccessible in this sandbox; granular schemas, CSV corner cases, timestamp formats F1/F2/F3, and window thresholds are strictly marked `UNRESOLVED`.*

## A–I. Pipeline & Specification Status
- **High-Level Problem (`VERIFIED FACT`, `SRC-03`):** Transform dirty clickstream CSV logs in `/data` (page views, add-to-carts, purchases, ad clicks, plus a 3rd user-ID link file across long chains & shared devices) into two exact daily Parquet tables: `/output/user_daily/` and `/output/campaign_daily/`.
- **Exact Inputs (`events/`, `clicks/`, `links/`, `products.csv`, `campaigns.csv`, `manifest.json`):** `UNRESOLVED` (`SRC-08` inaccessible).
- **CSV Dialect, Malformed Lines, Whitespace & ASCII Digit Rules:** `UNRESOLVED` (`SRC-08` inaccessible).
- **Timestamp Formats (F1/F2/F3), UTC Conversion, Lookback & Late-Event Rules:** `UNRESOLVED` (`SRC-08` inaccessible).
- **Identity Resolution & Session/Attribution Rules:** Transitive connected components across long chains and shared devices, sessionization, latest-click attribution, and 7-day assisting campaigns (`VERIFIED FACT` high-level per `SRC-03`); exact byte-wise canonical naming, tie-breakers, and column schemas are `UNRESOLVED` (`SRC-08`).
- **Generator & Fixtures:** 36 edge-case fixtures + 1M-event dev set (`seed 1`, checked via `make check-dev` against `dev-answer.zip`).

## J. Scoring, Runtime & Submission (`VERIFIED FACT`, `SRC-03`)
- **Metric:** Container runtime in seconds (start to exit, including engine startup & CSV reads); lower is better. Exact row-for-row correctness required.
- **Baseline:** `172.00 s` (Starter PySpark local mode). **Scorer:** `shopping-sessions-4`.
- **Practice:** ~20M hidden events; max `2x baseline` and never `> 5 min`; runs <20 s timed 3 times (median). Up to ~20% machine variance.
- **Final:** ~60M new events (3x practice), 3 runs capped at **3 min** each (any run >3 min = no score); top 10+ retimed 7 times alone on an idle machine.
- **Container Limits:** `linux/amd64`, image `<= 8 GB`, repo `<= 50 MB`, 8 pinned vCPUs, 24 GB RAM, no swap, offline runtime, `/data` read-only, `/scratch`+`/output` `<= 50 GB`, root read-only except 64 MB `/tmp`, `uid 1000`, max `4,096` procs/threads, `<= 50 MB` stdout, env vars `DATA_DIR=/data`, `OUTPUT_DIR=/output`, `SCRATCH_DIR=/scratch`, `HOME=/scratch`, `NCPU=8`, `MEM_GB=24`. 2 subs/hr.

## K. Official Starter Engines (`VERIFIED FACT`, `SRC-03`)
- Supplied skeletons: `starter-pyspark.zip`, `starter-duckdb.zip`, `starter-polars.zip` (all write empty tables). Any language/engine allowed.

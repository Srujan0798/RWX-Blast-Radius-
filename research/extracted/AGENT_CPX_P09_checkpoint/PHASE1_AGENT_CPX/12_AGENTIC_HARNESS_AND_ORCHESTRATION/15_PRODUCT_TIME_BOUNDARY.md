# 15 — Product-time boundary
Agent CPX · P06 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

This diagram shows the **product**: how the submitted RWX selector runs inside the scorer's constrained container. It shares no components with diagram A (14) except data files produced at development time. Development productivity says nothing about product performance; the product is judged only by the scorer (08/02).

## Diagram B — product time
```mermaid
flowchart LR
  subgraph SCORER["Official scorer · linux/amd64 · 2 cores · 4 GB · no network · read-only"]
    IN["/data/tests.json + /data/commits/ID.patch, per contract 08/03"]
    subgraph IMG["Our image: python:3.13-slim + stdlib only"]
      P[parse + validate input]
      D["decide: diff → changed entities → tests via maps; conservative fallback, never empty on unknown"]
      K["pack: LPT + fill, worker count k chosen per commit"]
      O["emit: contract-exact stdout"]
      M[("precomputed maps: import, symbol, fixture, coverage, keyed to eb11aec code locations")]
    end
    OUT["scorer runs the selected tests on k workers and measures cost and misses"]
  end
  IN --> P --> D --> K --> O --> OUT
  M --> D
```

## What crosses the boundary (ships in the image)
| Component | Form | Built where |
| --- | --- | --- |
| selector code (`selector/io.py`, `decide.py`, `pack.py`) | stdlib Python 3.13 | dev, by A4/A7 |
| precomputed maps | data files keyed to **code locations** at eb11aec (never to patch content; 08/06) | dev, by A3 code (N3/N4), rebuilt byte-identically |
| Dockerfile | pinned `python:3.13-slim` base, no `pip install` | dev |
| README, COMPLIANCE.md, LICENSE | docs | dev |

## What stays outside (never in the image or the build context)
`.claude/`, `.agents/`, `CLAUDE.md`, `AGENTS.md`, `ops/` (task graph, events, costs, reliability), `tools/` (map builders run at dev time; only their **output** ships), `corpus/`, `eval/`, `bench/`, `reviews/`, `research/`, Graphify output, all skills, hooks, harness configs, model outputs and transcripts, `requirements-dev.txt`, the dossier, and the competition kit.

## Precomputed vs runtime
| Precomputed at dev time | Computed at runtime |
| --- | --- |
| import graph, symbol index, fixture-consumer map, coverage map (line/file → tests) | diff parsing, entity mapping, map lookups, fallback decision, packing |
| — | test durations: read from `/data/tests.json` at runtime (08/03), not precomputed |
| — | worker-count choice per commit |

## External services never required at product time
No model API, no network (the scorer runs with no network), no package index, no GitHub, no telemetry, no harness, no database server.

## Restrictions to enforce (from P02 08/07 and 08/06)
| Restriction | Enforcement |
| --- | --- |
| no network | `docker run --network none` in local and CI tests |
| 2 cores, 4 GB, read-only, non-root | tests run with `--cpus 2 --memory 4g --read-only --user nobody` |
| build ≤ 4 cores / 8 GB / 10 min | CI build job timed |
| linux/amd64, python:3.13-slim | pinned base image; `--platform linux/amd64` |
| no patch-to-failure lookup | `rwx-compliance-check` + G1/G3 review + boundary test below |
| stdlib only (D-26) | boundary test: no `site-packages` additions in the image |

## Boundary test (CI job `boundary`, D-34; specified here, built in N1)
1. `.dockerignore` excludes every "stays outside" path.
2. Build the image, then list its filesystem. **Fail** if any path matches `.claude|.agents|ops/|tools/|corpus/|eval/|bench/|reviews/|research/|CLAUDE.md|AGENTS.md`.
3. **Fail** if `pip list` inside the image differs from the base image.
4. **Fail** if any map file contains strings recognisable as diff hunks (`^@@ `, `^+++ `, `^--- `). This is a cheap tripwire against patch-keyed data, not a proof of compliance.
5. Run the selector on one sample input under the scorer flags and compare its stdout with a golden file.

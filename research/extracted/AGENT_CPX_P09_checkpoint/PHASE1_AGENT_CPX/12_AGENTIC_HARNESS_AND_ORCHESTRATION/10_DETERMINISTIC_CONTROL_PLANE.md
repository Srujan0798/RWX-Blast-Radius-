# 10 — Deterministic control plane
Agent CPX · P06 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

The control plane answers five questions **with code and files, not model judgement**:

| Question | Answer mechanism |
| --- | --- |
| WHAT work is required | `ops/taskgraph.json` nodes (A1-authored, validated) |
| WHEN can it execute | all `deps` are `done` (= merged) **and** the owner is free **and** running < cap (3) |
| WHO owns it | `owner` + `outputs` paths; F6 forbids overlapping paths across owners; the guard hook enforces it at write time |
| WHAT it depends on | `deps`; cycles rejected (F3) |
| WHETHER output is accepted | the `acceptance` command exits 0 **and** `review` ≠ `owner` (F7) passes |

## Components (≈ 170 lines of Python + 2 hooks; dev-time only)
| Component | File | Status |
| --- | --- | --- |
| Validator + CPM + scheduler simulation + event replay | `tools/taskgraph.py` (168 lines, stdlib) | **built and tested in this sandbox (E-P6-3)** |
| Phase 2 graph | `evidence/phase2_taskgraph.json` (20 nodes, from P04/P05 + 4 P06 nodes) | built |
| Event log | `ops/events.jsonl`, append-only | format defined, sample tested |
| Guard hook (PreToolUse) | `guard.py` | **specified, not built** (Phase 2 node N0) |
| Event hook (PostToolUse etc.) | `log_event.py` | specified, not built (N0) |

## State machine
```
todo ──► ready ──► running ──► review ──► done
  │        ▲          │           │
  ▼        │          ▼           ▼
blocked ───┘        failed ◄──────┘
                      │  ▲
          retry ≤ n ──┘  │
                      ▼  │
                   escalated (only A1 → ready)
```
Legal transitions are encoded in `TRANSITIONS` in `taskgraph.py`. Replaying a log containing `N1 todo→done` is rejected: E-P6-3 detected 1 of 1 seeded violations.

## E-P6-3 results (sandbox, final run 2026-11-21T12:48:14Z, `tools/e_p6_3_run.py`)
| Check | Result |
| --- | --- |
| Phase 2 graph valid | exit 0; 20 nodes; 0 errors |
| Deterministic output | 2 runs byte-identical (sha256 prefix c70f0312d4c25d79) |
| Wall time per run (incl. interpreter start) | 36.0 ms (39.3 ms in the first run at 12:38Z) |
| Seeded faults (cycle, cross-owner path overlap, self-review, inactive skill, retry > 3, missing field) | **6 / 6 detected**, exit 1 each |
| Critical path (mandatory nodes, P04/P05 estimates) | T0→N0→N1→N2→N3→N6→N8→G1→N9→G2→N12→G3 = **14.75 h**; total work 23.75 h |
| Makespan vs concurrency cap (1 task per owner) | cap 1: 23.75 h · cap 2: 17.0 h · **cap 3–7: 16.0 h** (peak useful parallelism 3–5, no gain beyond 3) |
| What-if: N4 (coverage-map run) reassigned A3 → A5, A3 reviews | validator 0 errors; makespan cap 2: 15.75 h · **cap 3–7: 14.75 h = critical path**. The owner bottleneck disappears (D-40) |
| Latest Phase 2 start (CPM, ignores owner limits) | Sat 19:15 UTC; with owner limits (16.0 h) **Sat 18:00 UTC** for a Sun 10:00 UTC freeze; with D-40 the CPM time applies |

**Limitations:**
- The estimates are P04/P05 planning numbers, not measurements, so the makespans are only as good as those inputs.
- The cycle error lists every node downstream of the cycle, not just the cycle itself.
- The simulation assumes one task per owner and no failures.

## Event-driven operation
| Event | Producer | Consumer reaction |
| --- | --- | --- |
| `task.ready` (deps merged) | A1 after merge | dispatch if owner free and cap allows |
| `tool.post` / `tool.failure` | log hook | append only; no automatic reaction |
| `acceptance.pass/fail` | acceptance command | → `review` / `failed` |
| `review.pass/fail` | A2 / script | → `done` (after merge) / `failed` |
| `provider.ratelimit` | harness error (exit-75 semantics) | requeue, no failure counted |
| `provider.terminal` | auth/quota error (exit-78 semantics) | circuit breaker for that model; A1 alerted |
| `budget.exceeded` | turns/retries/time | `escalated` |

## Resource allocator (D-32)
Resources are allocated in **tokens** per class. A task acquires a token before it starts and releases it when it finishes. A1 does this by hand in Phase 2; the counts are in taskgraph.json.

| Resource | Tokens | Basis |
| --- | --- | --- |
| worker agent slot | 3 | E-P6-3 plateau |
| full sqlglot test run (Mac) | 2 (1 if Docker VM up and memory pressure is yellow) | E-P6-4: 2.07 GB peak RSS each, 1 core each; 24 GB Mac − 10 GB Docker VM (P04) |
| Docker amd64 build | 1 | emulation is CPU-heavy (P04 file 09) |
| GH Actions x64 run | 2 | timing jobs; free-tier concurrency UNTESTED |
| top-tier model session (A1, A2) | 2 | quota protection: multi-agent ≈ 15× chat tokens (S-156) |
| practice submissions | ≤ 29 left (P04) | 1 per candidate change (G2) |

## Retry policy
- `retry` 0–3 per card (F8).
- Gates have retry 0: a failed gate means re-planning, not repetition.
- Retries use a fresh context. A third failure triggers decomposition, not a fourth attempt.

## Recovery
- Rebuild state: the event replay plus `git log` give the last consistent state.
- Abandoned worktree: `git worktree remove --force`, then the task goes back to `ready`. Removal was measured working in E-P6-4.
- Corrupted `main`: revert to the last tag that passed G-gates. Tags are made at each gate.

## Isolation and permissions
See 12. In summary:
- worktree per task, path ownership, bash sandbox, no bypass mode;
- reviewers run read-only;
- the kit is never written to or executed.

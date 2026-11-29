# Test Worker Scheduling Research

## 1. Separate selection from scheduling

1. **Selection:** choose which test IDs to run.
2. **Assignment:** partition selected tests among nonempty workers.
3. **Ordering:** choose the sequence inside each worker.

RWX's score emphasizes the set's total cost through the busiest worker plus a 2-second charge per nonempty worker, and adds total CPU seconds. It does not state a time-to-first-failure reward. Therefore, test prioritization order is not automatically a scoring lever.

## 2. Mathematical objective for a fixed selected set

For test t, let `d_t` be recorded duration in integer milliseconds. For worker j, load `L_j = Σ d_t` for its assigned tests. Let k be number of nonempty workers.

The per-commit time component is:

`C = max_j(L_j) / 1000 + 2k`

plus measured CPU seconds contributed by all processes in the container.

Empty workers are dropped. If no tests are selected, worker cost is zero. Selecting more workers can decrease maximum load but increases the fixed worker cost and may increase process CPU overhead.

## 3. LPT as a baseline heuristic

Longest Processing Time first sorts selected tests in descending duration, then assigns each to the currently least-loaded worker. Classical LPT approximation bounds apply to identical-machine makespan minimization, not the full RWX objective with worker startup and CPU terms.

## 4. Recommended search

For each selected set:
1. Evaluate `k = 1..min(8, number_of_selected_tests)`.
2. Build LPT assignment for each k.
3. Optionally compare a greedy/alternative assignment for close cases.
4. Measure actual CPU usage and runtime on the scorer environment.
5. Choose the k with lowest observed `max_load_seconds + 2k + CPU_seconds`.

For very small sets, k=1 may win due the fixed charge. For large and skewed sets, more workers may lower makespan. There is no universal optimal worker count.

## 5. Caveats

- Test duration is not necessarily wall time under a worker due to process startup, fixture setup, import overhead or variance.
- The recorded duration is useful scheduling metadata, but actual CPU cost is separately counted.
- Multiprocessing and interpreter startup can erase makespan gains.
- Two physical CPUs and runtime process limits constrain feasible parallelism.
- Worker scheduling must be deterministic and fit the output schema.

## 6. Phase 2 benchmark

Compare fixed k values and LPT/greedy alternatives on the same selected test sets. Capture wall duration, aggregate CPU user+system time, peak memory, worker loads and official score. Do not conclude that eight workers are best from intuition alone.

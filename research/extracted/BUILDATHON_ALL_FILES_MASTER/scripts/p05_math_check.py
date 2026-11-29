"""P05 math verification: scheduling economics + risk break-evens.
All inputs from verified kit facts: T=103.047 s total suite (1620 tests),
Lmax=28.817 s largest test, worker fee c=2 s, miss penalty 300 s.
"""
import math

T = 103.047          # total suite seconds (kit tests.json)
N = 1620             # numbered tests
LMAX = 28.817        # largest test seconds
C = 2.0              # worker fee seconds
PEN = 300.0          # miss penalty seconds

mean_ms = T * 1000 / N
print(f"mean test duration = {mean_ms:.2f} ms (median 3 ms -> skew {mean_ms/3:.1f}x)")
print(f"Lmax share of suite = {LMAX/T*100:.1f}%")
print(f"T/Lmax = {T/LMAX:.3f} -> floor regime from k = ceil(T/Lmax) = {math.ceil(T/LMAX)}")

print("\ncost(k) = ideal-LPT makespan (divisible ideal) + 2k:")
best_k, best_cost = None, float("inf")
for k in range(1, 9):
    makespan = max(T / k, LMAX)
    cost = makespan + C * k
    flag = ""
    if cost < best_cost:
        best_cost, best_k = cost, k
        flag = "  <- optimum"
    print(f"  k={k}: makespan~{makespan:6.2f}s  fee={C*k:4.1f}s  cost={cost:6.2f}s{flag}")
print(f"optimal k* = {best_k} (cost {best_cost:.2f}s)")

# marginal gain in divisible regime
print("\nmarginal makespan gain T/(k(k+1)) vs fee 2s:")
for k in range(1, 9):
    print(f"  k={k}: gain={T/(k*(k+1)):.2f}s -> add worker {'+yes' if T/(k*(k+1))>C else 'no'}")

# balanced counterfactual (no giant test)
Tc = T - LMAX  # divisible remainder
print(f"\nbalanced counterfactual remainder T'={Tc:.3f}s:")
Tc = T  # pure balanced assumption
k = 1
while k < 8 and T / (k * (k + 1)) > C:
    k += 1
print(f"  balanced k* (keep adding while T/(k(k+1))>c): {k}")
print(f"  sqrt(T/c)={math.sqrt(T/C):.2f}")

# corrected protocol illustration: k=8 cannot beat giant-test floor
print(f"\nfloor check: cost(8) >= Lmax + 16 = {LMAX+16:.2f}s (NOT 12.9+16)")
print(f"ideal-8 claim in P05 prompt (12.9s) is impossible: makespan >= Lmax")

# over-selection economics
print("\nover-selection economics:")
print(f"  full-suite optimal plan cost = {best_cost:.2f}s; miss penalty = {PEN:.0f}s "
      f"= {PEN/best_cost:.1f}x one optimal commit cost")
print(f"  adding a d-second test at k workers costs ~d/k on the critical path:")
for d in (28.817, 1.0):
    print(f"    d={d}s at k=4 -> ~{d/4:.2f}s critical-path cost; "
          f"break-even P(fail) = {d/4/PEN*100:.1f}%")

# empty-selection lever on zero-break commits
zb = 12 / 30
print(f"\nzero-break sample rate = {zb:.0%}: empty selection saves the full commit cost "
      f"({best_cost:.2f}s)")
print(f"  break-even: P(miss | model says no-impact) < {best_cost/PEN*100:.1f}%")

# savings per small patch
for Tp in (5, 10, 20):
    kstar = min(math.ceil(Tp / LMAX) if Tp > LMAX else 1,
                math.ceil(math.sqrt(Tp / C)))
    if Tp <= LMAX:
        kstar = 1
    makespan = max(Tp / kstar, LMAX if Tp > LMAX else Tp / kstar)
    # with Tp < Lmax the largest selected test bounds makespan only if selected
    makespan = Tp / kstar if Tp / kstar > 1 else Tp
    cost = makespan + C * kstar
    print(f"  patch touching T'={Tp}s -> k*={kstar}, cost~{cost:.1f}s "
          f"(vs {best_cost:.2f}s full) save {best_cost-cost:.1f}s")

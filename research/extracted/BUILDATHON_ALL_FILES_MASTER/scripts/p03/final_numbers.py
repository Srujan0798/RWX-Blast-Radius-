#!/usr/bin/env python3
"""P03 final verified-number computation. Prints every figure used in dossier files."""
import json
import statistics as st
from collections import Counter
from datetime import datetime

s = json.load(open('/home/z/my-project/scripts/p03/standings_rwx_t3.json'))
rows = s['standings']
scores = sorted(r['score'] for r in rows)
n = len(scores)
best = scores[0]
base = 1614.1

print('=== POPULATION (poll t3, ~09:52Z) ===')
print('n =', n, '| team_count field =', None)
print('best =', best, '| 2nd =', scores[1], '| 3rd =', scores[2], '| 4th =', scores[3], '| 5th =', scores[4])
print('top10 =', scores[9], '| top20 =', scores[19], '| top50 =', scores[49])
q = st.quantiles(scores, n=4, method='inclusive')
print(f'mean = {st.mean(scores):.2f} | median = {st.median(scores):.1f} | stdev = {st.stdev(scores):.2f}')
print(f'Q1 = {q[0]:.1f} | Q3 = {q[2]:.1f} | IQR = {q[2]-q[0]:.1f} | max = {max(scores)}')
print(f'best improvement vs baseline = {(1-best/base)*100:.2f}%')
print(f'best is {base/best:.1f}x faster than baseline')
print(f'2nd vs best gap = {scores[1]-best:.1f} s ({(scores[1]-best)/best*100:.1f}%)')
print(f'3rd vs best gap = {scores[2]-best:.1f} s')
print(f'top10 vs best gap = {scores[9]-best:.1f} s')
print(f'top20 vs best gap = {scores[19]-best:.1f} s')
for pct in (5, 10, 20):
    thr = best * (1 + pct / 100)
    print(f'within {pct}% of best (<= {thr:.1f}): {sum(1 for x in scores if x <= thr)} teams')
print(f'below baseline: {sum(1 for x in scores if x < base)} | equal: {sum(1 for x in scores if x == base)} | above: {sum(1 for x in scores if x > base)}')

c = Counter(scores)
print(f'unique scores: {len(c)} | tied values: {sum(1 for v in c.values() if v > 1)} | teams in ties: {sum(v for v in c.values() if v > 1)}')

# median of top half vs bottom
print('median of top-50:', st.median(scores[:50]))

# speed-of-frontier: P01 snapshot vs now
print()
print('=== MOBILITY (P01 snapshot 07:29Z vs poll t3 ~09:52Z) ===')
p01 = {'fortnite pirate token': 149.7, 'SophiaOmri': 153.7, '1212': 160.2, 'VibDiv': 165.3,
       'Flare': 166.9, 'Slightly Desaturated Orange': 166.9, 'Undertaker': 168.2,
       'Unlimited PTO': 169.2, 'JstD': 172.5, 'Anthony Teti': 175.5, '@GMUNVIS': 185.6,
       '5-hour limit reached': 210.5}
t3 = {r['team']: r for r in rows}
for k, v in p01.items():
    now = t3.get(k)
    print(f'  {k:<30} {v:>7} -> {now["score"] if now else "n/a":>7}  (rank now {now["rank"] if now else "-"})')

# targets
print()
print('=== TARGET SCENARIOS (evidence-anchored) ===')
for name, t in [('baseline-beat', 1614.1), ('top-quartile', q[0]), ('top-10', scores[9]),
                ('top-5', scores[4]), ('podium', scores[2]), ('lead-match', best),
                ('shrapnel-pub', 113.9), ('sub-100', 100.0)]:
    print(f'  {name:<15} {t:>8.1f}  = {(1-t/base)*100:>6.2f}% under baseline  = {(t/best-1)*100:+.1f}% vs best')

# economics quick facts
print()
print('=== ECONOMICS (from kit ground truth, S009) ===')
tests = json.load(open('/home/z/my-project/download/PHASE1_AGENT_A1/01_OFFICIAL_SOURCES/starter_kits/blast_radius/kit_sample_tests.json'))
tl = tests if isinstance(tests, list) else tests.get('tests', tests)
durs = [t.get('duration') or t.get('seconds') or t.get('runtime') for t in tl]
durs = [d for d in durs if d is not None]
durs.sort()
print('n tests:', len(durs), '| total suite:', round(sum(durs), 3), 's | median:', durs[len(durs)//2], '| max:', durs[-1])
big = [d for d in durs if d >= 1.0]
print('tests >=1 s:', len(big), 'sum:', round(sum(big), 2), 's =', round(sum(big)/sum(durs)*100, 1), '% of suite seconds')
answers = json.load(open('/home/z/my-project/download/PHASE1_AGENT_A1/01_OFFICIAL_SOURCES/starter_kits/blast_radius/kit_sample_answers.json'))
al = answers.get('commits', answers)
zf = sum(1 for a in al.values() if not a.get('failing'))
kinds = {}
for a in al.values():
    kinds[a.get('kind')] = kinds.get(a.get('kind'), 0) + 1
print('sample commits:', len(al), '| zero-break:', zf, '| kinds:', kinds)

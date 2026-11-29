#!/usr/bin/env python3
"""Build 02_COMPLETE_SCORE_REGISTER.csv + tie/timing analysis from full standings snapshot."""
import csv
import json
from collections import Counter
from datetime import datetime, timezone

SNAP = '/home/z/my-project/download/PHASE1_AGENT_A1/01_OFFICIAL_SOURCES/snapshots/P03_standings_blast_radius_FULL_2026-11-21T0945Z.json'
OUT = '/home/z/my-project/download/PHASE1_AGENT_A1/09_RWX_COMPETITIVE_INTELLIGENCE/02_COMPLETE_SCORE_REGISTER.csv'

s = json.load(open(SNAP))
rows = s['standings']
fetched = datetime.fromisoformat('2026-11-21T09:45:42.665589+00:00')  # live.json 'now' of the poll round

BASE = 1614.1

with open(OUT, 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['rank_official', 'team', 'score_sim_seconds', 'improvement_vs_baseline_pct',
                'scored_at_utc', 'in_top1pct', 'in_top5', 'in_top10', 'in_top20',
                'baseline_1614_1', 'source', 'confidence'])
    n = len(rows)
    for r in rows:
        w.writerow([
            r['rank'], r['team'], r['score'],
            round((1 - r['score'] / BASE) * 100, 2),
            r['at'],
            'Y' if r['rank'] <= max(1, round(n / 100)) else 'N',
            'Y' if r['rank'] <= 5 else 'N',
            'Y' if r['rank'] <= 10 else 'N',
            'Y' if r['rank'] <= 20 else 'N',
            'BELOW' if r['score'] < BASE else ('EQUAL' if r['score'] == BASE else 'ABOVE'),
            'S018 /buildathon/standings/blast-radius @2026-11-21T09:45Z',
            'VERIFIED',
        ])

# ---- timing / tie analysis ----
ats = [datetime.fromisoformat(r['at']) for r in rows]
print('scored_at range:', min(ats).isoformat(), '->', max(ats).isoformat())
by_hour = Counter(a.strftime('%Y-%m-%dT%H') for a in ats)
print('scored-per-hour histogram (all 225 current board rows):')
for h in sorted(by_hour):
    print(f'  {h}Z: {by_hour[h]}')

# tie groups
cnt = Counter(r['score'] for r in rows)
ties = {v: [r for r in rows if r['score'] == v] for v, c in cnt.items() if c > 1}
print(f'\ntie score values: {len(ties)}; teams involved: {sum(len(v) for v in ties.values())}')
for v, group in sorted(ties.items()):
    team_times = sorted((r['at'], r['team']) for r in group)
    print(f'  score {v}: {len(group)} teams; earliest-submitted={team_times[0][1]} @ {team_times[0][0]}')

# hourly velocity of SUBMISSIONS (at = submission/score timestamp of current best row per team)
print('\nNOTE: at = timestamp of the scored submission currently ranked (not full submission history).')

# top-20 detail for the dossier
print('\nTOP 20 (rank, team, score, scored_at):')
for r in rows[:20]:
    print(f"  {r['rank']:>3} {r['team']:<28} {r['score']:>8} {r['at'][:19]}")

print('\nCSV written:', OUT)

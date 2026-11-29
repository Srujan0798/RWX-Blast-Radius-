#!/usr/bin/env python3
"""Extract per-track ops time series from status flight stream -> STATUS_tracks_series.json"""
import json
import re

stream = open('status_flight.txt', encoding='utf-8').read()

# Per-track series entries look like: {"m":{...ops...},"at":"..."}
pat = re.compile(r'\{"m":\{([^{}]*"scored_total"[^{}]*)\},"at":"([^"]+)"\}')
series = {}
for m in pat.finditer(stream):
    try:
        ops = json.loads('{' + m.group(1) + '}')
    except json.JSONDecodeError:
        continue
    at = m.group(2)
    # Attribute to a track by looking backwards for the nearest "track-name":[ marker
    head = stream[max(0, m.start() - 4000):m.start()]
    names = re.findall(r'"(builders|shopping-sessions|blast-radius|machina-deid)":\[', head)
    track = names[-1] if names else '_fleet_'
    series.setdefault(track, []).append({'at': at, **ops})

for t in series:
    series[t].sort(key=lambda x: x['at'])

out = {}
for t, rows in series.items():
    out[t] = {
        'n_polls': len(rows),
        'first_at': rows[0]['at'],
        'last_at': rows[-1]['at'],
        'latest': rows[-1],
        'scored_total_first': rows[0].get('scored_total'),
        'scored_total_last': rows[-1].get('scored_total'),
    }

json.dump(out, open('STATUS_tracks_series.json', 'w'), indent=1)
for t, v in out.items():
    print(f"== {t}: polls={v['n_polls']} span {v['first_at'][11:19]}Z..{v['last_at'][11:19]}Z")
    print('   latest:', json.dumps(v['latest']))

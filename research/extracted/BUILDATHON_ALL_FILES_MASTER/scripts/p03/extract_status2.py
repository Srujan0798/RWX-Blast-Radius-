#!/usr/bin/env python3
"""Extract consolidated operational status from status page flight stream.
Outputs: latest fleet ops, per-track ops series, recent events. -> STATUS_consolidated.json
"""
import json
import re

stream = open('status_flight.txt', encoding='utf-8').read()

# All ops-summary dicts (fleet-wide polls, repeated over time)
ops_dicts = []
for m in re.finditer(r'\{[^{}]*"scored_total"[^{}]*\}', stream):
    try:
        d = json.loads(m.group(0))
        ops_dicts.append(d)
    except json.JSONDecodeError:
        pass

# Per-track ops: dicts with 'track' key
per_track = {}
for m in re.finditer(r'\{"track":"[a-z-]+","total_slots"[^{}]*\}', stream):
    try:
        d = json.loads(m.group(0))
        per_track.setdefault(d['track'], []).append(d)
    except json.JSONDecodeError:
        pass
for m in re.finditer(r'\{"track":"[a-z-]+",(?:"[^{}]*?)*"scored_total"[^{}]*\}', stream):
    try:
        d = json.loads(m.group(0))
        per_track.setdefault(d['track'], []).append(d)
    except json.JSONDecodeError:
        pass

# Scoring event stream
events = []
for m in re.finditer(r'\{"at":"[^"]+","stage":"[^"]*","track":"[a-z-]+","status":"[^"]*","receipt":"[^"]*","total_ms":(null|\d+),"queue_wait_ms":\d+\}', stream):
    events.append(json.loads(m.group(0)))
ev = {}
for e in events:
    ev[e['receipt']] = e
events = sorted(ev.values(), key=lambda x: x['at'])

out = {
    'n_ops_polls': len(ops_dicts),
    'latest_ops': ops_dicts[-1] if ops_dicts else None,
    'earliest_ops': ops_dicts[0] if ops_dicts else None,
    'ops_scored_total_series': [d['scored_total'] for d in ops_dicts],
    'per_track_latest': {k: v[-1] for k, v in per_track.items()},
    'per_track_counts': {k: len(v) for k, v in per_track.items()},
    'scoring_events': events,
    'n_events': len(events),
}
json.dump(out, open('STATUS_consolidated.json', 'w'), indent=1)
print(json.dumps(out['latest_ops'], indent=1))
print('per-track keys:', out['per_track_counts'])
for k, v in out['per_track_latest'].items():
    print(k, '->', json.dumps(v)[:500])
print('events:', len(events))

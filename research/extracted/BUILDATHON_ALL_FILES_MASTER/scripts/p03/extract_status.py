#!/usr/bin/env python3
"""Extract structured status data: scoring event stream, per-track ops, host telemetry.
Usage: extract_status.py <flight_file> <out_prefix>
"""
import json
import re
import sys


def parse_stream(stream: str):
    chunks = {}
    for line in stream.splitlines():
        m = re.match(r'^([0-9a-f]+):(.*)$', line, re.S)
        if not m:
            continue
        cid, payload = m.group(1), m.group(2)
        try:
            chunks[cid] = json.loads(payload)
        except json.JSONDecodeError:
            chunks[cid] = None
    return chunks


def walk(node, fn, path='$'):
    fn(node, path)
    if isinstance(node, dict):
        for k, v in node.items():
            walk(v, fn, f'{path}.{k}')
    elif isinstance(node, list):
        for i, v in enumerate(node):
            walk(v, fn, f'{path}[{i}]')


def main():
    src, prefix = sys.argv[1], sys.argv[2]
    stream = open(src, encoding='utf-8').read()
    chunks = parse_stream(stream)
    events = []          # scoring event stream rows
    track_ops = {}       # per-track operational dicts (with scored_total etc.)
    hosts = []           # host telemetry rows
    workers = []         # worker rows

    def collect(node, path):
        if isinstance(node, dict):
            if 'receipt' in node and 'track' in node:
                events.append(node)
            if 'scored_total' in node and 'track' in node and 'queued' in node:
                track_ops[path] = node
            if 'mem_used_mb' in node and 'disk_free_gb' in node:
                hosts.append(node)
            if 'busy_workers' in node and 'active_workers' in node:
                workers.append(node)
    for cid, val in chunks.items():
        if val is not None:
            walk(val, collect, cid)

    # dedupe events by receipt keeping latest
    ev = {}
    for e in events:
        ev[e['receipt']] = e
    events = sorted(ev.values(), key=lambda x: x['at'])
    out = {
        'scoring_events': events,
        'n_track_op_records': len(track_ops),
        'track_ops': track_ops,
        'n_host_records': len(hosts),
        'hosts_sample': hosts[:5],
        'n_worker_records': len(workers),
        'workers_sample': workers[:5],
    }
    with open(f'{prefix}_status.json', 'w') as f:
        json.dump(out, f, indent=1)
    print(f"events: {len(events)} | track-op records: {len(track_ops)} | host records: {len(hosts)} | worker records: {len(workers)}")
    for e in events:
        print(f"  {e['at'][:23]} {e['track']:<18} {e['stage']:<10} {e['status']:<8} {e['receipt']} total={e['total_ms']} wait={e['queue_wait_ms']}")


if __name__ == '__main__':
    main()

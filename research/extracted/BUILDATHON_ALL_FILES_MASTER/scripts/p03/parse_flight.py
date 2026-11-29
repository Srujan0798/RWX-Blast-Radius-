#!/usr/bin/env python3
"""Parse Next.js flight stream into per-chunk JSON objects; extract track standings.

Usage: parse_flight.py <flight_file> <out_prefix>
Writes <out_prefix>_tracks.json (parsed track objects) and prints a summary.
"""
import json
import re
import sys


def parse_stream(stream: str):
    """Flight stream lines: <chunkid>:<payload>. Payload is JSON or T<text> or escaped."""
    chunks = {}
    for line in stream.splitlines():
        m = re.match(r'^([0-9a-f]+):(.*)$', line, re.S)
        if not m:
            continue
        cid, payload = m.group(1), m.group(2)
        try:
            chunks[cid] = json.loads(payload)
        except json.JSONDecodeError:
            chunks[cid] = {'_raw': payload[:200], '_len': len(payload)}
    return chunks


def find_tracks(chunks):
    """Locate dicts/lists containing 'standings' or track keys like 'blast-radius'."""
    hits = []

    def walk(node, path):
        if isinstance(node, dict):
            if 'standings' in node and 'team_count' in node:
                hits.append((path, node))
            elif node.get('key') in ('blast-radius', 'machina-de-id') or 'blast-radius' in str(node.get('key', '')):
                hits.append((path, node))
            for k, v in node.items():
                walk(v, f'{path}.{k}')
        elif isinstance(node, list):
            for i, v in enumerate(node):
                walk(v, f'{path}[{i}]')

    for cid, val in chunks.items():
        walk(val, cid)
    return hits


def main():
    src, prefix = sys.argv[1], sys.argv[2]
    stream = open(src, encoding='utf-8').read()
    chunks = parse_stream(stream)
    hits = find_tracks(chunks)
    print(f'chunks parsed: {len(chunks)}; track-object hits: {len(hits)}')
    # Deduplicate: prefer deepest hits that have standings
    tracks = {}
    for path, node in hits:
        key = node.get('key') or node.get('scorer_version') or path
        if 'standings' in node:
            tracks[str(key)] = node
    # If we only found wrapper objects (key present but no standings), search siblings
    if not tracks:
        for path, node in hits:
            tracks[str(node.get('key'))] = node
    out = f'{prefix}_tracks.json'
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(tracks, f, indent=1)
    for k, v in tracks.items():
        st = v.get('standings') or []
        print(f"  track {k}: title={v.get('title')!r} metric={v.get('metric')!r} "
              f"rows={len(st)} team_count={v.get('team_count')} baseline={v.get('baseline_score')}")
    print(f'written {out}')


if __name__ == '__main__':
    main()

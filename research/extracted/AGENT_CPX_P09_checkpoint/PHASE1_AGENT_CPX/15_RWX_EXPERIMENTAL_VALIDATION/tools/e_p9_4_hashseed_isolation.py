"""E-P9-4: does `python -I` ignore PYTHONHASHSEED, and does set iteration order of
str vs int elements vary across interpreter runs? Own code; no kit execution."""
import json, os, subprocess, sys, hashlib, datetime
SNIP = ("import sys;s={'tests/test_%d.py'%i for i in range(50)};"
        "n={i*7919 for i in range(50)};"
        "print(hash('abc'), '|'.join(list(s)[:5]), list(n)[:5], sys.flags.isolated, sys.flags.hash_randomization)")
def run(args, env_seed):
    env = dict(os.environ); env.pop('PYTHONHASHSEED', None)
    if env_seed is not None: env['PYTHONHASHSEED'] = env_seed
    return subprocess.run([sys.executable, *args, '-c', SNIP], env=env, capture_output=True, text=True).stdout.strip()
res = {}
for label, args, seed in [('plain_seed0', [], '0'), ('isolated_seed0', ['-I'], '0'), ('isolated_noseed', ['-I'], None)]:
    outs = [run(args, seed) for _ in range(5)]
    res[label] = {'distinct_str_hash_outputs': len({o.split(' ')[0] for o in outs}),
                  'distinct_str_set_orders': len({o.split(' ')[1] for o in outs}),
                  'distinct_int_set_orders': len({o.split(' [')[1].split(']')[0] for o in outs}),
                  'flags_isolated_hashrand': outs[0].rsplit(' ', 2)[1:]}
out = {'experiment': 'E-P9-4', 'python': sys.version.split()[0], 'runs_per_config': 5,
       'utc': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'results': res}
os.makedirs('evidence', exist_ok=True)
json.dump(out, open('evidence/E-P9-4_hashseed_isolation.json', 'w'), indent=1)
print(json.dumps(out, indent=1))

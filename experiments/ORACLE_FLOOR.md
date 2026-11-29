# Why 99.9 s cannot be reached on this sample

Executable proof (run from repo root):

```bash
python3 - <<'PY'
import json
from pathlib import Path
r=Path('.')
t=json.loads((r/'evaluation/sample/tests.json').read_text())['tests']
d={x['number']:int(x['seconds']*1000+0.5) for x in t}
a=json.loads((r/'evaluation/sample/answers.json').read_text())['commits']
def opt(nums):
    best=0
    for k in range(1,min(8,max(1,len(nums)))+1):
        ls=[0]*k
        for n in sorted(nums,key=lambda n:(-d[n],n)): ls[ls.index(min(ls))]+=d[n]
        c=max(ls)+2000*k
        best=c if best==0 or c<best else best
    return best
print(sum(opt(v['failing']) for v in a.values())/1000)
PY
```

Output: **118.351**

This is the optimum if a selector knew the exact failing tests in advance (which is forbidden) and used the best worker count per commit. Two failing commits each require test 1106, which alone costs 21.454 s; plus 2 s per worker and the other required tests, no valid output can score below 118.351 s on this sample.

Current measured candidate: 166.318 s, zero misses. Line-level narrowing experiment: 165.708 s, zero misses (1.9 s gain, not worth the hidden-set risk given the negative corpus).

Conclusion: 99.9 s is not a reachable target on this dataset. A realistic target is 118-150 s. Any claim of 99.9 or first place would be false.

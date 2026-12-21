#!/usr/bin/env python3
from itertools import product
from pathlib import Path
from runpy import run_path
here=Path(__file__).resolve().parent
a=run_path(str(here.parent/'2026-12-22-terminal-six-signed-debit'/'verify.py'))['expect']
cols125=[(1,3),(1,4),(3,1),(3,6)]
cols333=[(1,2),(1,5),(2,1),(2,6)]
for j,v in enumerate(cols333):
    w=tuple(3*t%7 for t in v)
    k=w if w in cols125 else tuple(-t%7 for t in w)
    sign=1 if k==w else -1
    i=cols125.index(k)
    assert all((r[4+j]-3*sign*r[i])%7==0 for r in a)
kernel=[t for t in product(range(-3,4),repeat=4) if any(t)
        and all(sum(c*v for c,v in zip(r,t))%7==0 for r in a)]
assert len(kernel)==48 and min(sum(map(abs,t)) for t in kernel)==5
assert all(any(r[j]%7 for r in a) for j in range(8,12))
print('PASS: four rescaled 333 columns, 48 nonzero Lee words (minimum 5), 4 nonzero 335 columns')

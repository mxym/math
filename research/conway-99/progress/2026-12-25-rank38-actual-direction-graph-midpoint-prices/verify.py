#!/usr/bin/env python3
"""Pure integer replay; no external packages or network."""
import runpy
from pathlib import Path
from itertools import combinations_with_replacement
base=Path(__file__).parent
A=runpy.run_path(str(base/'rootbudget.py'));F=runpy.run_path(str(base/'four.py'))
rad=[7,10,11,14,15,16,17,18]
legal=[(s,t) for s,t in combinations_with_replacement(rad,2) if s+t<=25 and (s,t)!=(7,7) and (s!=7 or t<=13)]
assert legal==[(7,10),(7,11),(10,10),(10,11),(10,14),(10,15),(11,11),(11,14)]
print('PASS direction-graph compatibility', legal)
for w in (20,21,22):
 print('PASS midpoint four-line veto: width, positive orbits, residual tables before/after eligible complement vertices',w,*F['calc'](w),flush=True)
A['cap']()
for L,E,N,bounds in [(337,17441,1989,[34879,34882,34887]),(227,18052,3558,[36101,36104,36105])]:
 assert A['rootbudget'](N,L,E)==bounds
 print('PASS L022, physical demand, outside A, outside both, exact boundary:',L,E,E-30*L,N,bounds,flush=True)

from pathlib import Path
from collections import defaultdict
from runpy import run_path
import json
P=Path(__file__).resolve().parent
def read(n):return (P/n).read_text()
def module(n):return run_path(str(P/n))

C=module('verify.py')
C['run'](lambda i:read(f'certificates-{i}.txt'))
T={}
for i in range(3):
 for j,k,p in C['profile_family'](i):T.setdefault(p,[]).append((i,j))
F=sorted(T.items(),key=lambda z:-len(z[1]))
missing_ids={67,92,116,118,148,167}
assert len(F)==183
X={ij for i,(_,K) in enumerate(F) if i in missing_ids for ij in K}
assert len(X)==17
R=module('reverse-four-verify.py');raw=read('reverse-four-cert.json');R['verify'](raw)
X2={tuple(k) for k in json.loads(raw)[1]}
Q=module('rounded-verify.py')
Q['run'](lambda i:read(f'rounded-certificates-{i}.txt'))
X3={k for i,p,od,K in Q['getcases']() for k in K}
D=module('dual-slice-verify.py')
raw=read('dual-slice-certificates.txt');D['run'](raw)
X4={tuple(map(int,L.split()[1:3])) for L in raw.splitlines() if L}
assert [len(X2),len(X3),len(X4)]==[4,6,7]
assert X2|X3|X4==X and not X2&X3 and not X2&X4 and not X3&X4
print('M45_A4R_B4R_ALL_SHAPES',1244,'B-only 1227, reverse 4, orbit-integral 6, two physical slices 7; zero unresolved',flush=True)

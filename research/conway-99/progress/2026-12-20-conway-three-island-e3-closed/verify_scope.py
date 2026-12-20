"""The predecessor low-cap package supplies raw catalogue and the two checked logs."""
from itertools import permutations
from pathlib import Path
import sys
ints=lambda s:tuple(map(int,s))
base={ints(l.split()) for l in open(sys.argv[1]) if int(l.split()[2])==3}
dz={ints(l.split()[1:]) for l in open(sys.argv[2]) if l.startswith('NO ')}
sg={r[:2]+(3,)+r[2:] for l in open(sys.argv[3]) if l.startswith('ZERO ') for r in [ints(l.split()[1:])]}
P=list(permutations(range(7)));lo=(0,1,0,1,1,1,2)
small=lambda r:max(lo[i]+lo[P[r[0]][i]]+lo[P[r[1]][i]] for i in range(7))<=4
allcases={ints(l.split()[1:]) for l in (Path(__file__).parent/'cases.tsv').read_text().splitlines()}
s1=base-dz;s2=s1-sg;s3={r for r in s2 if small(r)}
print(len(base),len(s1),len(s2),len(s3),len(allcases))
assert (len(base),len(s1),len(s2),len(s3))==(307,54,40,31) and s3==allcases

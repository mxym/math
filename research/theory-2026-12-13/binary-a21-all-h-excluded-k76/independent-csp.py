from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

def dist(a,b):return (a^b).bit_count()
def compat(a,b):return all(dist(x,y) in {10,14,18} for x in a for y in b)
def solve(groups):
    if not groups:return True
    groups=sorted(groups,key=len)
    for x in groups[0]:
        possible=[[y for y in g if compat(x,y)] for g in groups[1:]]
        if all(possible) and solve(possible):return True
    return False
cases=[]
for line in Path(sys.argv[1]).open():
    p=line.split()
    if not p:continue
    if p[0]=='block':
        opts=[]
    elif p[0]=='options':
        assert int(p[1])==len(opts)
        opts.append(list(map(int,p[2:])))
        if len(opts)==15:cases.append(opts)
assert len(cases)==54
ct=Counter()
for L in cases:
    ordinary=[list(combinations(x,1)) if j<11 else [()] for j,x in enumerate(L)]
    tris=[[tuple(p) for p in combinations(x,2) if dist(*p)==12] if j<11 else list(combinations(x,1)) for j,x in enumerate(L)]
    for pattern in combinations([j for j,x in enumerate(tris) if x],6):
        assert not solve([tris[j] if j in pattern else ordinary[j] for j in range(15)])
        ct[len([j for j,x in enumerate(tris) if x])]+=1
assert ct=={6:42,7:84}
print(sorted(ct.items()))
print('ROOT_A21_D3_INDEPENDENT_CSP_EXIT_0')

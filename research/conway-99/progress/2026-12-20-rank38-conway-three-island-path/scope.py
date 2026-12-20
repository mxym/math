from itertools import permutations
from pathlib import Path
import sys
P=list(permutations(range(7)));H=(18,34,12,68,40,80,96)
raw={tuple(map(int,v.split())) for v in open(sys.argv[1]) if int(v.split()[2])==2}
a={r for r in raw if max(v.bit_count() for v in r[3:])==2}
exc=set()
for r in sorted(a):
    p,q,e,*m=r;d=next(i for i in range(7) if m[i].bit_count()==2)
    hs=[(H[i],H[P[p][i]],H[P[q][i]]) for i in range(7)]
    if sum(v not in (18,12) for v in hs[d])<2:
        exc.add(r);continue
    def deficit(i,j):
        return 2-(m[i]>>j&1)-(m[i]&m[j]).bit_count()-sum((a&b).bit_count() for a,b in zip(hs[i],hs[j]))
    k=0
    for i in range(7):
        if m[i]:continue
        js=[j for j in range(7) if j!=i and deficit(i,j)]
        if len(js)==3 and all(deficit(i,j)==2 for j in js) and all(not deficit(j,h) for j in js for h in js if j<h):k+=1
    if k:exc.add(r)
cards={tuple(map(int,v.split())) for v in (Path(__file__).parent/'epath8.in').read_text().splitlines()}
assert len(raw)==2704 and len(a)==15 and len(exc)==7 and a-exc==cards
print('raw two edges',len(raw),'path rows',len(a),'seven hand obstructions',len(exc),'named eight',len(cards))

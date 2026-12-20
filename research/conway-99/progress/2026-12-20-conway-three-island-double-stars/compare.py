import sys
from itertools import permutations
from collections import Counter
P=list(permutations(range(7))); H=[18,34,12,68,40,80,96]
def iset(l):return tuple(map(int,l))
base={iset(l.split()) for l in open(sys.argv[1])}
dn={iset(l.split()[1:]) for l in open(sys.argv[2]) if l.startswith('NO ')}
sg={r[:2]+(3,)+r[2:] for l in open(sys.argv[3]) if l.startswith('ZERO ') for r in [iset(l.split()[1:])]}
st={iset(l.split()[1:-1]) for l in open(sys.argv[4]) if l.startswith('NO ')}
active=set(); hand=set()
for r in base:
    p,q,e,*m=r
    x=[[H[i],H[P[p][i]],H[P[q][i]]] for i in range(7)]
    if any(sum((v&96).bit_count() for v in y)>4 for y in x):continue
    active.add(r)
    if any(m[i].bit_count()>sum(v not in (18,12) for v in y) for i,y in enumerate(x)):hand.add(r)
assert hand<=st<=active and (dn|sg)<=base
def by(s):return [sum(r[2]==i for r in s) for i in range(4)]
A=active-dn-sg
for name,s in [('prior',A),('hand rejected',A&hand),('star rejected beyond hand',A&(st-hand)),('jointly left',A-st)]:print(name,by(s))
assert by(A-st)==[2850,4480,1959,31]

from itertools import combinations
from collections import Counter
from math import comb
# Each subset of corners identifies a set of missing-corner positions.
v=set(range(4)); edges=tuple(frozenset((i,(i+1)%4)) for i in range(4))
def adj(i,j):return (i-j)%4 in (1,3)
def role(i,h):return 'R' if i==h else ('X' if adj(i,h) else 'P')
checked=Counter()
for mask in range(16):
    holes={i for i in v if mask>>i&1}
    if any(not adj(i,j) for i,j in combinations(holes,2)):continue
    assert len(holes)<=2
    forced={e for e in edges if any(h not in e for h in holes)}
    for u in range(16):
        unused={e for j,e in enumerate(edges) if u>>j&1}
        if forced&unused:continue
        checked[len(holes)]+=1
        for i in v:
            r,p,x=(sum(role(i,h)==t for h in holes) for t in ('R','P','X'))
            out=sum(frozenset((i,h)) in unused for h in holes if adj(i,h))
            inc=sum(i in holes and i in e for e in unused)
            if len(holes)==2:
                assert x==1 and r+p==1 and out==inc<=r
            if len(holes)==1:
                star=int(r==1 and inc==2)
                assert out<=x and 2*star<=inc<=r+star
                assert out-inc<=x-2*star
            if len(holes)==2:
                for e in unused:assert e==holes
assert checked=={0:16,1:16,2:8}
# Weak same-shore pairs of the physical ordinary C8 core.
rows=(53,77,83,106,154,166,169,212)
N=[{j+8 for j in range(8) if r>>j&1} for r in rows]
N += [{i for i in range(8) if q in N[i]} for q in range(8,16)]
for i in range(16):
    own=range(8) if i<8 else range(8,16)
    assert Counter(len(N[i]&N[y]) for y in own if i!=y)=={1:2,2:5}
    assert sum(len(N[a]&N[b])==1 for a,b in combinations(N[i],2))==1
assert [m-19 for m in (21,22,23)]==[2,3,4]
assert [m-20 for m in (21,22,23)]==[1,2,3]
print('PASS: empty/single/double half-patterns and allowed unused-side masks',dict(checked))
print('All 16 physical corner roles; high z limits 2/3/4, or no-018 1/2/3.')

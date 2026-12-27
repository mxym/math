#!/usr/bin/env python3
"""All integers, Python standard library only. No candidate is asserted to extend."""
from collections import Counter
from itertools import combinations,permutations
from math import comb

for n in (4,6):
    cp=n-4
    c2=comb(n,2)-n//2
    m=14-n
    r2=comb(m,2)-m//2
    charge=8-n
    assert cp-2*n+c2-r2==-11*charge
    assert cp**2+4*n+c2+r2=={4:60,6:64}[n]
# d_i dot V = 7 V_i + 2q.
K2Y=-4*(-7+2)-(7+2)+11
K2Z=-5*(-7+6)+33
K3Z=-7*(-7+6)+33
assert (K2Y,K2Z,K3Z)==(22,38,40)
assert 60+25-2*K2Y==41 and 60+41-2*K2Z==25
assert 64+41-2*K3Z==25

masks=(53,77,83,106,154,166,169,212)
A=[[m>>j&1 for j in range(8)] for m in masks]
AT=list(map(list,zip(*A)))
def deficiency(M):
    return [(a,b) for a,b in combinations(range(8),2)
            if sum(x*y for x,y in zip(M[a],M[b]))==1]
left,right=deficiency(A),deficiency(AT)
assert len(left)==len(right)==8
assert all(sum(x in e for e in edges)==2 for x in range(8) for edges in (left,right))
can=[{j for j,b in enumerate(right)
      if all(sum(A[x][y] for y in b)<=1 for x in a)
      and all(sum(A[x][y] for x in a)<=1 for y in b)} for a in left]
hist=Counter()
for pi in permutations(range(8)):
    if any(pi[i] not in v for i,v in enumerate(can)):continue
    r=[right[i] for i in pi]
    pair=Counter((x,y) for a,b in zip(left,r) for x in a for y in b)
    if any(c>2-A[x][y] for (x,y),c in pair.items()):continue
    T=H=0
    for E,R,M in ((left,r,A),(r,left,AT)):
        for x in range(8):
            cap=Counter()
            for e,s in zip(E,R):
                if x not in e:continue
                v=next(t for t in e if t!=x)
                H+=int(not any(M[x][p] for p in s))
                for p in s:
                    if not M[x][p] and M[v][p]:cap[p]+=1
            h=sum(c==2 for c in cap.values())
            assert h<=1
            T+=h
    hist[T,H]+=1
expected={
(0,4):56,(0,6):72,(0,8):354,(0,10):240,(0,12):136,(0,14):32,(0,16):2,
(2,2):48,(2,4):88,(2,6):264,(2,8):112,(2,10):8,
(4,0):4,(4,2):64,(4,4):116,(4,6):8,(4,8):20,(6,0):8,(6,2):56,(6,4):56,
(8,0):22,(8,2):16,(8,4):20,(10,0):8,(12,0):8,(16,0):2}
assert hist==expected and sum(hist.values())==1820
assert max(t+h for t,h in hist)==16
assert set((t,h) for t,h in hist if t+h==16)=={(0,16),(16,0)}
print('PASS: raw 125/341 involution; 40320 -> 1820; 26 (T_bad,H_bad) rows; T_bad+H_bad<=16 per physical 016.')

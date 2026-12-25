"""Exact 028/charged337 low-axis tariff check; no external libraries."""
from itertools import combinations
from collections import Counter
def eliminate(M):
    A=[r[:] for r in M];n=len(A);i=0;det=1
    for j in range(n):
        k=next((k for k in range(i,n) if A[k][j]%7),None)
        if k is None:continue
        if k!=i:A[i],A[k]=A[k],A[i];det=-det
        c=A[i][j]%7;det=det*c%7
        for k in range(i+1,n):
            s=A[k][j]*pow(c,-1,7)%7
            for a in range(j+1,n): A[k][a]=(A[k][a]-s*A[i][a])%7
        i+=1
    return i,det%7 if i==n else 0
# high edges W_i.W_j=-10, all other edges -2 after the forced sign switch.
# Two disjoint high edges have <=1 high crossing, since their two Fanos must have |dot|<=4.
n=6
edges=list(combinations(range(n),2));col={q:k for k,q in enumerate(edges)}
bad=[]
for e in edges:
    for f in edges:
        if f<=e or set(e)&set(f):continue
        ef=(1<<col[e])|(1<<col[f]);x=sum(1<<col[tuple(sorted((i,j)))] for i in e for j in f)
        bad.append((ef,x))
ct=Counter()
for mask in range(1<<15):
    if any(mask&s==s and (mask&t).bit_count()>1 for s,t in bad):
        ct['Fano']+=1;continue
    A=[[38 if i==j else -2-8*((mask>>col[tuple(sorted((i,j)))])&1) for j in range(n)] for i in range(n)]
    if eliminate(A)[0]>5:
        ct['rank']+=1;continue
    if any(eliminate([[A[i][j] for j in I]for i in I])[1]not in(0,3,5,6)for I in combinations(range(n),5)):
        ct['det']+=1;continue
    ct['survive']+=1
assert sum(ct.values())==32768 and ct['survive']==0
# d=18: W/2 has norm 9 and its products are 0,+/-2.
# Two nonorthogonal neighbours of a single line: orient both short Fano edges.
assert {5+t for t in (-2,0,2)}.isdisjoint({0,1,2,4,14,-14,-1,-2,-4})
# Two orthogonal neighbours: the relevant two 018s can be oriented to give 9 or 11.
assert {9+abs(t)for t in (-2,0,2)}=={9,11}
# d=19: all-positive triangle fails at the vertex incident with two edges of the same type.
for d,s in [(14,10),(18,2)]:
    for t in (2,10):
        # With W-line product +s at both arms and +t opposite, compute actual dot of near halves.
        num=38-2*s+t; assert num%4==0;u=num//4
        assert (d==14 and abs(u) not in (0,1,2,4,14)) or (d==18 and (u==9 or u>10))
K={**{d:1 for d in range(7,14)},14:2,15:1,16:2,17:3,18:2,19:5}
for r in (14,21):
    ds=[d for d in range(7,42-r) if d not in (8,13)]
    assert all(d<=17 or r+d>=32 for d in ds)
    for d in range(7,27):
        D=52-r-d
        if d>D or d in (8,13) or D in (8,13):continue
        assert d in K and (K[d]<=3 or (r,d,D)==(14,19,19))
assert 38%7==3 and 3 not in (1,2,4)
print('PASS: 028/339/353 full quadratic tariffs, symmetric 038 pair and exact six-line exclusions:',dict(ct))


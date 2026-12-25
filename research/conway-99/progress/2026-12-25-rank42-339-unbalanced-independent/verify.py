"""Exact mother-domain combinatorics only; no 37-table exclusion is assumed, standard library only."""
from itertools import permutations,combinations,combinations_with_replacement,product
from functools import cache
from pathlib import Path
import json
R=Path(__file__).parent
J=(3,4,5,6,9,10,11,12,13,16,17,18,19,20)
pairs=list(combinations(range(6),2)); pairidx={p:i for i,p in enumerate(pairs)}
P6=list(permutations(range(6)))
def act(p):return tuple(pairidx[tuple(sorted((p[i],p[j])))]for i,j in pairs)
P15=[act(p)for p in P6]
def orbit_tables():
    circle=[x for x in product(range(7),repeat=2)if sum(v*v for v in x)%7==5]
    dot=lambda a,b:sum(x*y for x,y in zip(circle[a],circle[b]))%7
    D=[[dot(i,j) for j in range(8)]for i in range(8)]
    O=[p for p in permutations(range(8))if all(D[i][j]==D[p[i]][p[j]]for i,j in combinations(range(8),2))]
    C=[s for s in combinations_with_replacement(range(8),6)if all(sum(circle[i][d]for i in s)%7==0 for d in (0,1)) and s==min(tuple(sorted(p[i]for i in s)) for p in O)]
    assert len(O)==16 and len(C)==6
    result=[]
    for s in C:
        lev=[tuple(v for v in J if (v-4-3*D[s[i]][s[j]])%7==0)for i,j in pairs]
        group=[p for p in P15 if all(lev[i]==lev[j]for i,j in enumerate(p))]
        def fill(i,rem,row):
            if i==5:
                if rem[-1]:return
                if row==min(tuple(row[j]for j in p)for p in group):result.append(row)
                return
            for a in product(*[lev[pairidx[i,j]]for j in range(i+1,6)]):
                if sum(a)!=rem[i]:continue
                r=list(rem)
                for j,w in enumerate(a,i+1):r[j]-=w
                valid=True
                for j in range(i+1,6):
                    ks=[lev[pairidx[tuple(sorted((j,k)))]]for k in range(i+1,6)if k!=j]
                    if not(sum(min(e)for e in ks)<=r[j]<=sum(max(e)for e in ks)):valid=False;break
                if valid:fill(i+1,r,row+a)
        fill(0,[33]*6,())
    assert len(result)==len(set(result))==39
    return set(result)

from math import comb
from collections import Counter
rows=orbit_tables()
shells=Counter()
for r in rows:
    s={2*sum(r[pairidx[z]]for z in combinations(p,2))for p in combinations(range(6),3)if 0 in p}
    shells.update(s)
assert len(rows)==39 and 28 not in shells
assert sorted(shells)==[22,26,30,32,34,36,38,40,44,46,48,50,52,54,58,60,64,68,72]
assert shells[26]==8 and shells[30]==3
circle=[(i,j)for i,j in product(range(7),repeat=2)if (i*i+j*j)%7==5]
for a in circle:
    dirs=[c for c in circle if (3*sum(x*y for x,y in zip(a,c)))%7 in(0,1,6)]
    assert len(dirs)==4 and all((3*sum(x*y for x,y in zip(c,d)))%7 in(0,1,6)for c,d in product(dirs,repeat=2))
assert 6*16-60>2*comb(6,2) and 5*16-60==2*comb(5,2)
for mask in range(512):
    e=mask.bit_count();deg=[sum((mask>>(3*i+j))&1 for i in range(3))for j in range(3)]
    for u in range(4):assert 36+6*u-3*e>16-u-sum(comb(t,2)for t in deg)
U=[(1,0),(-1,0),(0,1),(0,-1)]
v4={28+sum(z*z for z in map(sum,zip(*s)))for s in product(U,repeat=4)}
assert v4=={28,30,32,36,38,44}
for s in product(U,repeat=4):
    if 28+sum(z*z for z in map(sum,zip(*s)))==44:assert len(set(s))==1
assert 36+81-2*42==33
assert 44+22-2*18==30
ok=[]
for mask in range(512):
    A=[[mask>>(3*i+j)&1 for j in range(3)]for i in range(3)]
    if any(sum(r)<2 for r in A+list(zip(*A))):continue
    if any(sum(a*b for a,b in zip(r,t))>2 for x in(A,list(zip(*A)))for r,t in combinations(x,2)):continue
    ok.append(mask.bit_count())
assert set(ok)=={6,7}
print('PASS 39 formal mother tables, no two-sided 028; scoped 026/030 table counts 8/3. Independent four-line residual restriction, 512 true-site cap, e<=4; saturation F^2=44, identical four signed directions, cross 6/7.')

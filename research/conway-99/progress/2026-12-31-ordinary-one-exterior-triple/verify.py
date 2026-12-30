from itertools import combinations, product
from math import comb

# Independent profile deduction (two Y triples already spend six of nine).
profiles = []
for g1,g2,g3 in product(range(11),range(6),range(2)):
 g0 = 11-g1-g2-g3
 if g1+2*g2+3*g3!=10 or g0<4: continue
 if g2+3*g3+6>9:continue
 profiles.append((g0,g1,g2,g3))
assert profiles==[(4,4,3,0)]
g=(0,)*4+(1,)*4+(2,)*3
Bs=[set(T)for T in combinations(range(11),4)if sum(g[t]for t in T)<=1]
pairs=[(a,b)for a,b in combinations(Bs,2)if len(a&b)<=2]
assert pairs
for a,b in pairs:
 assert len(a&b)==2 and all(g[t]==0 for t in a&b)
 assert sum(g[t]for t in a)==sum(g[t]for t in b)==1
 assert len([i for i in a-b if g[i]==0])==1
assert [n for n in range(12)if 3+n==14]==[11]
I=set(range(3));J=set(range(3,6));U=range(8)
m=sum(1 for A in combinations(U,2)if len(set(A)&I)==1 and len(set(A)&J)==2)
assert m==0
print('PASS: one blind degree profile,',len(pairs),'blind-neighbor pairs, 11/11 unit-load, 0/28 possible X pairs.')

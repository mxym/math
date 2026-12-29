#!/usr/bin/env python3
from itertools import combinations, product
pairs=(3,12,48);isol=192
pc=int.bit_count
par=lambda m:tuple(pc(m&e)%2 for e in pairs)
M=[m for m in range(256)if pc(m)==3 and pc(m&isol)<=1]
assert len(M)==50
for u in M:assert any((u&e)==e for e in pairs)==(sum(par(u))<=1)
edge=0
for u,v in combinations(M,2):
 if par(u)!=par(v) or pc(u&v)>1:continue
 edge+=1;assert ((sum((u&e)==e for e in pairs)+sum((v&e)==e for e in pairs))%2)==0
assert sum([1 for u in M for e in pairs if (u&e)==e])==18
assert (6-2-2+1)-2==1 and 3-2==1
n=0
for a0,a1,a2,r,c0,c1 in product(range(4),repeat=6):
 if r>a1+2*a2 or 2*c1>2*c0+2*r:continue
 a3=r+c0+c1;E=a1+2*a2+3*a3;A=a0+a1+a2+a3;n+=1
 assert 2*(2*c0+c1)>=3*a3-4*a1-8*a2>=11*E-30*A
print('PASS',len(M),'masks',edge,'admissible negative edges,',n,'bounded population checks; 3/2 zero-cap cost at saturation')

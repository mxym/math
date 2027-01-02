from itertools import combinations
from collections import Counter
bit=lambda a:sum(1<<i for i in a)
D=[43,86,89,101,149,172,178,202]
tr=lambda M:[bit(i for i,r in enumerate(M)if r>>j&1)for j in range(len(M))]
F=[bit((i+j)%7 for j in (0,1,2,4))for i in range(7)];B=255;out=Counter()
for x,a in combinations(range(8),2):
 h=D[x]&D[a]; rest=(D[x]|D[a])^B
 if rest.bit_count()<2:continue
 assert rest.bit_count()==2 and h.bit_count()==2
 y,b=[i for i in range(8)if rest>>i&1];D2=tr(D);h2=D2[y]&D2[b];assert h2.bit_count()==2 and (D2[y]|D2[b])^B==bit([x,a]);assert h2&bit([x,a])==0 and h&rest==0
 out[sum((D[i]&h).bit_count() for i in range(8)if h2>>i&1)]+=1
assert out=={1:8,2:12}
for x,y in combinations(range(7),2):
 bins=Counter((F[x]>>j&1,F[y]>>j&1)for j in range(7));assert bins=={(0,0):1,(0,1):2,(1,0):2,(1,1):2};u=next(j for j in range(7)if not((F[x]|F[y])>>j&1));assert sum(F[i]>>u&1 for i in range(7)if i not in (x,y))==4
for t,u in ((0,0),(1,0),(0,1)):
 assert 2*(3+t)+(7-(3+t)-t)==10 and 2*(1+u)+(13-(1+u)-u)==14
assert 1-3-3+5==0 and 2-7+7-7+14+7-16==0
print('PASS: 20 ordinary pin squares, 21 Fano root pairs, three two-hit height cases, and orthogonal 125 pair.')

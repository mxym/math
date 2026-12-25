from itertools import combinations
from math import comb
adj=lambda i,j: i!=j and i//2==j//2
A=[ix for ix in combinations(range(14),3) if not any(adj(x,y)for x,y in combinations(ix,2))]
assert len(A)==280==8*comb(7,3)
common={(i,j)for i in range(3)for j in range(3,6)if i+3!=j or i==2}
degree=lambda i:sum(i in edge for edge in common)
assert len(common)==7 and sum(comb(degree(i),3)for i in range(6))==2
w=(1,1,1,-1,-1,0)
assert sum(w)==1 and 3*sum(a*a for a in w)-2*sum(w[i]*w[j]for i,j in common)==23
assert (16*4+12*6)-14*20+7*23+2==19
assert 99*len(A)//2==13860 and (99*len(A))//64==433
assert 32+3*3*7+2*9-14*6==29
print('PASS: verified slots =',99*len(A),'flags per source =',16*comb(4,3),'angle-six collisions per pair = 2, conditional ceiling = 433')

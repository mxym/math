"""Exact transfer scalars and flag weights. Python standard library."""
from itertools import product
def transfer(k,a,b,c):
 s=3*k
 X=(a,b,c)
 Q=((42,7*s,0),(7*s,21*s-14*s+2*s*s,-11*s),(0,-11*s,99))
 t=sum(X[i]*Q[i][j]*X[j] for i,j in product(range(3),repeat=2))
 q=b*s-9*c
 return q,t,t-11*q
assert transfer(5,3,-1,-2)==transfer(4,-2,1,1)==(3,39,6)
assert 21-5*3==6 and 2*(21-5*3)>6
assert 39+23+2*(7*-3+2*3)==32<44
for e in (0,1):
 cost=39+2*23+2*(2-7*e)+4*(7*-2+2*3)
 assert cost==57-14*e and (cost<55 if e else cost-55<4)
cand=[(t,l)for t in range(5)for l in range(t+1)if t!=4 or l<=1]
assert len(cand)==12 and all(2*t+l<=9 for t,l in cand)
ab=[(t+u,l+m)for (t,l),(u,m) in product(cand,repeat=2)]
assert (max(t for t,l in ab),max(l for t,l in ab),max(2*t+l for t,l in ab))==(8,6,18)
print('PASS transfers (3,39,6) twice; doubles nonedge/edge costs 57/43; 12 shore and 144 paired flag budgets; caps 8/6/18')

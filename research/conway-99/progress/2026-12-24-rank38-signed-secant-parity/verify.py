"""Rank-38 transversal-tangent parity detector. Standard Python 3.8+."""
from itertools import product
from collections import Counter
def ip(x,y):return sum(a*b*g for a,b,g in zip(x,y,(1,1,1,3)))%7
F=list(product(range(7),repeat=4))
O=[v for v in F if next((a for a in v if a),0)==1 and ip(v,v)==0]
U=[v for v in F if ip(v,v)==1 and v<=tuple(-a%7 for a in v)]
assert (len(O),len(U))==(50,175)
x=(0,0,1,0); e=(0,1,0,3); ep=(0,4,0,2); n=(1,0,0,0)
assert ip(e,e)==ip(ep,ep)==0 and ip(e,ep)==ip(n,n)==1
def circ(u):return sum(1<<i for i,k in enumerate(O)if ip(k,u)==0)
C=circ(x);mask=0x7644ea082080;hist=Counter()
def side(u):
 b=ip(u,x);assert b in(1,6)
 v=tuple((b*a-z)%7 for a,z in zip(u,x))
 c=ip(v,e);lam=c if c else (-2*ip(v,ep))%7 # q(n)=1
 assert lam
 return lam in (1,2,4)
for u in U:
 D=circ(u);j=(D&C).bit_count();v=(D&mask).bit_count()%2
 assert v==int(j==2 or(j==1 and side(u)))
 hist[j,v]+=1
assert hist=={(0,0):42,(1,0):24,(1,1):24,(2,1):84,(8,0):1}
print("PASS all 175 circles, explicit 15-point binary mask",dict(hist))

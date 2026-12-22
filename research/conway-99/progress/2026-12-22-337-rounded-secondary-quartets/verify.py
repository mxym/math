"""Exact exterior rounding checks for a conditioned common-secondary quartet."""
from itertools import combinations
from fractions import Fraction as F

O={0,2,4,6}
A={1,3,5,7}
labels=[(i,j) for i,j in combinations(range(14),2) if (i^1)!=j]
assert len(labels)==84
def roundcost(j,k):
    q=[(8,10),(3,8),(3,5)][k]
    q_axes={v//2 for v in q}
    Oflip=O^{0,1}
    def cost(v):
        u=3 if v in O else 1 if v in A else 0
        w=3 if v in Oflip else 1 if v in (A^{0,1}) else 0
        return (4-j)*u+j*w  # cost numerator over 8
    u0=0
    delta=[]
    for x in labels:
        if x==q:continue
        c=len(q_axes & {v//2 for v in x})
        d=len(set(q)&set(x))
        center0=-5*sum(cost(v) for v in x)+(8+k)*(2-c-2*d)
        center1=center0-8*(8+k)
        dist=lambda s:min(s%40,(-s)%40)**2
        val=dist(center0)
        u0+=val
        delta.append(dist(center1)-val)
    return F(u0+sum(sorted(delta)[:12]),1600)

rounds=[[roundcost(j,k) for k in range(3)] for j in range(3)]
assert rounds==[[F(6),F(126,25),F(7)],[F(251,50),F(231,50),F(15,2)],[F(22,5),F(126,25),F(9)]]
for j in range(3):
    for k in range(3):
        u=8*(F(31,2)-F(14,5)*(1+F(k,8))**2)+F(7,4)*j*(4-j)-rounds[j][k]/2
        assert u<6*(18-k)
        if not j:assert u<6*(17-k)
# The finite histogram implications in the six-set argument:
def partitions(n,b=3):
    if n==0:yield ()
    for j in range(1,min(b,n)+1):
        for y in partitions(n-j,j):yield (j,*y)
pairs=lambda m:sum(z*(z-1)//2 for z in m)
assert max(map(pairs,partitions(5)))==4
assert [x for x in partitions(6) if pairs(x)>=5]==[(3,3)]
assert 2*99381-6*27720==32442
print(rounds)

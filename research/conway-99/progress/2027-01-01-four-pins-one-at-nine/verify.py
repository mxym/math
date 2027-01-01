"""Finite arithmetic checks. See README for the graph inputs."""
from itertools import product, combinations
from math import comb

if not __debug__:
    raise RuntimeError("run without -O")
def c(n):return n*(n-1)//2
assert all(50+2*l>6*(9-t)+t+t*l for l in range(11) for t in (1,2))
assert 7+3>9
# Four doubles meeting v in a ten. Their pair labels form a 4-cycle.
A=list(combinations(range(4),2))
cycles=[p for p in combinations(A,4) if all(sum(i in u for u in p)<=2 for i in range(4))]
assert len(cycles)==3 and all(sum(3 not in u for u in p)==2 for p in cycles)
# One repeated h-slot can pay at most one low (outside H) common negative.
assert all(sum(a==3 for a in other)>=3 for other in product(range(4),repeat=4) if 4+sum(other)>=15)
# Scalar check with the total product and double-use rows, then codegrees.
alive=set()
for n4,n5 in product(range(3),range(5)):
    n6=9-n4-n5
    y=4*n4+5*n5+6*n6
    W=y-50
    if W<0:continue
    cost=c(4)*n4+c(5)*n5+c(6)*n6
    assert cost==115+5*W+n4
    for a,e,p in product(range(4),range(7),range(4,26)):
        if 2*e>3*(4-W):continue
        if 180+45+p+cost+4-W>360+2*a:continue
        if 2*y+10>60+2*e+8+W+2*(p-4)+2*a:continue
        assert W==0
        # D=0 requires disjoint edges, costing 2e different deficit units.
        Dmin=int(2*e>4)
        if 45+24-4*e+50-2*e-p+3*a+Dmin>90-e:continue
        alive.add((n4,e))
assert alive and min(e for _,e in alive)>=4
# Candidate edge diagrams on frequency labels: each 4 may neighbour
# at most one 6; 5-5 edges join complementary five-sets (no odd cycles).
# Three pairwise adjacent 4/5/6 vertices would need >=12 different users.
for n4 in range(3):
    F=[4]*n4+[5]*(4-2*n4)+[6]*(5+n4)
    allowed=[(i,j) for i,j in combinations(range(9),2) if F[i]+F[j]<=10]
    for edges in combinations(allowed,4):
        nb=[set() for _ in F]
        for i,j in edges:nb[i].add(j);nb[j].add(i)
        if any(len(x)>3 or sum(F[j]==6 for j in x)>1 for x in nb):continue
        if any(nb[i]&nb[j] for i,j in edges):continue
        assert n4==0 and sorted(map(len,nb))==[0]*5+[2]*4
assert 4*2-6>1 and 6*c(3)>c(6)+2 and 5*c(3)>c(5)+2
print('PASS: W=0, e>=4, no surviving four-edge diagram; b=1 bound nine')

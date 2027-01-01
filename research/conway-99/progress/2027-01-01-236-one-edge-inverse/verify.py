from itertools import combinations,product
from math import comb

# q, norm, station values, number of edges in the chosen set
def reflected(q,n,vals,edges):
    m=len(vals)
    d2=23*m+4*comb(m,2)-14*edges
    return m-q,d2+n-2*(7*sum(vals)+2*q*m)
assert reflected(2,36,[1,1],1)==(0,28)
assert reflected(0,28,[1,1],1)==(2,36)
assert reflected(2,36,[1,1,0],3)==(1,23)
assert reflected(1,23,[0,0,1],3)==(2,36)
assert [reflected(2,36,[1,1,1,0],3+i)[1] for i in (0,1,2)]==[36,22,8]

# For a positive edge and its triangle, projections on named signs
# and on all exterior vertex types. Ensure the actual involution at each site.
for source,delta,target in [
    ([1,1,-1],[2,2,-2],[1,1,-1]),
    ([1,1,0],[1,1,1],[0,0,1]),
]:
    assert [a-b for a,b in zip(delta,source)]==target
    assert [a-b for a,b in zip(delta,target)]==source
for n,sgn in product((0,1),(-1,0,1)):
    if n and sgn==1:continue
    h=-n-sgn
    assert -1<=h<=1 and -n-h==sgn
    assert (h==1)==(n==0 and sgn==-1)
assert 14-(5+5-1)==5
assert 17-(6+3+3)==5
assert 99-3-3*12==60
seen=0;dist={}
for N in combinations(range(14),6):
    S=set(N)
    nn=sum((2*i in S and 2*i+1 in S) for i in range(7))
    zz=sum((2*i not in S and 2*i+1 not in S) for i in range(7))
    assert zz==nn+1
    seen+=1;dist[nn]=dist.get(nn,0)+1
assert seen==3003
assert all(comb(2+i,2)>=1+2*i for i in range(15))
possible=[e for e in range(16) if 17+4*(1+e)<=2*comb(6,2)-e]
assert possible==[0,1]
assert [(6-2*e)+(1+e) for e in possible]==[7,6]
assert 7+3+3*(4-2)==16<9*4//2
print("PASS two inverse sign tables; 123 matching masks",seen,"negative-edge histogram",sorted(dist.items()),"capacities 7/6")

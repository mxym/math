"""Exact closed-walk fibres and reduced-cost wall pruning."""
from fractions import Fraction
from itertools import product

ZERO=(0,0,0,0,0)
A=(1,0,0,0,1)
B=(0,1,0,0,1)
Z=(0,0,1,0,0)
X=(0,0,0,-1,0)
edges=[
 (0,0,ZERO),(0,0,Z),(0,0,A),(0,0,B),
 (1,1,(0,0,0,0,-1)),(1,1,(0,0,0,0,2)),
 (0,1,X),(1,0,X),
]
def mul(a,b):
    x,y,z,q,r=a
    i,j,k,s,t=b
    return x+i,y+j,z+k+x*j,q+s,r+t
def fibres(edges,T):
    state=[{ZERO},set()]
    for n in range(T+1):
        yield n,state[0]
        new=[set(),set()]
        for u,v,w in edges:
            new[v].update(mul(z,w) for z in state[u])
        state=new

def prune(edges,normal,beta):
    costs=[sum(p*(a-b) for p,a,b in zip(normal,beta,w[-2:])) for u,v,w in edges]
    dist=[0,None]
    for _ in range(2):
        for (u,v,w),c in zip(edges,costs):
            if dist[u] is not None and (dist[v] is None or dist[u]+c<dist[v]):
                dist[v]=dist[u]+c
    zero=[]
    for (u,v,w),c in zip(edges,costs):
        if dist[u] is None or dist[v] is None:
            continue
        d=c+dist[u]-dist[v]
        assert d>=0
        if d==0:
            zero.append((u,v,w))
    forward=(any(u==0 and v==1 for u,v,w in zero))
    back=(any(u==1 and v==0 for u,v,w in zero))
    return zero if forward and back else [e for e in zero if e[:2]==(0,0)]

root_side=prune(edges,(1,0),(0,0))
only_central=prune(root_side,(0,-1),(0,0))
only_heis=prune(root_side,(0,1),(0,1))
assert root_side==edges[:4]
assert only_central==edges[:2]
assert only_heis==edges[2:4]
full_compat=0
for (n,values),(_,reduced) in zip(fibres(edges,16),fibres(root_side,16)):
    assert {w for w in values if w[3]==0}==reduced
    if n>0 and n%2==0:
        assert not any(w[4]==-n//2 for w in reduced)
    full_compat+=len(values)

checks=0
for n,values in fibres(root_side,40):
    got=[set() for _ in range(n+1)]
    for x,y,z,q,r in values:
        assert q==0 and 0<=r<=n
        got[r].add((x,y,z))
    for m in range(n+1):
        expected={(i,m-i,z) for i in range(m+1) for z in range(i*(m-i)+n-m+1)}
        assert got[m]==expected
        assert len(got[m])==m*(m+1)*(m-1)//6+(m+1)*(n-m+1)
        checks+=1

# Independent period-preserving pruning example: a literal three-edge root
# cycle with mean (0,0) and a competing unit-time loop with mean (1,0).
# A full path at mean (0,0) is forced to use the first cycle only.
counter=0
state={(0,0)}
for n in range(150):
    assert {(v,c) for v,c in state if v==0 and c==0} == ({(0,0)} if n%3==0 else set())
    future=set()
    for v,c in state:
        future.add(((v+1)%3,c))
        if v==0:
            future.add((0,c+1))
    state=future
    counter+=1
print("all ambient small outputs / complete conditional Heisenberg fibres / exact clock progression:",
      full_compat,checks,counter)

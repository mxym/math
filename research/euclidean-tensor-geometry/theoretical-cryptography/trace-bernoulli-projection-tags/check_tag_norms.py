"""Exact p-adic norm tags and invariant orbit quotient fixtures."""
from itertools import combinations,permutations,product

def ordp(n,p):
    assert n
    z=0
    while n%p==0:n//=p;z+=1
    return z
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def norm(a):return a[0]**2-2*a[1]**2
P=[3,5,7,11,13,17,19,23,29,31,37,41]
binary=0;relative=0
for j in range(2,18):
    # Q(sqrt2)/Q, with positive conjugates j ± sqrt2.
    A=norm((j,1))
    ps=[p for p in P if A%p][:3]
    assert len(ps)==3
    # Then K(sqrt3)/K, K=Q(sqrt2), q=j+sqrt2 ± sqrt3.
    B=add(mul((j,1),(j,1)),(-3,0))
    NB=norm(B)
    pr=[p for p in P if NB%p][:3]
    assert len(pr)==3
    for cnt in product(range(4),repeat=3):
        T=1; U=1
        for p,k in zip(ps,cnt):T*=p**k
        for p,k in zip(pr,cnt):U*=p**k
        assert tuple(ordp(norm((T*j,T)),p)//2 for p in ps)==cnt
        assert norm((T*j,T))==A*T*T
        assert tuple(ordp(norm(mul(B,(U*U,0))),p)//4 for p in pr)==cnt
        assert norm(mul(B,(U*U,0)))==NB*U**4
        binary+=1;relative+=1

def acyclic(V,E):
    U=set(V)
    while U:
        choices={v for v in U if not any((u,v) in E for u in U)}
        if not choices:return False
        U-=choices
    return True

# Swapping the two conjugates in each 2-element orbit is the model action.
orb=(0,0,1,1,2,2); sig=(1,0,3,2,5,4)
V=tuple(range(6))
edges=list((i,j) for i in V for j in V if orb[i]!=orb[j])
orbit_edges=[]
for i,j in edges:
    if (i,j)<(sig[i],sig[j]):
        orbit_edges.append({(i,j),(sig[i],sig[j])})
graphs=0; cycles=0; directed=0
for mask in range(1<<len(orbit_edges)):
    E=set().union(*(u for j,u in enumerate(orbit_edges) if mask>>j&1))
    Q={(orb[i],orb[j]) for i,j in E}
    assert acyclic(V,E)==acyclic(range(3),Q) or not acyclic(V,E)
    graphs+=1
    if not acyclic(V,E):cycles+=1
    if E and acyclic(V,E):directed+=1

print("quadratic tags / relative degree-four norm tags / invariant digraphs / cyclic / directed acyclic:",binary,relative,graphs,cycles,directed)

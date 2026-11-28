"""Exact reverse-pair saturation versus enumerated observations."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
from random import Random


def ta(T, x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in T)


def add(x, y):
    return tuple(a+b for a,b in zip(x,y))


def minus(x, y):
    return tuple(a-b for a,b in zip(x,y))


def basis(rows):
    piv = {}
    for row in rows:
        v = list(map(Q,row))
        for i,p in sorted(piv.items()):
            z = v[i]
            if z:
                v = [a-z*b for a,b in zip(v,p)]
        i = next((i for i,a in enumerate(v) if a),None)
        if i is not None:
            d = v[i]
            piv[i]=tuple(a/d for a in v)
    return tuple(piv.values())


def solver(T, edges, size, q):
    d = len(T)
    pairs = tuple(product(range(size),repeat=2))
    U = {p:() for p in pairs}
    U[q,q] = ((0,)*d+(1,),)
    rounds = 0
    while True:
        nxt = {p:list(U[p]) for p in pairs}
        for (s,v,a),(t,w,b) in product(edges,repeat=2):
            shift=minus(a,b)
            for x in U[v,w]:
                y=add(ta(T,x[:-1]), tuple(x[-1]*r for r in shift))
                nxt[s,t].append(y+(x[-1],))
        nxt = {p:basis(s) for p,s in nxt.items()}
        rounds += 1
        if sum(map(len,U.values()))==sum(map(len,nxt.values())):
            return basis(x[:-1] for x in nxt[q,q]),rounds
        U = nxt


def obs(T, edges, size, q, stop):
    d=len(T)
    frontier=[set() for _ in range(size)]
    frontier[q].add((0,)*d)
    yield 0,frontier
    pow_rows=tuple(tuple(int(i==j) for j in range(d)) for i in range(d))
    for n in range(1,stop+1):
        nxt=[set() for _ in frontier]
        for s,v,a in edges:
            shift=ta(pow_rows,a)
            for x in frontier[s]:
                nxt[v].add(add(x,shift))
        frontier=nxt
        yield n,frontier
        pow_rows=tuple(tuple(sum(a*T[k][j] for k,a in enumerate(row))
                                for j in range(d)) for row in pow_rows)


def brute_span(T, edges, size, q, stop):
    ds=[]
    for _,panels in obs(T,edges,size,q,stop):
        if panels[q]:
            w=min(panels[q])
            ds+= [minus(v,w) for v in panels[q]]
    return basis(ds)


def period(edges,size,q):
    dist={q:0}
    work=[q]
    for i in work:
        for a,b,_ in edges:
            if a==i and b not in dist:
                dist[b]=dist[a]+1
                work.append(b)
    assert len(dist)==size
    return gcd(*(dist[a]+1-dist[b] for a,b,_ in edges))


def grade(T,U,g,sign):
    def step(x):
        y=x
        for _ in range(g):
            y=ta(T,y)
        return tuple(a-sign*b for a,b in zip(y,x))
    total=0
    V=U
    for _ in range(len(U)+1):
        if not V:
            return total
        total+=len(V)
        V=basis(step(x) for x in V)
    raise AssertionError('non-nilpotent grading')


def difference(S,T):
    return len(basis(list(S)+list(T))) != len(S) or len(S)!=len(T)


J=((1,1),(0,1))
R=((0,-1,1,0),(1,0,0,1),(0,0,0,-1),(0,0,1,0))
fixtures=[
  (J,[(0,1,(-1,0)),(1,0,(0,2)),(0,0,(0,1)),(0,0,(1,1))],2,1,1),
  (R,[(0,1,(0,0,0,0)),(0,1,(0,0,0,1)),(1,0,(0,0,0,0))],2,2,2),
  (J,[(0,1,(-1,0)),(1,0,(0,2)),(0,0,(0,1))],2,1,0),
]
tests=0
for T,Es,k,g,dim in fixtures:
    for s in range(k):
        U, rounds=solver(T,Es,k,s)
        assert not difference(U,brute_span(T,Es,k,s,12))
        assert period(Es,k,s)==g and len(U)==dim
        assert grade(T,U,g,-1 if g==2 else 1)==(3 if g==2 else dim)
        assert rounds<=k*k*(len(T)+1)+1
        tests+=1
T,Es,k,_,_=fixtures[1]
U,_=solver(T,Es,k,0)
assert difference(U,basis(ta(T,x) for x in U))
assert not difference(U,basis(ta(T,ta(T,x)) for x in U))

rng=Random(101317)
for run in range(18):
    k=2+run%2
    E=[(s,(s+1)%k,(rng.randrange(-2,3),rng.randrange(-2,3))) for s in range(k)]
    e=(rng.randrange(k),rng.randrange(k),(rng.randrange(-2,3),rng.randrange(-2,3)))
    E.append(e)
    U, rounds=solver(J,E,k,0)
    assert not difference(U,brute_span(J,E,k,0,13))
    tests+=1

# Exact closed observation counts for a period-two rotation/Jordan fixture.
def closed_form(k):
    return (k**3-k)//6+k+1

T,Es,k,_,_=fixtures[1]
for n,panels in obs(T,Es,k,0,84):
    target=n%2
    expected=closed_form((n+1)//2)
    assert len(panels[target])==expected and not panels[1-target]

print(f"reverse pair spans versus exact loop enumeration: {tests}")
print("period-two rotation/Jordan: exact cubic law at 85 lengths, T-invariance fails")

"""Exhaustive rank-one/two and full-space checks in total dimension at most three."""
from collections import Counter
from itertools import combinations, product
from math import gcd, prod


def normalize(v):
    g=gcd(*v)
    if not g:return None
    d=tuple(x//g for x in v)
    return d if next(z for z in d if z)>0 else tuple(-z for z in d)


def dot(a,b):return sum(x*y for x,y in zip(a,b))


def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


def posets(k):
    edges=list(combinations(range(k),2))
    for mask in range(1<<len(edges)):
        P={e for j,e in enumerate(edges) if mask>>j&1}
        if all((i,l) in P for i,j in P for k,l in P if j==k):
            yield P


def block(w):
    if w==1:return [(0,),(1,)]
    N=2**w
    return [tuple((2*N*N*j+j*j)**a for a in range(1,w+1)) for j in range(N)]


def alphabet(P,weights):
    T=[block(w) for w in weights]
    return [
       tuple(x*(1+sum(code[j] for j in range(i) if (j,i) in P))
             for i,l in enumerate(code) for x in T[i][l])
       for code in product(*(range(len(v)) for v in T))
    ]


def flats(S,d):
    yield (0,None)
    if d>1:
        directions={normalize(tuple(x-y for x,y in zip(a,b))) for a,b in combinations(S,2)}
        for u in directions:yield (1,u)
        if d==3:
            planes={normalize(cross(u,v)) for u,v in combinations(directions,2)}
            planes.discard(None)
            for u in planes:yield (2,u)
    yield (d,None)


def label(space,x,d):
    r,u=space
    if not r:return x
    if r==d:return ()
    if d==2:return x[0]*u[1]-x[1]*u[0]
    if r==1:return cross(u,x)
    return dot(u,x)


def coord(I,d):
    r=len(I)
    if r in (0,d):return (r,None)
    if r==1:return (1,tuple(int(i in I) for i in range(d)))
    return (r,tuple(int(i not in I) for i in range(d)))


def read_case(P,w):
    d=sum(w)
    S=alphabet(P,w)
    assert len(set(S))==len(S)==2**d
    indices=[range(sum(w[:i]),sum(w[:i+1])) for i in range(len(w))]
    predicted=set()
    for z in product((False,True),repeat=len(w)):
        if all(not z[j] or z[i] for j,i in P):
            predicted.add(coord({p for i in range(len(w)) if z[i] for p in indices[i]},d))
    got=set()
    nf=0
    for V in flats(S,d):
        B=Counter(label(V,x,d) for x in S)
        # Rational-law entropy comparison made into an exact integer identity.
        total=prod(k**k for k in B.values())
        full=2**(V[0]*len(S))
        assert total<=full
        if total==full:got.add(V)
        nf+=1
    assert got==predicted
    return nf,len(got)


def run():
    cases=fl=crit=0
    for k in range(1,4):
        for P in posets(k):
            for w in product(range(1,4),repeat=k):
                if sum(w)>3:continue
                f,c=read_case(P,w)
                cases+=1;fl+=f;crit+=c
    return cases,fl,crit


if __name__=="__main__":
    print("weighted posets / all generated flats / exactly critical flats:",*run())

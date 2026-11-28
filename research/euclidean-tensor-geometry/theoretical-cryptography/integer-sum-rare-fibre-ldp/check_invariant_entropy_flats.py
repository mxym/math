"""Check the invariant entropy density and mixed block projection bounds exactly."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import prod


@lru_cache(None)
def rank(rows):
    if not rows:
        return 0
    a=[list(map(Q,row)) for row in rows]
    r=0
    for i in range(len(a[0])):
        pivot=next((j for j in range(r,len(a)) if a[j][i]),None)
        if pivot is None:
            continue
        a[r],a[pivot]=a[pivot],a[r]
        for j in range(r+1,len(a)):
            ratio=a[j][i]/a[r][i]
            a[j]=[v-ratio*w for v,w in zip(a[j],a[r])]
        r+=1
        if r==len(a):
            break
    return r


def dif(x,y):
    return tuple(a-b for a,b in zip(x,y))


def canonical(D):
    return tuple(sorted({min(a,tuple(-v for v in a)) for a in D if any(a)}))


def flats(S):
    D=canonical(dif(a,b) for a,b in combinations(S,2))
    reps={}
    for j in range(len(S[0])+1):
        for B in combinations(D,j):
            r=rank(B)
            key=tuple(d for d in D if rank(B+(d,))==r)
            reps.setdefault(key,B)
    return tuple(reps.values())


def parts(S,V):
    r=rank(V)
    C=[]
    todo=list(range(len(S)))
    while todo:
        i=todo[0]
        cl=[j for j in todo if rank(V+(dif(S[i],S[j]),))==r]
        C.append(cl)
        todo=[j for j in todo if j not in cl]
    return C


def powers(C,W):
    # exp(n H(X | classes, state)) for equal conditional total count.
    return prod(
        Q(prod(sum(w[i] for i in c)**sum(w[i] for i in c) for c in C),
          prod(t**t for t in w))
        for w in W
    )


def orbit_perm(S, perm, w):
    states=[w]
    cur=tuple(w[j] for j in perm)
    while cur!=w:
        states.append(cur)
        cur=tuple(cur[j] for j in perm)
    # Including one representative per distinct state is already invariant.
    assert len(states)<=len(S)*len(S)
    return tuple(states)


def symmetry_panels():
    cases=0
    configs=[
        (((0,0),(1,0),(0,1)), (1,2,0)),
        (((1,0),(0,1),(-1,0),(0,-1)), (1,2,3,0)),
        (((1,0),(0,1),(-1,0),(0,-1),(0,0)), (1,2,3,0,4)),
    ]
    for S,g in configs:
        fs=flats(S)
        C=[[i for i in range(len(S))]]
        for w in product((1,2,4),repeat=len(S)):
            W=orbit_perm(S,g,w)
            full=powers(C,W)
            for V in fs:
                assert powers(parts(S,V),W)**2 <= full**rank(V)
                cases+=1
    return cases


def product_panels():
    S1=((0,0),(1,0),(0,1))
    S2=((0,),(1,))
    S=tuple(a+b for a in S1 for b in S2)
    F=flats(S)
    cases=0
    for h in ((2,3,4),(1,4,1),(5,2,3)):
        W1=orbit_perm(S1,(1,2,0),h)
        for W2 in (((1,4),),((3,2),(1,4)),((2,4),(4,2))):
            W=[tuple(a*b for a in w for b in u) for w in W1 for u in W2]
            H1=powers([list(range(len(S1)))],W1)
            H2=powers([list(range(len(S2)))],W2)
            # Scale the component conditional entropy exponents to the
            # common total number of source letters across all joint states.
            H1=H1**(sum(W2[0])*len(W2))
            H2=H2**(sum(W1[0])*len(W1))
            for V in F:
                r1=rank(tuple(a[:2] for a in V))
                r2=rank(V)-r1
                H=powers(parts(S,V),W)
                assert H*H <= H1**r1 * H2**(2*r2)
                cases+=1
    return len(F),cases


if __name__ == "__main__":
    print("invariant conditional entropy-density checks:", symmetry_panels())
    print("mixed affine product flats / sequential bounds:", *product_panels())

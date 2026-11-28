#!/usr/bin/env python3
"""Exact finite tests for drifting-tensor-load-rank.md (Python 3 stdlib)."""
from itertools import product
from random import Random

def span(vs):
    s={0}
    for a in vs:s|={x^a for x in s}
    return s

def dim(W):
    assert len(W) and len(W)&(len(W)-1)==0
    return len(W).bit_length()-1

def data(dirs,m):
    E=len(dirs)
    spaces=[span(a for e,L in enumerate(dirs) if J>>e&1 for a in L) for J in range(1<<E)]
    Ds=[tuple(sum(m[e][j] for e in range(E) if J>>e&1)-(dim(W) if j==0 else 0)
              for j in range(3)) for J,W in enumerate(spaces)]
    mask=sum(1<<e for e in range(E) if any(m[e][:2]))
    bestG=max(D for J,D in enumerate(Ds) if J&~mask==0)
    T={J for J,D in enumerate(Ds) if J&~mask==0 and D[:2]==bestG[:2]}
    a=next(iter(T));b=a
    for J in T:
        a&=J;b|=J
    assert a in T and b in T
    for A,B in product(T,repeat=2):
        assert A&B in T and A|B in T and spaces[A&B]==spaces[A]&spaces[B]
    classes={}
    for e in range(E):
        if (b^a)>>e&1:
            key=tuple(J for J in sorted(T) if J>>e&1)
            classes[key]=classes.get(key,0)|(1<<e)
    ordered=sorted(classes,key=lambda J:-len(J))
    blocks=[classes[J] for J in ordered]
    predecessors=[tuple(i for i,L in enumerate(ordered) if i!=j and set(J).issubset(L))
                           for j,J in enumerate(ordered)]
    assert all(i<j for j,L in enumerate(predecessors) for i in L)
    ideals={J for J in range(1<<len(blocks)) if all(not(J>>j&1) or all(J>>i&1 for i in p)
                                             for j,p in enumerate(predecessors))}
    union=lambda J: a|sum(v for i,v in enumerate(blocks) if J>>i&1)
    assert {union(J) for J in ideals}==T
    offset=[]
    complements=[]
    x=a
    for v in blocks:
        y=x|v
        rank=dim(spaces[y])-dim(spaces[x])
        offset.append(Ds[y][2]-Ds[x][2])
        assert Ds[y][:2]==Ds[x][:2] and rank>0
        pool=spaces[x].copy()
        lifted=[]
        for r,L in enumerate(dirs):
            if v>>r&1:
                for x0 in L:
                    if x0 not in pool:
                        lifted.append(x0)
                        pool|={z^x0 for z in pool}
        assert len(lifted)==rank and pool==spaces[y]
        complements.append(lifted)
        x=y
    bottom_basis=[]
    z={0}
    for v in sorted(spaces[a]):
        if v not in z:
            bottom_basis.append(v)
            z|={x^v for x in z}
    full=bottom_basis+[v for L in complements for v in L]
    coeff={0:0}
    for i,v in enumerate(full):coeff.update({a^v:b|(1<<i) for a,b in list(coeff.items())})
    layer_mask=[]
    i=len(bottom_basis)
    for L in complements:
        layer_mask.append(((1<<len(L))-1)<<i)
        i+=len(L)
    targets={}
    for e,L in enumerate(dirs):
        if mask>>e&1 or not all(v in spaces[b] for v in L):continue
        support=set(i for i,M0 in enumerate(layer_mask) if any(coeff[v]&M0 for v in L))
        J0=support|{i for j in support for i in predecessors[j]}
        J=sum(1<<i for i in J0)
        minimum=(1<<len(blocks))-1
        for K in ideals:
            if all(v in spaces[union(K)] for v in L):
                minimum&=K
        assert J==minimum
        targets[e]=J
    shift=max(sum(l for j,l in enumerate(offset) if J>>j&1)
                +sum(m[e][2] for e,K in targets.items() if K&~J==0) for J in ideals)
    best_all=max(Ds)
    assert best_all[:2]==Ds[a][:2] and best_all[2]-Ds[a][2]==shift
    return a,b,offset,targets,shift,predecessors

def deterministic():
    rng=Random(271983)
    checked=0
    size=0
    for _ in range(1600):
        E=1+rng.randrange(8)
        dirs=[tuple(rng.choices(range(1,16),k=1+rng.randrange(3))) for e in range(E)]
        loads=[]
        for e in range(E):
            a=rng.randrange(4)
            b=rng.randrange(-4 if a else 0,4)
            c=rng.randrange(-6 if a or b else 0,7)
            loads.append((a,b,c))
        a,b,l,T,k,P=data(dirs,loads)
        checked+=1
        size+=len(l)
    return checked,size

def explicit():
    # n=t^2, s_n=t. All rank logic below is exactly lexicographic.
    dirs=[(1,),(2,),(3,),(4,),(6,),(8,),(1,),(2,),(6,),(8,)]
    sizes=[(1,1,0),(1,-1,0),(0,1,0),(1,-1,-1),(0,1,0),(1,-1,0),
           (0,0,1),(0,0,2),(0,0,1),(0,0,3)]
    a,b,l,T,kap,P=data(dirs,sizes)
    assert a==1 and b==31 and l==[0,-1] and T=={6:0,7:1,8:3} and kap==3 and P==[(),(0,)]
    outcomes=[dim(span((0,0,u,v,w))) for u,v,w in product(range(2),range(2),range(4))]
    assert min(5-r-kap for r in outcomes)>=0 and sum(r==2 for r in outcomes)==6
    return len(outcomes)

if __name__=='__main__':
    print("PASS lexicographic rank and gap fixtures:",deterministic())
    print("PASS exact conditional finite rank outcomes:",explicit())

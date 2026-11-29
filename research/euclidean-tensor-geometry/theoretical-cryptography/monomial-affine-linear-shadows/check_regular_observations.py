#!/usr/bin/env python3
"""Finite exact checks of the fixed positive lift and eventual modular span."""
from collections import deque
from itertools import product
from random import Random

def mv(A,v):return tuple(sum(x*y for x,y in zip(row,v)) for row in A)
def rows(n,definitions):
    out=[]
    for changes in definitions:
        r=[0]*n
        for j,a in changes:r[j]=a
        out.append(tuple(r))
    return tuple(out)
def lift(C):
    plus=tuple(tuple(1+max(0,x) for x in row) for row in C)
    minus=tuple(tuple(1+max(0,-x) for x in row) for row in C)
    return tuple(a+b for a,b in zip(plus,minus))+tuple(b+a for a,b in zip(plus,minus))

def bit_lifts():
    v=(1,1,1,1,0,0,1)
    matrices={}
    cs={}
    for b in range(2):
        u=[(0,1),(1,1),(6,b)]
        y=[(2,1),(3,1),(6,b)]
        cs[("U",b)]=rows(7,[u,u,[(2,1)],[(3,1)],u+[(2,-1)],[(5,1),(6,1)],[(6,1)]])
        cs[("V",b)]=rows(7,[[(0,1)],[(1,1)],y,y,[(0,1)]+[(j,-a) for j,a in y],[(5,1),(6,1)],[(6,1)]])
    for a,C in cs.items():
        B=lift(C)
        assert {x for row in B for x in row}=={1,2}
        matrices[a]=B
    e=tuple(1+x for x in v)+(1,)*7
    assert set(e)=={1,2}
    all_words=[(e,v,"","")]
    nwords=neq=0
    for length in range(7):
        nxt=[]
        for e0,v0,U,V in all_words:
            assert tuple(a-b for a,b in zip(e0[:7],e0[7:]))==v0
            assert v0==(int("1"+U,2),int("1"+U,2),int("1"+V,2),int("1"+V,2),
                        int("1"+U,2)-int("1"+V,2),length,1)
            assert (e0[4]==e0[11])==(U==V)
            neq+=U==V
            nwords+=1
            if length<6:
                for (k,b),B in matrices.items():
                    nxt.append((mv(B,e0),mv(cs[(k,b)],v0),
                                U+(str(b) if k=="U" else ""),
                                V+(str(b) if k=="V" else "")))
        all_words=nxt
    tile_lists=[
       (("00","0"),("0","00")),
       (("10","0"),("1","00")),
       (("001","01"),("1","11"),("0","1")),
       (("01","01"),("00","0"),("1","011")),
       (("0","1"),),
    ]
    tiles_checked=tile_eq=0
    for tiles in tile_lists:
        for length in range(1,6):
            for config in product(tiles,repeat=length):
                U="".join(u for u,v in config);V="".join(v for u,v in config)
                all_letters=[(k,int(b)) for (u,v) in config
                             for k,s in [("U",u),("V",v)] for b in s]
                # Use the actual positive 14-by-14 matrices and
                # check only their exponent differences, no large powers.
                v0=e
                for a in all_letters:v0=mv(matrices[a],v0)
                assert v0[5]-v0[12]==len(all_letters)
                same=v0[4]==v0[11]
                assert same==(U==V)
                tiles_checked+=1;tile_eq+=same
    return nwords,neq,tiles_checked,tile_eq

def mod_add(a,b,m):return tuple((x+y)%m for x,y in zip(a,b))
def span(vectors,D,m):
    s={(0,)*D}
    for v in vectors:
        if v in s:continue
        reps=[tuple((k*x)%m for x in v) for k in range(m)]
        s={mod_add(x,y,m) for x in s for y in reps}
    return s

def modular_tails():
    rng=Random(201)
    panels=steps=ess=n_flip=targets=0
    for t in range(100):
        states=1+t%2
        D=2*states
        m=2+(t//2)%5
        def emb(i,z):
            v=[0]*D
            v[2*i:2*i+2]=[z,1]
            return tuple(v)
        truth=[rng.randrange(2) for _ in range(states)]
        succ=[[rng.randrange(states) for j in range(states)] for a in range(2)]
        param=[(rng.randrange(m),rng.randrange(m)) for a in range(2)]
        a0=rng.randrange(m)
        b=emb(0,a0)
        def trans(a,z):
            i,x=z
            A,C=param[a]
            return succ[a][i],(A*x+C)%m
        def lift(a,v):
            A,C=param[a]
            r=[0]*D
            for j in range(states):
                i=succ[a][j]
                x,h=v[2*j:2*j+2]
                r[2*i]=(r[2*i]+A*x+C*h)%m
                r[2*i+1]=(r[2*i+1]+h)%m
            return tuple(r)
        seen={(0,a0)}
        Q=deque(seen)
        while Q:
            z=Q.popleft()
            for a in range(2):
                v=trans(a,z)
                if v not in seen:seen.add(v);Q.append(v)
        S=seen
        H=span([emb(*x) for x in S],D,m)
        n=0
        target=rng.randrange(m)
        def passes(H):
            return all(not(sum(v[2*j]-target*v[2*j+1]
                         for j in range(states) if truth[j])%m) for v in H)
        first=passes(H)
        while True:
            assert H==span([emb(*x) for x in S],D,m)
            assert passes(H)==all(x==target for j,x in S if truth[j])
            ess+=len(S);targets+=len(H);steps+=1
            Sn={trans(a,z) for z in S for a in range(2)}
            Hn=span([lift(a,z) for z in H for a in range(2)],D,m)
            assert Sn<=S and Hn<=H
            if Sn==S:
                assert Hn==H
                break
            n+=1;S=Sn;H=Hn
        n_flip+=not first and passes(H)
        panels+=1
    return panels,steps,ess,targets,n_flip

if __name__=="__main__":
    print("Formal bit words / stream equalities / accepted tile sequences / tile equalities:",*bit_lifts())
    print("Modular filters / tail stages / reached states / module elements / eventual-only:",*modular_tails())

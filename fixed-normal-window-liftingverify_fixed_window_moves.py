#!/usr/bin/env python3
"""Exact allowed integer generators and torsion-preserving inset lifts."""
from fractions import Fraction
from itertools import product
from random import Random

SHAPES = (
    {(1,0):1, (0,0):-2},
    {(0,1):1, (0,0):-2},
    {(1,0):1, (0,1):-1},
)

def shifted(pattern, site):
    x,y=site
    return {(x+u,y+v):c for (u,v),c in pattern.items()}

def fit_moves(W, scale):
    moves=set()
    for pattern in SHAPES:
        i,j=next(iter(pattern))
        for x,y in W:
            move=shifted(pattern, (x-i,y-j))
            if move.keys() <= W:
                moves.add(tuple(sorted((v,scale*c) for v,c in move.items())))
    return moves

def check(W, scale, rng):
    moves=fit_moves(W,scale)
    root=min(W, key=lambda v:(sum(v),v[0]))
    seq=sorted(W, key=lambda v:(sum(v),v[0]),reverse=True)
    parents={}
    for p in seq[:-1]:
        x,y=p
        q=next(v for v in ((x-1,y),(x,y-1),(x-1,y+1))
               if v in W and (sum(v),v[0]) < (sum(p),p[0]))
        m=2 if sum(p)==sum(q)+1 else 1
        move=tuple(sorted(((p,scale),(q,-scale*m))))
        assert move in moves
        parents[p]=(q,m)

    values={p:2**(sum(p)-sum(root)) for p in W}
    eval_w=lambda a:sum(a[p]*values[p] for p in W)
    assert all(sum(values[p]*c for p,c in move)==0 for move in moves)
    a={p:scale*rng.randint(-18,18) for p in W}
    a[root]-=eval_w(a)
    assert not eval_w(a)
    # Integer triangular elimination; it would detect the wrong lattice
    # scaling, not just a rank problem over the rationals.
    a2=a.copy()
    for p in seq[:-1]:
        q,m=parents[p]
        assert a2[p]%scale==0
        t=a2[p]//scale
        a2[p]-=scale*t
        a2[q]+=scale*m*t
    assert not any(a2.values())

    # Build an inland point with a representative well outside the box.
    margin=4*scale
    anchor={p:2*margin for p in W}
    c=[]
    for move in moves:
        k=rng.randint(-100,100)
        for p,v in move:
            anchor[p]-=k*v
        c.append(k+Fraction(rng.randint(-2,2),5))
    H=4*margin
    real={p:Fraction(anchor[p]) for p in W}
    out=anchor.copy()
    for move,t in zip(moves,c):
        for p,v in move:
            real[p]+=t*v
            out[p]+=round(t)*v
    for p in W:
        assert margin<=real[p]<=H-margin
        assert abs(real[p]-out[p])<=margin
        assert 0<=out[p]<=H and (out[p]-anchor[p])%scale==0
        assert sum(abs(dict(M).get(p,0)) for M in moves)<=2*margin
    assert eval_w(out)==eval_w(real)==eval_w(anchor)

def main():
    rng=Random(165)
    normal=0
    cases=0
    # Six fixed normals, independent lo/hi offsets (including negatives).
    for i,j,dx,dy,l,h in product(range(-1,2),range(-1,2),range(3),range(3),range(-3,4),range(3)):
        W={(u,v) for u in range(i,i+dx+1) for v in range(j,j+dy+1) if l<=u+v<=l+h}
        if not W:continue
        normal+=1
        for scale in (1,2):
            check(W,scale,rng)
            cases+=1
    W={(0,1),(1,0)}
    assert len(fit_moves(W,1))==1
    for pattern in SHAPES[:2]:
        assert not any(shifted(pattern,(x,y)).keys()<=W for x,y in W)
    print(normal,"fixed-normal windows;",cases,"integer-lattice and exact coset lifts; indispensable diagonal move PASS")

if __name__=="__main__":main()

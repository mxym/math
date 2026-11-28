#!/usr/bin/env python3
"""Validate nonnegative paired shear and length profiles by forward matrices."""
from itertools import product

def mv(T,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in T)

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))

def matrix(dim,pairs):
    return tuple(tuple(int(i==j or (i,j) in pairs) for j in range(dim))
                 for i in range(dim))

def observe(T,w):
    v=(0,)*len(T)
    for d in reversed(w):
        v=add(mv(T,v),d)
    return v

def check_gate(start,x,y0,y1,y2,y3,z):
    # Record the y-occurrence equalities in ordinary coordinates.
    T=matrix(5,[(0,1)])
    w=[(0,0,0,0,0)]*start
    w += [(0,1,-1,-1,-1)]*y0
    w += [(0,0,0,0,0)]*x
    w += [(0,-1,1,0,0)]*y1
    w += [(0,-1,0,1,0)]*y2
    w += [(0,1,0,0,1)]*y3
    w += [(1,0,0,0,0)]*z
    left=observe(T,[tuple(max(v,0) for v in d) for d in w])
    right=observe(T,[tuple(max(-v,0) for v in d) for d in w])
    expected=y0==y1==y2==y3 and z==x*y0
    assert (left==right)==expected
    return int(expected)

def group(v,w):
    a,b,n=v
    c,d,m=w
    return a+c+n*d,b+d,n+m

def main():
    tests=success=0
    for start in (0,1,4):
        for x,y0,y1,y2,y3 in product(range(4),repeat=5):
            for z in range(10):
                success+=check_gate(start,x,y0,y1,y2,y3,z)
                tests+=1
    # Translation tested by an identity in the integer Heisenberg group
    # after removing elapsed time with inverse-clock transitions.
    hs=0
    for n in range(7):
        for w in product(((0,0),(1,-1),(-1,2)),repeat=n):
            g=(0,0,0)
            for d in w:
                g=group(g,d+(1,))
            target=observe(((1,1),(0,1)),w)
            assert g==target+(n,)
            assert group(g,(0,0,-n))==target+(0,)
            hs+=1
    lengths=0
    for n in range(11):
        for z in range(102):
            if check_gate(1+n,n,n,n,n,n,z):
                assert 1+6*n+z==1+6*n+n*n
                lengths+=1
    print("shear gate cases / accepting / integral group / length panels:",
          tests,success,hs,lengths)

if __name__=="__main__":
    main()

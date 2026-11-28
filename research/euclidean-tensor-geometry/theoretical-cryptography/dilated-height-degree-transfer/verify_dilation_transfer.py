#!/usr/bin/env python3
"""Finite exact checks of the separated-height transfer."""
from itertools import product

def h(a):
    return max(map(abs,a),default=0)

def deg(a):
    return max((i for i,v in enumerate(a) if v),default=-1)

def multiply(a,b):
    u=[0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):
            u[i+j]+=v*w
    return tuple(u)

def divides_monic(c,a):
    a=list(a)
    d=len(c)-1
    for i in range(len(a)-1,d-1,-1):
        v=a[i]
        for j,w in enumerate(c):
            a[i-d+j]-=v*w
    return not any(a[:d])

def add_blocks(cols,m,n):
    r=len(cols)-1
    if r<0:
        return (0,)
    a=[0]*(m*n+r+1)
    for s,col in enumerate(cols):
        for j,v in enumerate(col):
            a[m*j+s]=v
    return tuple(a)

def whole_column_minimum(c,limit):
    for n in range(limit+1):
        bset={b for b in product((-1,0,1),repeat=n+1)
              if b[-1] and divides_monic(c,b)}
        if bset:
            return n,bset
    raise AssertionError("fixture has no column witness")

checked=shortest=0
for c,expected in [((0,1),1),((-1,1),1),((1,1),1),
                    ((1,-2,1),3),((-1,3,-3,1),6)]:
    n,bset=whole_column_minimum(c,6)
    assert n==expected
    for q,cap,r in [((3,-10,3),7,1),((2,-3,-2),3,0)]:
        short={x for x in product((-1,0,1),repeat=r+1)
               if x[-1] and h(multiply(q,x))<=cap}
        assert short==({(1,1),(-1,-1)} if r else {(1,),(-1,)})
        for m in (4,5,7):
            # A nonzero column requires degree >= n; below the stated
            # boundary the only available columns are s < r.
            options=tuple(bset)+((0,)*(n+1),)
            for cols in product(options,repeat=r):
                a=add_blocks(cols,m,n)
                if deg(a)>=0:
                    assert h(multiply(q,a))>cap
            actual=set()
            for cols in product(options,repeat=r+1):
                a=add_blocks(cols,m,n)
                if deg(a)>=0 and h(multiply(q,a))<=cap:
                    assert deg(a)==m*n+r
                    actual.add(a)
            expected_rows={tuple(x for x in multiply(
                (1,1) if r else (1,),add_blocks([b],m,n))) for b in bset}
            assert actual==expected_rows
            shortest+=len(actual)
            checked+=1
print(f"PASS transfer: {checked} exact degree fixtures, {shortest} shortest "
      "witnesses; includes a monomial and a skew certificate")

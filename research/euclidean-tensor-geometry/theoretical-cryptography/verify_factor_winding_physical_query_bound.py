#!/usr/bin/env python3
"""Replay exact one-wire circuits, Fourier support, and the adaptive witness."""
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O")


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def neg(a):
    return tuple(-x for x in a)


def rot(a,j):
    out=[0]*4
    for i,x in enumerate(a):
        k=(i+j)%8
        out[k%4]+=x if k<4 else -x
    return tuple(out)


def norm(a):
    # a has just two possible patterns here, but use all four
    ans=(0,0,0,0)
    for j,x in enumerate(a):
        y=rot(a,-j)
        ans=add(ans,tuple(v*x for v in y))
    return ans


def wire(s,w1,w2,r1,r2,source,eps):
    # Both H were multiplied by sqrt(2), so divide output by 4.
    a,b=(1,0,0,0),rot((1,0,0,0),4*w1)
    b=rot(b,2*r1+source)
    if not s:
        a,b=b,a
    b=rot(b,2*r2+source)
    if not s:
        a,b=b,a
    else:
        b=rot(b,-2)
    b=rot(b,4*(eps==-1))
    a,b=add(a,b),rot(add(a,neg(b)),4*w2)
    p,q=norm(a),norm(b)
    d=add(p,neg(q))
    assert p[1:]==q[1:]==(0,0,0) and p[0]+q[0]==4
    assert d[1:]==(0,0,0) and d[0]%4==0
    return d[0]//4


def cosine(n):
    return (1,0,-1,0)[n%4]


base=list(product(range(4),repeat=2))
count=0
for s,w1,w2,eps,(r1,r2) in product((0,1),(0,1),(0,1),(1,-1),base):
    alpha=2*s-1
    assert wire(s,w1,w2,r1,r2,0,eps)==eps*(-1)**w1*cosine(r1+alpha*r2-s)
    assert wire(s,w1,w2,r1,r2,1,eps)==eps*(-1)**w1*cosine(r1+alpha*r2)
    count+=2
    assert wire(s,0,0,0,0,1,eps)==eps

four=[(1,0),(0,1),(-1,0),(0,-1)]
for s,eps,d1,d2,(k,l) in product((0,1),(1,-1),(0,1),(0,1),base):
    a,b=0,0
    for w1,w2,(r1,r2) in product((0,1),(0,1),base):
        z=wire(s,w1,w2,r1,r2,0,eps)*(-1)**(w1*d1+w2*d2)
        x,y=four[(-k*r1-l*r2)%4]
        a+=z*x
        b+=z*y
    target=(0,0)
    if (d1,d2)==(1,0) and k in (1,3) and l==k*(2*s-1)%4:
        x,y=four[(-k*s)%4]
        target=(eps*32*x,eps*32*y)
    assert (a,b)==target
    count+=1

for m in range(1,4):
    words=list(product((0,1),repeat=m))
    n_queries=0
    for r in product(base,repeat=m):
        observed=set()
        for s in words:
            if all(cosine(a+(2*t-1)*b-t) for (a,b),t in zip(r,s)):
                observed.add(s)
        assert observed=={tuple((a+b)%2 for a,b in r)}
        n_queries+=1
    for l in product(base,repeat=m):
        observed=set()
        for s in words:
            if all(k in (1,3) and z==k*(2*t-1)%4 for (k,z),t in zip(l,s)):
                observed.add(s)
        assert len(observed)==int(all(k in (1,3) and z in (1,3) for k,z in l))
        n_queries+=1
    for s in words:
        assert all(cosine(t+0-t)==1 for t in s)
    print(m,n_queries,"mixed support checks")
print(count,"exact quantum and DFT checks; all PASS")

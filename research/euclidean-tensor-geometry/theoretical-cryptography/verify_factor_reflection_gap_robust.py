#!/usr/bin/env python3
"""Exact tests for finite interval residuals in two-reflection spectra."""
from fractions import Fraction as F
from random import Random
if not __debug__:
    raise RuntimeError("Run without -O")
R=Random(99121)

def n2(x):return sum(v*v for v in x)
def apply(d,e,v):
    n=len(v)
    return [d[i]*v[i]+e[i-1]*v[i-1]+e[i]*v[(i+1)%n] for i in range(n)]

windows=0
cutoffs=0
for k in range(90):
    L=R.randint(8,38);n=R.randint(2*L+1,3*L+11)
    v=[F(R.choice((-4,-2,-1,1,2,4))) for _ in range(n)]
    e=[F(R.randint(-5,5),5) for _ in range(n)]
    t=F(R.randint(3,9),16)
    d=[t-(e[i-1]*v[i-1]+e[i]*v[(i+1)%n])/v[i] for i in range(n)]
    assert apply(d,e,v)==[t*x for x in v]
    tent=[min(i+1,L-i) for i in range(L)]+[0]*(n-L)
    a=n2(tent);b=n2([tent[(j+1)%n]-tent[j] for j in range(n)])
    assert a>=F(L**3,64) and b<=L+1
    lhs=0;tot=0;some=False
    for start in range(n):
        w=[tent[(j-start)%n]*x for j,x in enumerate(v)]
        w2=n2(w);tot+=w2
        z=[x-t*y for x,y in zip(apply(d,e,w),w)]
        rr=n2(z);lhs+=rr
        if rr<=F(23**2,L**2)*w2:some=True
        cols=[(start+j)%n for j in range(L)]
        rows=[(start+j)%n for j in range(-1,L+1)]
        assert not any(z[j] for j in range(n) if j not in rows)
        # Independent direct restricted rectangular product.
        out=[sum((d[r]-t if c==r else
                  e[r] if c==(r+1)%n else
                  e[c] if r==(c+1)%n else 0)*w[c] for c in cols) for r in rows]
        assert out==[z[r] for r in rows]
        assert n2(out)==rr
        windows+=1
    assert tot==a*n2(v)
    assert lhs<=4*b*n2(v)
    assert some
    cutoffs+=1

sharp=0
for L in (1,2,3,4,5,8,13,21,32,47):
    N=4*L+4
    d=[F(1,4)]*N;e=[F(1,8)]*N
    x=[1,0,-1,0]*(N//4)
    assert apply(d,e,x)==[F(y,4) for y in x]
    for k in range(15):
        s=R.randrange(N)
        a=[0]*N
        for i in range(L):a[(s+i)%N]=R.randint(-10,10)
        r=[x-F(y,4) for x,y in zip(apply(d,e,a),a)]
        assert n2(r)>=F(n2(a),64*(L+1)**2)
        sharp+=1

def gram(a):
    return [[sum(row[i]*row[j] for row in a) for j in range(2)] for i in range(2)]
H=[[1,1],[1,-1]];rev=[[-1,1],[1,1]]
assert gram([[H[i][j]+H[i][j] for j in range(2)] for i in range(2)])==[[8,0],[0,8]]
assert gram([[H[i][j]+rev[i][j] for j in range(2)] for i in range(2)])==[[4,0],[0,4]]

print("PASS",cutoffs,"rational eigenvector cutoffs;",windows,
      "full-row rectangular matches;",sharp,"interval lower bounds; both hardness blocks")

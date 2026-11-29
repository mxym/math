#!/usr/bin/env python3
"""Exact finite checks for the digit-Fourier and weighted-derivative identities."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from random import Random

if not __debug__:
    raise RuntimeError("Run with normal Python, not -O")
rnd=Random(998807)

def valuation(x,p,a):
    for v in range(a):
        if x%p:
            return v
        x//=p
    return a

def row_kernel(gs,p,a,n):
    q=p**a
    rows=[(tuple(g),tuple(int(i==j) for j in range(len(gs)))) for i,g in enumerate(gs)]
    pivots=[]
    while True:
        nz=[(valuation(g[i],p,a),i,j) for j,(g,_) in enumerate(rows)
            for i in range(n) if g[i]%q]
        if not nz:
            return pivots
        v,i,j=min(nz)
        g,t=rows.pop(j)
        scalar=pow(g[i]//p**v,-1,q)
        g,t=tuple(x*scalar%q for x in g),tuple(x*scalar%q for x in t)
        assert g[i]==p**v
        pivots.append((i,v,g,t))
        rows=[(tuple((x-(h[i]//p**v)*y)%q for x,y in zip(h,g)),
               tuple((x-(h[i]//p**v)*y)%q for x,y in zip(u,t))) for h,u in rows]

def subgroup(gs,q,n):
    return {tuple(sum(t*g[i] for t,g in zip(w,gs))%q for i in range(n))
            for w in product(range(q),repeat=len(gs))}

def digit_sum(p, k, ss):
    N=p**k
    h=[1]+[0]*N
    for s in ss:
        coeff=[comb(s,d)%p if d<=s else 0 for d in range(N+1)]
        h=[sum(h[d-j]*coeff[j] for j in range(d+1))%p for d in range(N+1)]
    return h[N]

def euler_digit_lift(y,p,B):
    q=p**B
    return sum(c*(1-pow(y-c,(p-1)*p**(B-1),q)) for c in range(p))%q

def decode_blocks(p,a,c,pivots,high,use_digits):
    q=p**a
    def val(sumands,k):
        return (euler_digit_lift(digit_sum(p,k,sumands),p,a+1)
                if use_digits else sum(sumands)//p**k%p)
    def reduce_sum(ss,power):
        return sum(p**k*val(ss,k) for k in range(power))
    vs=[a]*len(c)
    for i,v,g,t in pivots:
        vs[i]=v
    x=list(c)
    ts={}
    for v in range(a):
        group=[(i,g) for i,w,g,_ in pivots if w==v]
        mod=p**(a-v)
        # Build and invert the entire same-valuation unit lower triangular block.
        mat=[[g[i]//p**v for j,g in group] for i,_ in group]
        for j,row in enumerate(mat):
            assert row[j]==1 and all(x==0 for x in row[j+1:])
        inv=[]
        for j,row in enumerate(mat):
            inv.append([(int(j==k)-sum(row[l]*inv[l][k] for l in range(j)))%mod
                        for k in range(len(group))])
        R=[]
        for i,g in group:
            sums=[c[i]]+[g0[i]*t0 for (i0,v0,g0,_),t0 in ts.items() if v0<v]
            R.append(reduce_sum(sums,a))
        rhs=[(high[i]-R[j]//p**v)%mod for j,(i,g) in enumerate(group)]
        for j,(i,g) in enumerate(group):
            t0=reduce_sum([u*v1 for u,v1 in zip(inv[j],rhs)],a-v)
            row=next(row for row in pivots if row[0]==i)
            ts[row]=t0
            x[i]=(R[j]%p**v)+p**v*high[i]
    for i in range(len(c)):
        if vs[i]==a:
            x[i]=reduce_sum([c[i]]+[g[i]*t0 for (j,v,g,_),t0 in ts.items()],a)
    return tuple(x),tuple(ts[row] for row in pivots)

groups=support_words=flat_terms=0
for p,a in [(2,1),(2,2),(2,3),(3,1),(3,2),(5,1)]:
    q=p**a
    for k in range(12):
        n=3
        if k==0 and a>=2:
            gs=[(1,1,0),(0,p,p)]
        elif k==1:
            gs=[]
        else:
            gs=[tuple((p**rnd.randrange(a))*rnd.randrange(q)%q for _ in range(n))
                for _ in range(2)]
        c=tuple(rnd.randrange(q) for _ in range(n))
        pivs=row_kernel(gs,p,a,n)
        assert [v for i,v,g,t in pivs]==sorted(v for i,v,g,t in pivs)
        A=subgroup(gs,q,n)
        for i,v,g,t in pivs:
            assert tuple(sum(x*y[j] for x,y in zip(t,gs))%q for j in range(n))==g
        vs=[a]*n
        for i,v,g,t in pivs:
            vs[i]=v
        coset=set()
        for high in product(*(range(p**(a-v)) for v in vs)):
            x,t=decode_blocks(p,a,c,pivs,high,True)
            assert (x,t)==decode_blocks(p,a,c,pivs,high,False)
            assert x==tuple((c[i]+sum(t0*g[i] for (j,v,g,_),t0 in zip(pivs,t)))%q
                            for i in range(n))
            assert tuple(xx//p**v for xx,v in zip(x,vs))==high
            assert x not in coset
            coset.add(x)
            support_words+=1
        assert coset=={tuple((x+y)%q for x,y in zip(c,w)) for w in A}
        assert len(A)*prod(p**v for v in vs)==q**n

        q2=2*q
        def old_phase(x):
            return (2*x[0]*x[1]+x[2]*x[2]-x[1])%q2
        # Direct partial Fourier: histogram exponents per output word.
        # One original word per fixed high tuple, regardless of all low labels.
        hist=defaultdict(list)
        for x in coset:
            hi=tuple(xx//p**v for xx,v in zip(x,vs))
            lo=tuple(xx%p**v for xx,v in zip(x,vs))
            for y in product(*(range(p**v) for v in vs)):
                e=(old_phase(x)+sum((q2//p**v)*l*y0 for l,y0,v in zip(lo,y,vs)))%q2
                hist[hi,y].append(e)
        assert len(hist)==q**n
        for (hi,y),terms in hist.items():
            xx,_=decode_blocks(p,a,c,pivs,hi,False)
            rhs=(old_phase(xx)+sum((q2//p**v)*(x%p**v)*y0 for x,y0,v in zip(xx,y,vs)))%q2
            assert terms==[rhs]
            flat_terms+=1
        groups+=1

# Lucas' coefficient extraction plus exact Euler lift over several nontrivial rings.
digit_checks=euler_checks=0
for p in (2,3,5):
    for B in (1,2,3):
        q=p**B
        for y in range(-q,2*q):
            assert euler_digit_lift(y,p,B)==y%p
            euler_checks+=1
        for k in range(3):
            for _ in range(12):
                ss=[rnd.randrange(q*q) for _ in range(15)]
                assert digit_sum(p,k,ss)==sum(ss)//p**k%p
                digit_checks+=1

# Check modular derivative ordinary-shift degree drop and p-divisible wrap.
def peval(terms,x):
    return sum(c*prod(a**e for a,e in zip(x,ex)) for ex,c in terms.items())
def shift_poly(terms,z):
    out=defaultdict(int)
    for ex,c in terms.items():
        for powers in product(*(range(e+1) for e in ex)):
            out[powers]+=c*prod(comb(a,b)*h**(a-b) for a,b,h in zip(ex,powers,z))
    return out

wraps=degree_drops=0
for m,p,a in [(2,2,1),(3,3,1),(4,2,2),(6,2,1),(8,2,3),(9,3,2),(12,2,2),(15,3,1)]:
    for _ in range(12):
        terms={ex:rnd.randrange(m) for ex in product(range(4),repeat=3) if sum(ex)<=3}
        u=[rnd.randrange(p) for _ in range(3)]
        v=[rnd.randrange(p) for _ in range(3)]
        A,B=shift_poly(terms,u),shift_poly(terms,v)
        assert all(A[e]==B[e] for e in A if sum(e)==3)
        degree_drops+=1
        for x in product(range(p),repeat=3):
            cyclic=peval(terms,[(t+h)%p for t,h in zip(x,u)])-peval(terms,[(t+h)%p for t,h in zip(x,v)])
            ordinary=peval(A,x)-peval(B,x)
            assert (cyclic-ordinary)%p==0
            wraps+=1

# Exact TV in the scalar convolution used in domain enlargement.
tv_checks=0
for p in [3,5,7,11,13]:
    for r in range(2,p):
        base=[F(sum(j%r==i for j in range(p)),p) for i in range(r)]
        h=[F(1)]+[F(0)]*(r-1)
        for s in range(1,8):
            h=[sum(h[j]*base[(i-j)%r] for j in range(r)) for i in range(r)]
            assert sum(h)==1
            assert sum(abs(t-F(1,r)) for t in h)/2 <= F(r-1,2**(s+1))
            tv_checks+=1

# Real dyadic instances of smoothing inequality (2) with arbitrary signed unary factors.
smooth=0
for _ in range(60):
    n=4
    N=1<<n
    f=[]
    edges=[(i,j) for i in range(n) for j in range(i) if rnd.randrange(2)]
    u=[[F(rnd.randrange(-4,5),4) for _ in range(2)] for _ in range(n)]
    for x in range(N):
        bits=[(x>>i)&1 for i in range(n)]
        f.append((-1)**sum(bits[i]*bits[j] for i,j in edges)*prod(u[i][b] for i,b in enumerate(bits)))
    w=[rnd.randrange(1,9) for _ in range(N)]
    Px=[F(x,sum(w)) for x in w]
    w=[rnd.randrange(1,9) for _ in range(N)]
    PL=[F(x,sum(w)) for x in w]
    bias=max(abs(sum(PL[x]*(-1)**((x&y).bit_count()) for x in range(N)))
             for y in range(1,N))
    eta=max(abs(sum((Px[x]-F(1,N))*f[x^a]*f[x^b] for x in range(N)))
            for a in range(N) for b in range(N))
    E=sum(Px[x]*PL[y]*f[x^y] for x in range(N) for y in range(N))
    assert (E-sum(f)/N)**2<=bias*bias+4*eta
    smooth+=1

# Nonfree ququart digit-gauge cube: third derivative at 0 is exponent -2 mod 4.
cube=sum((-1)**(3-i-j-k)*k*(i^j) for i,j,k in product((0,1),repeat=3))
assert cube==-2
print("PASS digit supports",groups,support_words,flat_terms,digit_checks,euler_checks)
print("PASS derivatives, increased alphabets, smoothing",degree_drops,wraps,tv_checks,smooth)
print("PASS nonfree ququart third difference",cube)

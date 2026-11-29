#!/usr/bin/env python3
"""Exact consistency checks for the long-cat transition estimator."""
from fractions import Fraction as Q
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

ONE, ZERO = (Q(1), Q(0)), (Q(0), Q(0))


def cadd(z, w):
    return (z[0]+w[0], z[1]+w[1])


def cscale(z, f):
    return (z[0]*f, z[1]*f)


def cphase(z, i):
    x, y = z
    return ((x,y),(-y,x),(-x,-y),(y,-x))[i % 4]


def abs2(z):
    return z[0]**2 + z[1]**2


def add_at(v, y, z):
    v[y] = cadd(v.get(y, ZERO), z)


def majorana(a, x):
    j, r = divmod(a, 2)
    bit = (x >> j) & 1
    jw = (x & ((1 << j)-1)).bit_count() % 2
    return x ^ (1 << j), 2*jw + r*(1+2*bit)


def pair(a, c, x):
    y, p = majorana(c, x)
    z, q = majorana(a, y)
    return z, p+q


def spin(v, a, c, t, s):
    out = {}
    for x, z in v.items():
        y, phase = pair(a, c, x)
        add_at(out, x, cscale(z, t))
        add_at(out, y, cscale(cphase(z, phase), s))
    return {x:z for x,z in out.items() if z != ZERO}



from math import comb, factorial
from collections import Counter
from itertools import permutations

rng=Random(30591)
checks=0
for k in range(1,7):
    ss=list(product((-1,1),repeat=k))
    ps=[Q(rng.randrange(1,9),10) for _ in range(k)]
    for tr in range(18):
        A=[[Q(rng.randrange(-10,11),10*k) for _ in range(k)] for _ in range(k)]
        W=[[abs(x) for x in row] for row in A]
        assert all(sum(row)<=1 for row in W)
        assert all(sum(row[j] for row in W)<=1 for j in range(k))
        norm2=sum(x*x for row in A for x in row)
        mu=k-norm2
        debt=k-sum(sum(row)**2 for row in W)
        cs=[4*sum(w[j]*(sum(w)-w[j]) for w in W) for j in range(k)]
        assert max(cs)<=4 and sum(x*x for x in cs)<=16*mu
        def loss(s):
            return k-sum(sum(x*y for x,y in zip(row,s))**2 for row in A)
        expectation=Q(0)
        for s in ss:
            r=loss(s)
            assert r>=0
            expression=debt+4*sum(abs(row[j]*row[l]) for row in A
                      for j in range(k) for l in range(j+1,k) if row[j]*row[l]*s[j]*s[l]<0)
            assert expression==r
            prob=Q(1)
            for bit,p in zip(s,ps):
                prob*=p if bit==1 else 1-p
            expectation+=prob*r
            for j in range(k):
                sprime=s[:j]+(-s[j],)+s[j+1:]
                assert abs(loss(sprime)-r)<=cs[j]
        biases=[2*p-1 for p in ps]
        diagonal=[1-sum(row[j]**2 for row in A) for j in range(k)]
        assert expectation==loss(biases)-(k-sum(x*x for x in biases))+sum(
            4*p*(1-p)*z for p,z in zip(ps,diagonal))
        assert expectation>=min(4*p*(1-p) for p in ps)*mu
        assert max(sum(W[p[j]][j] for j in range(k)) for p in permutations(range(k)))>=norm2
        checks+=1


def moment(r):
    if r%2:
        return 0
    ans=1
    for j in range(1,r,2):
        ans*=j
    return ans


def centered_moment(r,s):
    return sum((-1)**(s-l)*comb(s,l)*moment(r+2*l) for l in range(s+1))


for m in range(11):
    for ell in range(11):
        q=centered_moment(m,ell)
        assert q>=0
        assert (q!=0)==(m%2==0 and (m>0 or ell!=1))


def inner(u,v):
    ans=ZERO
    for x,(a,b) in u.items():
        c,d=v.get(x,ZERO)
        ans=cadd(ans,(a*c+b*d,a*d-b*c))
    return ans


def apply(v,terms):
    out={}
    for a,c,coef in terms:
        if a is None:
            for x,z in v.items():
                add_at(out,x,cscale(z,coef))
        else:
            for x,z in v.items():
                y,p=pair(a,c,x)
                add_at(out,y,cscale(cphase(z,p-1),coef))
    return {x:z for x,z in out.items() if z!=ZERO}


def compositions(total,n):
    if n==1:
        yield (total,)
    else:
        for p in range(total+1):
            for t in compositions(total-p,n-1):
                yield (p,)+t


def classical_mom(order, types, k):
    ans=Q(0)
    for times in compositions(order,len(types)):
        r=[0]*k
        s=[0]*k
        t=Q(factorial(order))
        for c,(j,l,w) in zip(times,types):
            if c==0:
                continue
            t*=w**c/factorial(c)
            if j==l:
                s[j]+=c
            else:
                r[j]+=c
                r[l]+=c
        for p,q in zip(r,s):
            t*=centered_moment(p,q)
        ans+=t
    return ans


mtests=0
nonzero_center=0
for b,k,nf in [(4,1,5),(4,2,8),(6,2,8),(4,3,5),(6,3,2)]:
    for trial in range(nf):
        v={}
        for x in product((0,1),repeat=k):
            word=0
            z=ONE
            for j,bit in enumerate(x):
                if bit:
                    word|=((1 << b)-1) << (b*j)
                z=cphase(cscale(z,Q((3,4)[bit] if j%2==0 else (4,3)[bit],5)),
                         (j+trial+1)*bit)
            v[word]=z
        assert inner(v,v)==ONE
        types=[]
        terms=[]
        for j in range(k):
            for l in range(j,k):
                terms_jl=[]
                for rep in range(2 if j<l else 3):
                    a=rng.randrange(2*b*j,2*b*(j+1))
                    c=rng.randrange(2*b*l,2*b*(l+1))
                    if j==l and rep==0:
                        c=a^1
                    if a==c:
                        c=a^1
                    if a>c:
                        a,c=c,a
                    terms_jl.append((a,c,Q(rng.randrange(-8,9),19)))
                scalar=Q(0)
                if j==l:
                    scalar,weird=inner(v,apply(v,terms_jl))
                    assert weird==0
                    nonzero_center+=bool(scalar)
                    terms_jl.append((None,None,-scalar))
                else:
                    assert inner(v,apply(v,terms_jl))==ZERO
                # Use triangle upper bound for the spin factors, rather than
                # coefficient Frobenius upper bound from the proof.
                weight=sum(abs(z) for _,_,z in terms_jl)
                types.append((j,l,weight))
                terms+=terms_jl
        assert inner(v,apply(v,terms))==ZERO
        power=v
        for m in range(1,4):
            power=apply(power,terms)
            actual,im=inner(power,power)
            assert im==0 and 0<=actual<=classical_mom(2*m,types,k)
            mtests+=1
assert nonzero_center>20


def sign_split(rotations, t):
    rank=0
    d2,d2after=Q(0),Q(0)
    for x,y in rotations:
        assert x*x+y*y==1
        d2+=4*(1-x)
        if x<t:
            x,y=-x,-y
            rank+=2
        assert Q(-3,4)<=x<=1
        d2after+=4*(1-x)
    assert d2after<=d2 and 3*rank<=d2 and rank%2==0
    return rank

assert sign_split([(Q(-1),Q(0)),(Q(-4,5),Q(3,5)),(Q(-3,5),Q(4,5)),
                   (Q(0),Q(1)),(Q(1),Q(0))],Q(-2,3))==4
assert sign_split([(Q(-4,5),Q(3,5)),(Q(-3,5),Q(4,5))],Q(-11,20))==4
assert sign_split([(Q(4,5),Q(-3,5)),(Q(-3,5),Q(-4,5))],Q(-7,10))==0


def bern_bin_cdf(z,d,m):
    return sum(comb(d,j)*z**j*(1-z)**(d-j) for j in range(m))

for p in [Q(1,16),Q(1,8),Q(7,8),Q(15,16)]:
    approx=bern_bin_cdf(p,40,20)
    assert abs(approx-(p<Q(1,2))) < Q(1,100000)


# Four-mode screening obstruction: two equal pair rotations fix the cat.
t,u=Q(3,5),Q(4,5)
M={}
for x in (0,15):
    v=spin(spin({x:ONE},0,2,t,u),4,6,t,u)
    M[x]=v
    assert v[x]==(t*t,Q(0)) and v[x^15]==(u*u,Q(0))
assert cadd(M[0][0],M[15][0])==cadd(M[0][15],M[15][15])==ONE
assert all(cadd(M[0].get(y,ZERO),M[15].get(y,ZERO))==ZERO for y in range(1,15))
assert (t*t-u*u)**2<1 and t**4+u**4<1

print("PASS: signed cut, biases and assignment",checks)
print("PASS: centered Gaussian domination",mtests,"nonzero centers",nonzero_center)
print("PASS: branch split/binomial projector and four-mode obstruction")

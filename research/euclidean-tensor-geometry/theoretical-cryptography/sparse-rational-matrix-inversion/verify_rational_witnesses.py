#!/usr/bin/env python3
"""Exact quotient-algebra and rational matrix witness replays."""
from fractions import Fraction as F
from itertools import product
from random import Random


def trim(a):
    out=list(map(F,a))
    while out and not out[-1]:
        out.pop()
    return out


def padd(a,b):
    out=[F(0)]*max(len(a),len(b))
    for i,x in enumerate(a):
        out[i]+=x
    for i,x in enumerate(b):
        out[i]+=x
    return trim(out)


def neg(a): return [-x for x in a]


def pmul(a,b):
    if not a or not b:
        return []
    y=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,z in enumerate(b):
            y[i+j]+=x*z
    return trim(y)


def mod(a,b):
    a=trim(a)
    while len(a)>=len(b):
        k=len(a)-len(b)
        q=a[-1]/b[-1]
        for j,x in enumerate(b):
            a[k+j]-=q*x
        a=trim(a)
    return a


def ident(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def cols(v): return [list(x) for x in zip(*v)]


def mm(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]


def rref(A, ncols=None):
    A=[list(map(F,r)) for r in A]
    ncols=len(A[0]) if ncols is None else ncols
    piv=[]
    for j in range(ncols):
        p=next((i for i in range(len(piv),len(A)) if A[i][j]),None)
        if p is None: continue
        h=len(piv)
        A[h],A[p]=A[p],A[h]
        A[h]=[x/A[h][j] for x in A[h]]
        for i in range(len(A)):
            if i!=h and A[i][j]:
                A[i]=[x-A[i][j]*y for x,y in zip(A[i],A[h])]
        piv.append(j)
    return A,piv


def rank(a): return len(rref(a)[1]) if a and a[0] else 0


def inv(a):
    n=len(a)
    b,piv=rref([r+s for r,s in zip(a,ident(n))],n)
    if piv!=list(range(n)): raise ZeroDivisionError
    return [r[n:] for r in b]


def ker(a):
    b,piv=rref(a)
    n=len(a[0])
    out=[]
    for i in range(n):
        if i not in piv:
            x=[F(0)]*n
            x[i]=F(1)
            for j,p in enumerate(piv):
                x[p]=-b[j][i]
            out.append(x)
    return out


def vec(a,v): return [sum(x*y for x,y in zip(r,v)) for r in a]


def pad(a,n): return a+[F(0)]*(n-len(a))


def mulmat(a,h):
    n=len(h)-1
    return cols([pad(mod([F(0)]*j+a,h),n) for j in range(n)])


def invpoly(a,h):
    b=inv(mulmat(a,h))
    return trim([r[0] for r in b])


def peval(p,a,h):
    v=[]
    for c in reversed(p):
        v=mod(padd(pmul(v,a),[c]),h)
    return v


def meval(p,a):
    n=len(a)
    r=[[F(0)]*n for _ in range(n)]
    for c in reversed(p):
        r=mm(r,a)
        for i in range(n): r[i][i]+=c
    return r


def cpow(a,k):
    out=[F(1)]
    for _ in range(k): out=pmul(out,a)
    return out


def canonical(a,f):
    n,d=len(a),len(f)-1
    S=meval(f,a)
    powers=[ident(n)]
    for _ in range(n+1): powers.append(mm(powers[-1],S))
    K=[ker(v) for v in powers]
    data=[]
    for j in range(1,n+1):
        basis=K[j-1]+[vec(S,v) for v in K[j+1]]
        seen=rank(cols(basis))
        for v in K[j]:
            w=v
            vs=[]
            for _ in range(d*j):
                vs.append(w)
                w=vec(a,w)
            rr=rank(cols(basis+vs[:d]))
            if rr!=seen:
                assert rr-seen==d
                basis+=vs[:d]
                seen=rr
                data.append((j,vs))
    T=cols([v for j,row in data for v in row])
    assert rank(T)==n
    return tuple(j for j,row in data),T


rng=Random(90411)
checks=0


def go(H,f,e,k,P,Q):
    global checks
    h=cpow(H,k)
    n=len(h)-1
    d=len(f)-1
    s=(len(H)-1)//d
    x=[F(0),F(1)]
    B0=mulmat(x,h)
    A0=mm(meval(P,B0),inv(meval(Q,B0)))
    # Lift the simple scalar coordinate beta inside Q[X]/H^k, independently of the proof's tower construction.
    hb=x
    deriv=[i*H[i] for i in range(1,len(H))]
    for _ in range(k.bit_length()):
        hb=mod(padd(hb,neg(pmul(peval(H,hb,h),invpoly(peval(deriv,hb,h),h)))),h)
    assert not peval(H,hb,h)
    y=mod(padd(x,neg(hb)),h)
    pred=[]
    for j in range(min(e,k)):
        L=1+(k-1-j)//e
        sy=mod(cpow(y,j),h)
        for u in range(s):
            w=pad(mod(pmul(cpow(hb,u),sy),h),n)
            row=[]
            for _ in range(d*L):
                row.append(w)
                w=vec(A0,w)
            pred.append((L,row))
    pred.sort(key=lambda p:p[0])
    T0=cols([v for j,row in pred for v in row])
    q=ident(n)
    for i in range(n):
        for j in range(i+1,n):
            q[i][j]=F(rng.randint(-3,3),rng.randint(1,3))
    A=mm(mm(q,A0),inv(q))
    lengths,T=canonical(A,f)
    assert lengths==tuple(j for j,row in pred)
    assert mm(mm(inv(T0),A0),T0)==mm(mm(inv(T),A),T)
    W=mm(T,inv(T0))
    B=mm(mm(W,B0),inv(W))
    assert mm(meval(P,B),inv(meval(Q,B)))==A
    checks+=1


for v,e,k in product((-2,-1,0,1,2),range(1,5),range(1,5)):
    H=[F(-v),F(1)]
    P=pmul(cpow(H,e),padd(cpow(H,2),[F(1)]))
    go(H,[F(0),F(1)],e,k,P,[F(3-v),F(1)])
for k in range(1,5):
    go([F(-2),F(0),F(1)],[F(-2),F(0),F(1)],2,k,
       [F(0),F(3,2),F(0),F(-1,4)],[F(1)])
for k in range(1,4):
    go([F(-2),F(0),F(0),F(0),F(1)],[F(-2),F(0),F(1)],1,k,
       [F(0),F(0),F(1)],[F(1)])
for e,k in product(range(1,4),range(1,4)):
    H=[F(1),F(0),F(1)]
    Q=[F(-3),F(1)]
    P=padd(cpow(H,e),[2*z for z in Q])
    go(H,[F(-2),F(1)],e,k,P,Q)

# The specified non-reduced rational-function denominator excludes x=1, even if
# the cancelled function x-2 would map it to -1.
P=[F(2),F(-3),F(1)]
Q=[F(-1),F(1)]
assert mod(padd(P,Q),[F(-1),F(1)])==mod(Q,[F(-1),F(1)])==[]
assert padd(P,Q)==cpow([F(-1),F(1)],2)
# Evaluate the unique huge-witness formula via its nilpotent derivative modulo primes.
big=0
for ell,p in product((1,2,3,8,30,100,700),(3,5,7,11,31,97)):
    E=1<<ell
    den=pow(2,E,p)
    n=pow(den,-1,p)
    def tmul(a,b):
        return a[0]*b[0]%p,(a[0]*b[1]+a[1]*b[0])%p
    t,base=(1,0),(2,n)
    D=E
    while D:
        if D&1: t=tmul(t,base)
        base=tmul(base,base)
        D>>=1
    assert tmul(t,(0,n))==(0,1) and (E+1).bit_length()>=ell+1
    big+=1
print(f"exact rational similarity/ramification witnesses: {checks}; excluded pole: 1; large binary-exponent identities: {big}")

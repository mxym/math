#!/usr/bin/env python3
"""Ordinary-fraction and primitive-pole module coordinates, independently replayed."""
from random import Random
def trim(a):
    a=list(a)
    while a and not a[-1]: a.pop()
    return tuple(a)

def add(a,b,p):
    return trim(((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%p
                for i in range(max(len(a),len(b))))

def scale(a,k,p):
    return trim(k*x%p for x in a)

def mul(a,b,p):
    if not a or not b: return ()
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]=(c[i+j]+x*y)%p
    return trim(c)

def divrem(a,b,p):
    q=[0]*max(0,(len(a)-len(b)+1))
    while len(a)>=len(b):
        h=len(a)-len(b)
        k=a[-1]*pow(b[-1],-1,p)%p
        q[h]=k
        a=add(a,(0,)*h+scale(b,-k,p),p)
    return trim(q),a

def gcd(a,b,p):
    while b: a,b=b,divrem(a,b,p)[1]
    return scale(a,pow(a[-1],-1,p),p)


def sub(a,b,p):
    return add(a,scale(b,-1,p),p)

def exact(a,b,p):
    c,d=divrem(a,b,p)
    assert not d
    return c

def shift(a,b):
    if not a: return ()
    out=[0]*(b*(len(a)-1)+1)
    for i,c in enumerate(a): out[b*i]=c
    return trim(out)

def rat(a,b,p):
    a,b=trim(a),trim(b)
    assert b
    if not a: return (), (1,)
    d=gcd(a,b,p)
    a,b=exact(a,d,p),exact(b,d,p)
    c=pow(b[-1],-1,p)
    return scale(a,c,p),scale(b,c,p)

def rsum(x,y,p):
    return rat(add(mul(x[0],y[1],p),mul(x[1],y[0],p),p),mul(x[1],y[1],p),p)

def neg(x,p):
    return scale(x[0],-1,p),x[1]

def rprod(x,y,p):
    return rat(mul(x[0],y[0],p),mul(x[1],y[1],p),p)

def rfrob(x,b,p):
    return rat(shift(x[0],b),shift(x[1],b),p)

def modpow(a,e,d,p):
    x=(1,)
    while e:
        if e&1: x=divrem(mul(x,a,p),d,p)[1]
        a=divrem(mul(a,a,p),d,p)[1]
        e//=2
    return x

def det(M,p):
    n=len(M)
    if n==0: return (1,)
    A=[row[:] for row in M]
    last=(1,); sign=1
    for k in range(n-1):
        i=next((i for i in range(k,n) if A[i][k]),None)
        if i is None: return ()
        if i!=k:
            A[k],A[i]=A[i],A[k]
            sign=-sign
        q=A[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                A[i][j]=exact(sub(mul(q,A[i][j],p),mul(A[i][k],A[k][j],p),p),last,p)
            A[i][k]=()
        last=q
    return scale(A[-1][-1],sign,p)

def image_poly(D,F,p):
    # Characteristic resultant det(zI-M_(X^F)) in k[X]/(D).
    n=len(D)-1
    u=modpow((0,1),F,D,p)
    cols=[divrem((0,)*i+u,D,p)[1] for i in range(n)]
    M=[[trim(((-cols[j][i])%p if i<len(cols[j]) else 0,int(i==j)))
        for j in range(n)] for i in range(n)]
    return det(M,p)


def rad(d,p):
    if len(d)<=1: return (1,)
    g=trim(j*d[j]%p for j in range(1,len(d)))
    if not g:return rad(d[::p],p)
    g=gcd(d,g,p)
    a=exact(d,g,p)
    b=rad(g,p)
    return exact(mul(a,b,p),gcd(a,b,p),p)

def common(d,e,p):
    return exact(mul(d,e,p),gcd(d,e,p),p)

def linsolve(C,y,p):
    if not C: return () if not y else None
    n=len(C)
    rows=[[v[i] if i<len(v) else 0 for v in C]+[y[i] if i<len(y) else 0] 
          for i in range(max([len(y)]+[len(v) for v in C]))]
    j=0; where={}
    for k in range(n):
        r=next((h for h in range(j,len(rows)) if rows[h][k]),None)
        if r is None:continue
        rows[j],rows[r]=rows[r],rows[j]
        a=pow(rows[j][k],-1,p)
        rows[j]=[x*a%p for x in rows[j]]
        for h in range(len(rows)):
            if h!=j and rows[h][k]:
                c=rows[h][k]
                rows[h]=[(x-c*y)%p for x,y in zip(rows[h],rows[j])]
        where[k]=j
        j+=1
    if any(not any(x[:-1]) and x[-1] for x in rows):return None
    return trim(rows[where[k]][-1] if k in where else 0 for k in range(n))

def split_p(j,p):
    a=0
    while j%p==0:
        a+=1;j//=p
    return j,a

def coords(x,H,D,p):
    d=len(H)-1
    if not x[0]: return {}
    assert d>0
    powers=[(1,)]
    ell=0
    while divrem(powers[ell],x[1],p)[1]:
        powers.append(mul(powers[ell],H,p));ell+=1
        assert ell<len(x[1])
    z=mul(x[0],exact(powers[-1],x[1],p),p); result={}
    while ell:
        j,a=split_p(ell,p)
        top=divrem(z,H,p)[1]
        if top:
            assert j<=D
            L=[modpow((0,1),i*p**a,H,p) for i in range(d)]
            pre=linsolve(L,top,p)
            assert pre is not None
            result.update({(j,i,a):c for i,c in enumerate(pre) if c})
            z=sub(z,shift(pre,p**a),p)
        z=exact(z,H,p);ell-=1
    assert not z
    return result

def recon(C,H,p):
    x=((),(1,))
    for (j,i,a),r in C.items():
        h=(1,)
        for _ in range(j): h=mul(h,H,p)
        z=rat((0,)*i+(r,),h,p)
        x=rsum(x,rfrob(z,p**a,p),p)
    return x

def polys(C,rows):
    out=[{} for _ in rows]
    for (j,i,a),v in C.items():
        out[rows[(j,i)]][a]=v
    return [tuple(z.get(k,0) for k in range(max(z,default=-1)+1)) for z in out]

def evalpoly(q,t,p):
    r=0
    for x in q[::-1]: r=(r*t+x)%p
    return r

def bracket(a,b,nu,p):
    r=a.copy()
    for (j,i,h),v in b.items():
        k=j,i,h+nu
        r[k]=(r.get(k,0)-v)%p
    return {k:v for k,v in r.items() if v}

def support_envelope(E,b,c,p):
    L=(len(E)-1)//(c-1)
    H=(1,); k=1; m=1
    if not L:return H
    while k<=L:
        k*=c;m*=b
        H=common(H,rad(image_poly(E,m,p),p),p)
    return H

def compare():
    rng=Random(948725)
    rounds=polars=certs=small=0
    for p,c,nu in ((2,3,0),(2,3,2),(3,2,0),(3,2,1),(5,2,1),(7,3,0)):
        b=c*p**nu
        for i in range(9):
            # Mix rational and nonsplit simple poles without factoring.
            H=rad((1,rng.randrange(p),1),p)
            if len(H)==1: continue
            j=1+i%3
            num=trim(rng.randrange(p) for _ in range((len(H)-1)*j))
            if not num:num=(1,)
            den=(1,)
            for _ in range(j):den=mul(den,H,p)
            r=rat(num,den,p)
            q=rsum(r,neg(rfrob(r,b,p),p),p)
            E=rad(q[1],p)
            W=support_envelope(E,b,c,p)
            assert not divrem(W,rad(r[1],p),p)[1]
            J=common(common(E,W,p),shift(W,c),p)
            D=max(1,len(r[1])-1)
            cr=coords(r,W,D,p)
            cp=coords(q,J,D,p)
            assert recon(cr,W,p)==r and recon(cp,J,p)==q
            assert bracket(coords(r,J,D,p),coords(rfrob(r,c,p),J,D,p),nu,p)==cp
            polars+=1; rounds+=3
            if i>=4:continue
            W2=H
            Y=common(W2,shift(W2,c),p)
            D=2
            row={v:k for k,v in enumerate((j,i) for j in range(1,D+1) if j%p for i in range(len(Y)-1))}
            cols=[]
            for j in range(1,D+1):
                if j%p==0:continue
                h=(1,)
                for _ in range(j):h=mul(h,W2,p)
                for k in range(len(W2)-1):
                    y=rat((0,)*k+(1,),h,p)
                    x=bracket(coords(y,Y,D,p),coords(rfrob(y,c,p),Y,D,p),nu,p)
                    cols.append(polys(x,row))
            # The domain columns stay independent after evaluating T in k.
            for t in range(p):
                V=[[evalpoly(z,t,p) for z in C] for C in cols]
                A=[list(z) for z in zip(*V)]
                n=len(V);rank=0
                for j in range(n):
                    h=next((i for i in range(rank,len(A)) if A[i][j]),None)
                    if h is None:continue
                    A[rank],A[h]=A[h],A[rank]
                    v=pow(A[rank][j],-1,p)
                    for i in range(rank+1,len(A)):
                        a=A[i][j]*v%p
                        A[i]=[(u-a*w)%p for u,w in zip(A[i],A[rank])]
                    rank+=1
                assert rank==n
                small+=1
            certs+=1
    print('Pole-envelope panels / exact module transports:',polars,rounds)
    print('Saturated matrix fixtures / residue-field rank tests:',certs,small)

if __name__=='__main__':compare()

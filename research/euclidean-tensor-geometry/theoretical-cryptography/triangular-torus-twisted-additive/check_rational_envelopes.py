#!/usr/bin/env python3
"""Fixed-field exact forward pole bounds, denominator replays, and rational witnesses."""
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

def envelope(entries,b,p):
    D=(1,); inf=0
    for n,d in entries:
        D=mul(D,d,p)
        inf+=max(0,len(n)-len(d))
    L=(len(D)-1+inf)//(b-1)
    H=(1,)
    k=1; images=0
    if L:
        while k<=L:
            k*=b
            f=image_poly(D,k,p)
            assert len(f)==len(D)
            images+=1
            for _ in range(L): H=mul(H,f,p)
    return H,L,images

def scalar_q(r,a,b,p):
    return rsum(r,neg(rprod(a,rfrob(r,b,p),p),p),p)

def coefficient_solve(cols,w,p):
    def equation(row,val):
        d={}
        for j,c in enumerate(row+[val]):
            if c: d[j]=c
        return d
    m=max([len(w)]+[len(v) for v in cols]); n=len(cols)
    piv={}
    for i in range(m):
        row=equation([v[i] if i<len(v) else 0 for v in cols],w[i] if i<len(w) else 0)
        while row:
            j=min(row)
            if j==n: return None
            if j not in piv:
                a=pow(row[j],-1,p)
                piv[j]={k:v*a%p for k,v in row.items()}
                break
            c=row[j]
            for k,v in piv[j].items():
                q=(row.get(k,0)-c*v)%p
                if q:row[k]=q
                elif k in row: del row[k]
    sol=[0]*n
    for k,v in sorted(piv.items(),reverse=True):
        sol[k]=(v.get(n,0)-sum(a*sol[j] for j,a in v.items() if k<j<n))%p
    return trim(sol)

def solve(a,q,b,p):
    H,L,n=envelope([(a[1],a[0]),q],b,p)
    if L==0:
        M=sub(a[1],a[0],p)
        lhs=mul(M,q[1],p)
        rhs=mul(q[0],a[1],p)
        z=coefficient_solve([lhs],rhs,p)
        return None if z is None else (z,(1,))
    G=shift(H,b)
    left=mul(mul(a[1],q[1],p),G,p)
    right=mul(mul(a[0],q[1],p),H,p)
    cols=[sub((0,)*j+left,(0,)*(b*j)+right,p) for j in range(len(H)+L)]
    w=mul(mul(q[0],a[1],p),mul(H,G,p),p)
    out=coefficient_solve(cols,w,p)
    return None if out is None else rat(out,H,p)

def replay():
    rng=Random(400692)
    scalars=vectors=pushes=0
    for p,b in ((2,2),(2,3),(3,3),(5,2),(7,3)):
        for trial in range(12):
            def rand(k): return trim(rng.randrange(p) for j in range(k))
            d=(rng.randrange(p),1) if trial%3 else (1,rng.randrange(p),1)
            r=rat(rand(3),d,p)
            a=rat((1,rng.randrange(1,p)),(1,rng.randrange(p)),p)
            q=scalar_q(r,a,b,p)
            H,L,n=envelope([(a[1],a[0]),q],b,p)
            assert not divrem(H,r[1],p)[1]
            assert len(r[0])-1<=len(r[1])-1+L
            r2=solve(a,q,b,p)
            assert r2 is not None and scalar_q(r2,a,b,p)==q
            scalars+=1; pushes+=n
            if trial>=6: continue
            s=rat(rand(2), (rng.randrange(p),1),p)
            c=rat((1,1),(rng.randrange(p),1),p)
            u=rsum(q,neg(rprod(c,rfrob(s,b,p),p),p),p)
            v=scalar_q(s,((1,),(1,)),b,p)
            C=rprod(neg(c,p),(a[1],a[0]),p)
            # Row matrices [[a,c],[0,1]] and inverse [[1/a,-c/a],[0,1]].
            H,L,n=envelope([(a[1],a[0]),C,u,v],b,p)
            assert not divrem(H,r[1],p)[1] and not divrem(H,s[1],p)[1]
            for t in (r,s): assert len(t[0])-1<=len(t[1])-1+L
            vectors+=1; pushes+=n
    impossible=0
    for p in (2,3,5,7,11):
        a=rat((1,),(1,p-1),p)
        q=rat((0,1),(1,),p)
        assert solve(a,q,5,p) is None
        # The bound is zero for huge binary b; no expansion proportional to b.
        assert solve(a,q,2**120+3,p) is None
        known=rat((2%p,),(1,),p)
        sq=scalar_q(known,a,2,p)
        sat=solve(a,sq,2**120+3,p)
        assert sat==known
        impossible+=2
    print('Scalar exact rational solves / vector supports / factor-free forward images / impossibilities:',
          scalars,vectors,pushes,impossible)

if __name__=='__main__': replay()

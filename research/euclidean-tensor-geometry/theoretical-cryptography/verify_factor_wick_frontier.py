#!/usr/bin/env python3
"""Exact paired-gate Wick-frontier contraction, with modular verification."""
from fractions import Fraction
from functools import lru_cache
from math import isqrt


def parity(x):
    return x.bit_count() & 1


def bits(x):
    while x:
        u = x & -x
        yield u.bit_length()-1
        x ^= u


def sign(a,b):
    return -1 if sum(parity(b & ((1<<i)-1)) for i in bits(a)) & 1 else 1


def mul(a,b,p):
    c={}
    for x,u in a.items():
        for y,v in b.items():
            if x&y:
                continue
            t=x|y
            c[t]=(c.get(t,0)+sign(x,y)*u*v)%p
    return {t:v for t,v in c.items() if v}


def exp2(n, getter, p):
    """Wedge exponential of an antisymmetric matrix form."""
    a={0:1}
    for i in range(n):
        for j in range(i+1,n):
            b=getter(i,j)
            if b:
                a=mul(a,{0:1,(1<<i)|(1<<j):b},p)
    return a


def forms(g,p):
    """Ordered exterior monomials of the supplied linear forms."""
    a=[{0:1}]
    for w in g:
        a += [mul(v,w,p) for v in a]
    return a


def add_axis(B,v,p):
    v=list(v)
    for j,w in B:
        if (t:=v[j]):
            v=[(x-t*y)%p for x,y in zip(v,w)]
    j=next((j for j,x in enumerate(v) if x),None)
    if j is not None:
        t=pow(v[j],-1,p)
        B.append((j,[x*t%p for x in v]))


def coords(B,v,p):
    a=[]
    v=list(v)
    for j,w in B:
        t=v[j];a.append(t)
        if t:
            v=[(x-t*y)%p for x,y in zip(v,w)]
    assert not any(v)
    return a


def lin(v,shift=0):
    return {1<<(i+shift):x for i,x in enumerate(v) if x}


def wick(K,leaves,p):
    """K is in leaf order; leaves group whole even occurrence blocks."""
    n=len(K)
    top_width=0
    def visit(l,r):
        nonlocal top_width
        lo=leaves[l][0][0];hi=leaves[r-1][-1][1]
        B=[]
        for j in (*range(lo),*range(hi,n)):
            add_axis(B,[K[i][j] for i in range(lo,hi)],p)
        top_width=max(top_width,len(B))
        if r-l==1:
            m=hi-lo
            w=exp2(m,lambda i,j:K[lo+i][lo+j],p)
            for a,b,u,v in leaves[l]:
                mask=((1<<(b-a))-1)<<(a-lo)
                w=mul(w,{0:v,mask:u},p)
            E=forms([lin(v) for _,v in B],p)
            allbits=(1<<m)-1
            out=[]
            for g in E:
                out.append(sum(t*w.get(allbits^q,0)*sign(q,allbits^q)
                               for q,t in g.items())%p)
            return B,out
        k=(l+r)//2
        mid=leaves[k][0][0]
        L,x=visit(l,k)
        R,y=visit(k,r)
        nL=len(L);nR=len(R)
        gL=[[0]*(hi-mid) for _ in L]
        for j in range(mid,hi):
            z=coords(L,[K[i][j] for i in range(lo,mid)],p)
            for i,t in enumerate(z):
                gL[i][j-mid]=t
        C=[coords(R,z,p) for z in gL]
        cross=exp2(nL+nR,lambda i,j:C[i][j-nL] if i<nL<=j else 0,p)
        G=[]
        for _,g in B:
            gL0=lin(coords(L,g[:mid-lo],p))
            gR0=lin(coords(R,g[mid-lo:],p),nL)
            G.append(gL0|gR0)
        E=forms(G,p)
        w=(1<<nL)-1
        h=[x[z&w]*y[z>>nL]%p for z in range(1<<(nL+nR))]
        out=[]
        for z in E:
            out.append(sum(v*h[q] for q,v in mul(z,cross,p).items())%p)
        return B,out
    _,out=visit(0,len(leaves))
    assert len(out)==1
    return out[0],top_width


def isprime(p):
    if p<2 or p%2==0:
        return p==2
    for v in range(3,isqrt(p)+1,2):
        if p%v==0:
            return False
    return True


def primes():
    for p in range((1<<30)-3,1<<29,-4):
        if isprime(p):
            yield p


def imaginary(p):
    q=2
    while pow(q,(p-1)//2,p)!=p-1:
        q+=1
    i=pow(q,(p-1)//4,p)
    assert i*i%p==p-1
    return i


def instance(k,p,permuted=False):
    n=2*k+1; D=64*n*n
    ii=imaginary(p);id0=pow(D,-1,p);ih=pow(2,-1,p);f=pow(5,-1,p)
    A=[(4*j,4*j+2,4*j+3,4*j+4) for j in range(k)]
    occ=[(a,3*f,(-4*ii*f)%p) for a in A]+[((4*k,4*k+1),0,-ii%p)]
    occ += [(a,3*f,4*ii*f%p) for a in reversed(A)]
    group=[[j,2*k-j] for j in range(k)]
    group[-1].insert(1,k)
    if permuted:
        # An arbitrary order of whole gate groups rather than physical order.
        group=group[::2]+list(reversed(group[1::2]))
    original=[]
    num=0
    for a,u,v in occ:
        index=list(range(num,num+len(a)))
        original.append((index,a,u,v))
        num+=len(a)
    w=[];leaves=[]
    for g in group:
        pairs=[]
        for j in g:
            O,A,u,v=original[j];a=len(w)
            w.extend((t,x,j) for t,x in zip(O,A))
            pairs.append((a,len(w),u%p,v%p))
        leaves.append(pairs)
    K=[[0]*len(w) for _ in w]
    for i,(t,a,g) in enumerate(w):
        for j in range(i+1,len(w)):
            z,b,_=w[j]
            c=((b-a)*id0 +
               ((ih if a<b else -ih) if a//2==b//2 and a!=b else 0))*ii
            if a==b:
                c+=(1 if t<z else -1)
            K[i][j]=c%p
            K[j][i]=-c%p
    den=5**(2*k)*D**(4*k+1)
    return K,leaves,den,w


def literal(K,leaves,p):
    T=[g for leaf in leaves for g in leaf]
    @lru_cache(None)
    def pf(l):
        if not l:
            return 1
        return sum((-1)**(j+1)*K[l[0]][l[j]]*pf(l[1:j]+l[j+1:])
                   for j in range(1,len(l)))%p
    def goes(j,ls,c):
        if not c:
            return 0
        if j==len(T):
            return c*pf(ls)%p
        l,r,a,b=T[j]
        return (goes(j+1,ls,c*a%p)+goes(j+1,ls+tuple(range(l,r)),c*b%p))%p
    return goes(0,(),1)


def exact(k):
    U=1;v=0;width=0;calls=0
    for p in primes():
        K,leaves,D,w=instance(k,p)
        r,b=wick(K,leaves,p);width=max(width,b);calls+=1
        u=r*(D%p)%p
        v+=U*((u-v)*pow(U%p,-1,p)%p)
        U*=p
        if U>2*D:
            if v>U//2:v-=U
            assert abs(v)<=D
            return Fraction(v,D),width,calls


def heisenberg(k,p):
    """Slow reference: conjugate the measured Majorana monomial directly."""
    i=imaginary(p);inv=pow(5,-1,p);a=3*inv%p;b=4*inv%p
    u=((1<<4*k)|(1<<(4*k+1)))
    D={u:-i%p}
    for j in reversed(range(k)):
        q=sum(1<<x for x in (4*j,4*j+2,4*j+3,4*j+4))
        T={}
        for x,v in D.items():
            if parity(x&q):
                z=x^q
                T[x]=(T.get(x,0)+v*(a*a-b*b))%p
                T[z]=(T.get(z,0)-v*2*i*a*b*sign(q,x))%p
            else:
                T[x]=(T.get(x,0)+v)%p
        D={x:v for x,v in T.items() if v}
    n=2*k+1;d=pow(64*n*n,-1,p);h=pow(2,-1,p)
    @lru_cache(None)
    def pf(w):
        if not w:
            return 1
        z=w[0]
        return sum((-1)**(t+1)*i*((x-z)*d+(h if x//2==z//2 else 0))
                   *pf(w[1:t]+w[t+1:]) for t,x in enumerate(w) if t)%p
    return sum(v*pf(tuple(bits(x))) for x,v in D.items())%p


def algebra_controls():
    from random import Random
    rng=Random(2026120101)
    p=next(primes())
    for _ in range(12):
        K=[[0]*12 for _ in range(12)]
        for i in range(12):
            for j in range(i+1,12):
                K[i][j]=rng.randrange(p)
                K[j][i]=-K[i][j]%p
        h=[[(0,2,1,2),(2,4,3,4)],[(4,8,5,6)],
           [(8,10,0,7)],[(10,12,8,9)]]
        a,_=wick(K,h,p)
        assert a==literal(K,h,p)
    print('12 exact unstructured alternating-matrix contraction controls',flush=True)


def tests(big):
    algebra_controls()
    p=next(primes())
    for k in (1,2,3):
        expected=heisenberg(k,p)
        for odd in (False,True):
            K,h,D,w=instance(k,p,odd)
            b,q=wick(K,h,p)
            assert b==literal(K,h,p)==expected
    for k in (3,12,30):
        K,h,D,w=instance(k,p)
        z,b=wick(K,h,p)
        # Original echo cut: first k rotation adjoints vs last k.
        L=[i for i,(_,_,j) in enumerate(w) if j<k]
        R=[i for i,(_,_,j) in enumerate(w) if j>k]
        Q=[]
        for j in R:
            add_axis(Q,[K[i][j] for i in L],p)
        assert len(Q)==3*k+1 and b<=4
        print('groups',k,'paired tree max rank',b,'chronological middle rank',len(Q),
              'bias residue',z,flush=True)
    x,r,c=exact(12)
    print('exact 25-mode physical bias',x,'width',r,'CRT primes',c,flush=True)
    print('bias as decimal',float(x),flush=True)
    if big:
        y,r,c=exact(30)
        print('exact 61-mode physical bias',y,'width',r,'CRT primes',c,flush=True)
        print('bias as decimal',float(y),flush=True)


if __name__=='__main__':
    assert __debug__
    import sys
    tests('--scaled' in sys.argv)

#!/usr/bin/env python3
"""Exact finite verification of the hidden separator rank-drop method."""
from functools import lru_cache
from itertools import product
from random import Random


def rem2(a,b):
    while a.bit_length()>=b.bit_length():
        a^=b<<(a.bit_length()-b.bit_length())
    return a


def g2(a,b):
    while b: a,b=b,rem2(a,b)
    return a


def irreducible(f,n):
    a=2
    for k in range(1,n+1):
        a=rem2(sum(((a>>j)&1)<<(2*j) for j in range(a.bit_length())),f)
        if k<=n//2 and g2(a^2,f)!=1: return False
    return a==2


class Field:
    def __init__(self,n):
        self.n=n
        self.high=1<<n
        self.f=next(self.high|i for i in range(1,self.high,2)
                    if irreducible(self.high|i,n))

    def mul(self,a,b):
        if a==0 or b==0: return 0
        if a==1 or b==1: return a*b
        r=0
        while b:
            if b&1: r^=a
            b>>=1
            a<<=1
            if a&self.high: a^=self.f
        return r

    @lru_cache(maxsize=100_000)
    def inv(self,a):
        assert a
        u,v=a,self.f
        x,y=1,0
        while u!=1:
            s=u.bit_length()-v.bit_length()
            if s<0: u,v,x,y,s=v,u,y,x,-s
            u^=v<<s
            x^=y<<s
        return rem2(x,self.f)

    def mp(self,M,det=False):
        n=len(M)
        A=[x.copy() for x in M]
        ri=list(range(n))
        co=[]
        d=1
        mul=self.mul
        for j in range(len(A[0])):
            r=len(co)
            piv=next((i for i in range(r,n) if A[i][j]),None)
            if piv is None:
                if det: return 0
                continue
            A[r],A[piv]=A[piv],A[r]
            ri[r],ri[piv]=ri[piv],ri[r]
            u=A[r][j]
            co.append(j)
            if det: d=mul(d,u)
            w=self.inv(u)
            for i in range(r+1,n):
                k=mul(A[i][j],w)
                if k:
                    for l in range(j+1,len(A[0])):
                        A[i][l]^=mul(k,A[r][l])
            if len(co)==n: break
        return d if det else (ri[:len(co)],co)

    def addp(self,a,b):
        return trim([(a[j] if j<len(a) else 0)^(b[j] if j<len(b) else 0)
                     for j in range(max(len(a),len(b)))])

    def mulp(self,a,b):
        if not(a and b): return []
        v=[0]*(len(a)+len(b)-1)
        for j,x in enumerate(a):
            for k,y in enumerate(b):
                v[j+k]^=self.mul(x,y)
        return trim(v)

    def divp(self,a,b):
        assert b
        a=a.copy()
        q=[0]*max(0,len(a)-len(b)+1)
        c=self.inv(b[-1])
        while len(a)>=len(b):
            s=len(a)-len(b)
            z=self.mul(a[-1],c)
            q[s]=z
            for k,v in enumerate(b): a[k+s]^=self.mul(v,z)
            trim(a)
        return q,a

    def modp(self,a,b):
        return self.divp(a,b)[1]

    def gcdp(self,a,b):
        while b: a,b=b,self.modp(a,b)
        return self.mulp(a,[self.inv(a[-1])]) if a else []

    def invp(self,a,h):
        u,v=a,h
        x,y=[1],[]
        while v:
            q,r=self.divp(u,v)
            u,v,x,y=v,r,y,self.modp(self.addp(x,self.mulp(q,y)),h)
        assert len(u)==1
        return self.mulp(x,[self.inv(u[0])])

    def evalp(self,p,x):
        a=0
        for c in reversed(p): a=self.mul(x,a)^c
        return a

    def interp(self,data):
        p,l=[],[1]
        for a,b in data:
            c=self.mul(b^self.evalp(p,a),self.inv(self.evalp(l,a)))
            p=self.addp(p,self.mulp(l,[c]))
            l=self.mulp(l,[a,1])
        assert all(self.evalp(p,a)==b for a,b in data)
        return p

    def min_rank(self,M,C,rows,cols):
        R=len(rows)
        f=self.interp([(a,self.mp([[M[i][j]^(a if C[i][j] else 0)
                              for j in cols] for i in rows],det=True))
                       for a in range(R+1)])
        assert len(f)>0 and f[0]
        if len(f)==1: return R
        v=[0,1]
        for _ in range(self.n):
            v=self.modp(self.mulp(v,v),f)
        g=self.gcdp(f,self.addp(v,[0,1]))
        if len(g)<=1: return R
        A=[[self.modp(trim([b,c]),g) for b,c in zip(m,n)]
           for m,n in zip(M,C)]

        def m(h,B):
            if not B: return 0
            n=len(B)
            for i,j in product(range(n),repeat=2):
                a=B[i][j]
                if not a: continue
                d=self.gcdp(a,h)
                if len(d)>1:
                    hh,r=self.divp(h,d)
                    assert not r and self.gcdp(d,hh)==[1]
                    return min(m(e,[[self.modp(x,e) for x in row] for row in B])
                               for e in (d,hh))
                u=self.invp(a,h)
                rows=[k for k in range(n) if k!=i]
                cols=[k for k in range(n) if k!=j]
                K={k:self.modp(self.mulp(B[k][j],u),h) for k in rows}
                BB=[[self.modp(self.addp(B[k][l],self.mulp(K[k],B[i][l])),h)
                     for l in cols] for k in rows]
                return 1+m(h,BB)
            return 0
        return min(R,m(g,A))


def trim(a):
    while a and a[-1]==0: a.pop()
    return a


def bits(v):
    while v:
        x=v&-v
        yield x.bit_length()-1
        v^=x


def rr(a):
    b={}
    for u in a:
        while u:
            t=u.bit_length()
            if t not in b:
                b[t]=u
                break
            u^=b[t]
    return len(b)


def make(ts,A,rng):
    n=1+sum(2*t+1 for t in ts)
    cov=[1<<k for k in range(n)]
    for _ in range(10*n):
        i,j=rng.sample(range(n),2)
        cov[i]^=cov[j]
    assert rr(cov)==n
    l=cov[0]
    b=[]
    L=[]
    count=1
    for t in ts:
        b.append(cov[count])
        for j in range(t): L.append((cov[count],cov[count+1+2*j],cov[count+2+2*j]))
        count+=1+2*t
    for i,p in enumerate(A):
        for j in bits(p&((1<<i)-1)):
            L.append((l,b[i],b[j]))
    tensors=[[0]*n for j in range(n)]
    for x,y,z in L:
        for a,b,c in [(x,y,z),(y,z,x),(z,x,y)]:
            W=[(c if b>>k&1 else 0)^(b if c>>k&1 else 0) for k in range(n)]
            for j in bits(a):
                T=tensors[j]
                for k in range(n): T[k]^=W[k]
    return l,cov,tensors


def anchor(T,n):
    M=[[0]*n for _ in range(n)]
    for k,t in enumerate(T):
        for j,row in enumerate(t):
            for i in bits(row):
                M[j][i]^=1<<k
    return M


def trial(ts,A,rng,dirs=None):
    l,cov,T=make(ts,A,rng)
    n=len(cov)
    F=Field(n)
    M=anchor(T,n)
    B,C=F.mp(M)
    r=rr(A)
    R=sum(2*t for t in ts)+r
    assert len(B)==len(C)==R
    if dirs is None:
        dirs=list(range(n))
    total=0
    for j in dirs:
        P=[[p>>k&1 for k in range(n)] for p in T[j]]
        v=F.min_rank(M,P,B,C)
        total|=(R-v>2*max(ts))<<j
        assert (R-v>2*max(ts))==bool(l&(1<<j))
        # Independent exact checks at all exceptional parameters: the hidden
        # forms are used solely here, never by min_rank().
        def at(a):
            return len(F.mp([[u^(a if k else 0) for u,k in zip(z,p)]
                            for z,p in zip(M,P)])[0])
        lim=min(at(a) for a in [0]+[c for c in cov if c>>j&1])
        assert v==lim
    assert total==l&sum(1<<j for j in dirs)
    return len(dirs)


def paired(m):
    return [(1<<(j^1) if j^1<m else 0) for j in range(m)]


def main():
    rng=Random(245)
    total=trial([1]*6,paired(6),rng)
    total+=trial([1]*7,[sum(1<<j for j in range(7) if i!=j) for i in range(7)],rng)
    total+=trial([2]+[1]*7,paired(8),rng,[0,1,2,3,4,7])
    print(f"PASS {total} exact pencils, two complete hidden separators and larger-block margin test")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("run in normal Python mode, without -O")
    main()

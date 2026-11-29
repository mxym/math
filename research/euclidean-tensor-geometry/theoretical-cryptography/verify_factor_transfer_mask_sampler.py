#!/usr/bin/env python3
"""Exact checks of one-bit transfers and the scalar-square law."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from random import Random
import verify_factor_transparent_fault_frames as V

if not __debug__: raise RuntimeError("Run without -O")

def compile_plan(n,S):
    P=[("A",i,i) for i in range(n)]
    M=[]
    h=n
    def tr(i):
        nonlocal h
        t=h
        P.append(("T",i,t));h+=1
        return t
    def transfers(I,first_magic=False):
        L=[(i,tr(i)) for i in I]
        M.append(("B" if first_magic else "T",L))
    transfers(range(n))
    for g in S:
        op,*I=g
        if op=="H":
            transfers(I)
        else:
            P.append(g)
            if op=="D" and len(I)==3:
                transfers(I,True)
                transfers(I)
            else:M.append(g)
    return P,M,h

def pure(n,C,x,o,w,logical=False):
    A={x:1};h=0
    for g in C:
        if (logical and g[0] in ("A","T")) or (not logical and g[0]=="H"):
            i=g[1];a=g[2] if logical else h
            A=V.had(A,i,w>>a&1);h+=1
        else:
            A={y:c*t for x,c in A.items() for y,t in [V.monomial(x,g)]}
    return sum(c*c*V.sgn(y&(1<<o)) for y,c in A.items()),h

def density_H(R,i,a):
    S=defaultdict(int);f=1<<i
    for (x,y),c in R.items():
        for u in (0,1):
            for v in (0,1):
                s=V.sgn((u*((x>>i&1)^a))^(v*((y>>i&1)^a)))
                S[((x&~f)|(u<<i),(y&~f)|(v<<i))]+=c*s
    return V.omit(S)

def density_monomial(R,g):
    S={}
    for (x,y),c in R.items():
        a,s=V.monomial(x,g)
        b,t=V.monomial(y,g)
        S[(a,b)]=c*s*t
    return S

def retiring_trace(R,n,i):
    S=defaultdict(int);f=1<<i
    for (a,b),c in R.items():
        if (a^b)&f:continue
        x=(a&((1<<n)-1)&~f)|((a>>n&1)<<i)
        y=(b&((1<<n)-1)&~f)|((b>>n&1)<<i)
        S[x,y]+=c
    return V.omit(S)

def physical(n,P,x,o,w,v):
    # The fresh wire is temporary index n; retire and replace in place.
    # w are the resource and initial faults, v the retiring-H faults.
    R={(x,x):1};h=0;j=0
    for g in P:
        op,i,*r=g
        if op=="A":
            R=density_H(R,i,w>>r[0]&1);h+=1
        elif op=="T":
            R=density_H(R,n,w>>r[0]&1)
            R=density_monomial(R,("D",i,n))
            R=density_H(R,i,v>>j&1)
            R=density_monomial(R,("C",i,n))
            R=retiring_trace(R,n,i)
            j+=1;h+=2
        else:
            R=density_monomial(R,g)
    assert sum(c for (a,b),c in R.items() if a==b)==1<<h
    return F(sum(c*V.sgn(a&(1<<o)) for (a,b),c in R.items() if a==b),1<<h)

def sampler_row(n,M,h,o,r):
    z=[1<<i for i in range(n)]
    d=[1<<(h+i) for i in range(n)]
    j=0
    for g in M:
        op,*A=g
        if op=="C":
            a,b=A
            d[b]^=d[a];z[a]^=z[b]
        elif op=="D" and len(A)==2:
            a,b=A;z[a]^=d[b];z[b]^=d[a]
        elif op in ("B","T"):
            L=A[0];Z=z.copy()
            if op=="B":
                p,q,s=[i for i,t in L]
                u,v,w=[(r>>(j+i))&1 for i in range(3)]
                Z[p]^=(d[s] if v else 0)^(d[q] if w else 0)
                Z[q]^=(d[s] if u else 0)^(d[p] if w else 0)
                Z[s]^=(d[q] if u else 0)^(d[p] if v else 0)
                j+=3
            for i,t in L:
                d[i],z[i]=Z[i],d[i]^(1<<t)
    return d[o]&((1<<h)-1),d[o]>>h

def hist(n,M,h,o):
    K=1<<(3*sum(g[0]=="B" for g in M))
    Q=Counter()
    for r in range(K):
        a,b=sampler_row(n,M,h,o,r)
        if not b:Q[a]+=1
    return Q,K

def fwht(A):
    L=list(A);k=1
    while k<len(L):
        for i in range(0,len(L),2*k):
            for j in range(i,i+k):
                v,w=L[j],L[j+k];L[j]=v+w;L[j+k]=v-w
        k*=2
    return L

def compare_hist(n,S,x,o):
    P,M,h=compile_plan(n,S)
    L=[]
    for w in range(1<<h):
        a,b=pure(n,P,x,o,w,True)
        assert b==h
        L.append(a)
    D=fwht(L)
    Q,K=hist(n,M,h,o)
    assert {i for i,v in enumerate(D) if v}==set(Q)
    for a,c in Q.items():
        assert D[a]**2*K==c*(1<<(4*h))
    return len(D)

def local_quadratic():
    for d in range(8):
        def phase(a):return int(a==7)^int((a^d)==7)
        L=fwht([(-1)**phase(a) for a in range(8)])
        e=set()
        x,y,z=[d>>i&1 for i in range(3)]
        for r in range(8):
            a,b,c=[r>>i&1 for i in range(3)]
            v=(z*b^y*c)|((z*a^x*c)<<1)|((y*a^x*b)<<2)
            e.add(v)
        assert {i for i,v in enumerate(L) if v}==e
        assert len({v*v for v in L if v})==1

def witness():
    n=3
    S=[("H",i) for i in range(n)]+[("D",0,1,2),("D",0,1,2),("H",0)]
    P,M,h=compile_plan(n,S)
    g,K=hist(n,M,h,0)
    assert sum(g.values())*4==K
    first=next(g[1] for g in M if g[0]=="B")
    a=(1<<first[1][1])|(1<<first[2][1])
    b,c=pure(n,P,0,0,0,True)
    assert b==1<<c
    rnd=Random(211111)
    for w in [0,1<<first[1][1],1<<first[2][1]]+[rnd.randrange(1<<h) for _ in range(41)]:
        b,c=pure(n,P,0,0,w,True)
        assert abs(b)==((1<<c) if not w&a else 0)
        assert physical(n,P,0,0,w,rnd.randrange(1<<h))==F(b,1<<c)
    return h

def samples():
    r=Random(211324)
    tries=0
    for j in range(42):
        n=r.randrange(1,4)
        S=[]
        for i in range(r.randrange(1,9)):
            op=r.choice(["H","C","D","X"] if n>1 else ["H","D","X"])
            k={"H":1,"C":2,"D":r.randrange(1,n+1),"X":1}[op]
            S.append((op,*r.sample(range(n),k)))
        P,M,h=compile_plan(n,S)
        x=r.randrange(1<<n);o=r.randrange(n)
        a,b=pure(n,S,x,o,0)
        c,d=pure(n,P,x,o,0,True)
        assert F(a,1<<b)==F(c,1<<d)
        for w in [0]+[r.randrange(1<<h) for _ in range(7)]:
            a,b=pure(n,P,x,o,w,True)
            assert physical(n,P,x,o,w,r.randrange(1<<h))==F(a,1<<b)
            tries+=1
    return tries

if __name__=="__main__":
    local_quadratic()
    compared=[compare_hist(1,[("H",0),("X",0)],0,0),
        compare_hist(2,[("H",0),("C",0,1),("D",0,1),("H",1)],2,1),
        compare_hist(3,[("D",0,1,2),("H",1)],3,1),
        compare_hist(3,[("H",0),("D",0,1,2),("C",1,0),("H",2)],1,2)]
    print("PASS literal transfer comparisons:",samples(),
          "; exact square-table sizes:",compared,
          "; witness effective masks:",witness(),"with mass 1/4")

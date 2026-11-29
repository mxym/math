#!/usr/bin/env python3
"""Exact finite checks for coherent fault-prefix retrieval."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__: raise RuntimeError("Run without -O")
def sgn(x): return 1-2*(x.bit_count()&1)
def omit(V):return {x:c for x,c in V.items() if c}

def had(A,i,w):
    B=defaultdict(int)
    b=1<<i
    for x,c in A.items():
        y=x&~b
        B[y]+=c
        B[y|b]+=c*(-1 if bool(x&b)^bool(w) else 1)
    return omit(B)

def monomial(x,g):
    kind,*s=g
    if kind=="X": return x^(1<<s[0]),1
    if kind=="C": return x^(((x>>s[0])&1)<<s[1]),1
    m=sum(1<<i for i in s)
    return x,1-2*(x&m==m)

def cols(n,C,w):
    U=[]
    for a in range(1<<n):
        A={a:1}
        j=0
        for g in C:
            if g[0]=="H":
                A=had(A,g[1],w>>j&1);j+=1
            else:
                A={y:c*t for x,c in A.items() for y,t in [monomial(x,g)]}
        U.append(A)
    return U

def entries(n,C,h,out):
    # True U(w)^T Z U(w), direct then two separate Walsh transforms.
    D=1<<n
    W=[]
    for w in range(1<<h):
        U=cols(n,C,w)
        M=[[sum(c*U[b].get(y,0)*(-1 if y>>out&1 else 1)
                    for y,c in U[a].items()) for a in range(D)] for b in range(D)]
        V={}
        for x,z in product(range(D),repeat=2):
            c=sum(M[a^x][a]*sgn(z&a) for a in range(D))
            if c: V[x,z]=c
        W.append(V)
    out={}
    for d,x,z in product(range(1<<h),range(D),range(D)):
        c=sum(sgn(w&d)*V.get((x,z),0) for w,V in enumerate(W))
        if c:out[d,x,z]=F(c,D<<(2*h))
    return out

def rev_sectors(n,C,h,out):
    D=1<<n
    V={(0,0):{1<<out:F(1)}}
    j=h
    split=0
    for gate in reversed(C):
        kind,*s=gate
        O={}
        if kind=="H":j-=1
        for (d,x),Z in V.items():
            if kind=="H":
                b=1<<s[0]
                k=x&b
                dd=d|((1<<j) if k else 0)
                norms=sum(c*c for c in Z.values())
                children={}
                for z,c in Z.items():
                    xx=(x&~b)|(z&b)
                    zz=(z&~b)|k
                    children.setdefault(xx,{})[zz]=c*(-1 if z&k else 1)
                for xx,A in children.items():
                    assert (dd,xx) not in O
                    assert sum(c*c for c in A.values())/norms in [F(1,2),F(1)]
                    O[dd,xx]=A
                split+=len(children)==2
            elif kind=="X":
                O[d,x]={z:c*(-1 if z>>s[0]&1 else 1) for z,c in Z.items()}
            elif kind=="C":
                a,b=s
                xx=x^(((x>>a)&1)<<b)
                O[d,xx]={z^(((z>>b)&1)<<a):c for z,c in Z.items()}
            else:
                A=[]
                for a in range(D):
                    sa=monomial(a,gate)[1]*monomial(a^x,gate)[1]
                    A.append(sa*sum(sgn(a&z)*c for z,c in Z.items()))
                O[d,x]=omit({z:sum(sgn(z&a)*A[a] for a in range(D))/D for z in range(D)})
        assert sum(c*c for A in O.values() for c in A.values())==1
        V=O
    return {(d,x,z):c for (d,x),A in V.items() for z,c in A.items()},split

def xor_span(B):
    v=[0]
    for b in B:v.extend([x^b for x in v])
    return v

def support_coordinates(S):
    s0=min(S)
    pivot={}
    B=[]
    for x in S:
        y=x^s0
        while y:
            i=y.bit_length()-1
            if i not in pivot:
                pivot[i]=y
                B.append(y)
                break
            y^=pivot[i]
    vals=[x^s0 for x in xor_span(B)]
    assert set(vals)==set(S)
    return vals,len(B)

def degree(vals,dim):
    A=vals[:]
    for i in range(dim):
        for x in range(1<<dim):
            if x>>i&1:A[x]^=A[x^(1<<i)]
    return max((x.bit_count() for x,v in enumerate(A) if v),default=0)

def allowed(C):
    A=[{0}]
    for op,*ks in C:
        S=A[-1]
        if op=="H":
            i=1<<ks[0]
            S={x&~i for x in S}|{x|i for x in S}
        if op=="C":
            a,b=ks
            S={x^(((x>>a)&1)<<b) for x in S}
        A.append(S)
    return A

def retrieve(n,C,out,prune=False):
    D=1<<n
    h=sum(g[0]=="H" for g in C)
    S=allowed(C)
    V={0:{(0,1<<out):F(1)}}
    peak=1
    j=h
    passed=0
    for ix in range(len(C)-1,-1,-1):
        g=C[ix]
        kind,*ks=g
        W=defaultdict(dict)
        if kind=="H":j-=1
        for d,A in V.items():
            if kind=="H":
                b=1<<ks[0]
                for (x,z),v in A.items():
                    dd=d|((1<<j) if x&b else 0)
                    xx=(x&~b)|(z&b)
                    zz=(z&~b)|(x&b)
                    if not prune or xx in S[ix]:
                        assert (xx,zz) not in W[dd]
                        W[dd][xx,zz]=v*(-1 if x&z&b else 1)
            elif kind=="X":
                for (x,z),v in A.items():
                    if not prune or x in S[ix]:
                        W[d][x,z]=v*(-1 if z>>ks[0]&1 else 1)
            elif kind=="C":
                a,b=ks
                for (x,z),v in A.items():
                    xx=x^(((x>>a)&1)<<b)
                    zz=z^(((z>>b)&1)<<a)
                    if not prune or xx in S[ix]: W[d][xx,zz]=v
            else:
                groups=defaultdict(dict)
                for (x,z),v in A.items():groups[x][z]=v
                Z={}
                for x,group in groups.items():
                    for a in range(D):
                        v=sum(c*sgn(a&z) for z,c in group.items())
                        if v:Z[x+a*D]=v
                pts,dim=support_coordinates(Z)
                P=[monomial(p//D,g)[1]*monomial((p% D)^(p//D),g)[1]
                   for p in pts]
                deg=degree([(1-v)//2 for v in P],dim)
                if deg>2:
                    return None,ix,peak
                passed+=1
                for x in groups:
                    if prune and x not in S[ix]:continue
                    for z in range(D):
                        v=sum(Z.get(x+a*D,0)*monomial(a,g)[1]*
                              monomial(a^x,g)[1]*sgn(z&a) for a in range(D))/D
                        if v:W[d][x,z]=v
        V={d:A for d,A in W.items() if A}
        peak=max(peak,len(V))
    return {(d,x,z):v for d,A in V.items() for (x,z),v in A.items()},passed,peak

def tests():
    rnd=Random(204677)
    n=5
    F1=("D",1,3,4)
    F2=("D",0,1,2)
    G=[("H",0),F1,("H",1),F2,("H",0)]
    h=sum(g[0]=="H" for g in G)
    A,_=rev_sectors(n,G,h,0)
    B,fail,_=retrieve(n,G,0)
    assert B is None and fail==1 and len({d for d,x,z in A})==1
    B,_,_=retrieve(n,G,0,True)
    assert B=={p:v for p,v in A.items() if p[1]==0}
    assert sum(B.values())==1
    G.insert(1,("H",1))
    A,_=rev_sectors(n,G,h+1,0)
    B,fail,_=retrieve(n,G,0,True)
    assert B is None and fail==2 and len({d for d,x,z in A})==2
    assert sum(v for (d,x,z),v in A.items() if not x)==1

    local=[("H",0),("H",1),("H",1),("D",0,1,2),("H",0)]
    G=local+[tuple([g[0]]+[x+3 for x in g[1:]]) for g in local]+[
        ("C",0,6),("C",3,6)]
    A,p,k=retrieve(7,G,6,True)
    assert A is not None and p>=2 and k<=4
    assert sum(A.values())==1
    # Unpruned has four exact operator signatures, even if scalar cancellations occur.
    unpruned,_,peak=retrieve(7,G,6)
    assert len({d for d,x,z in unpruned})==peak==4
    assert {k:v for k,v in unpruned.items() if k[1]==0}==A

    pass0=pass1=0
    for _ in range(110):
        n=rnd.randrange(2,5)
        C=[]
        for j in range(rnd.randrange(5,15)):
            kind=rnd.choice(["H","H","D","D","C","X"])
            k={"C":2,"D":min(3,n),"X":1,"H":1}[kind]
            C.append((kind,*rnd.sample(range(n),k)))
        out=rnd.randrange(n)
        h=sum(g[0]=="H" for g in C)
        A,_=rev_sectors(n,C,h,out)
        for pr in [False,True]:
            B,_,peak=retrieve(n,C,out,pr)
            assert peak<=len({d for d,x,z in A})
            if B is not None:
                assert B=={k:v for k,v in A.items() if not pr or k[1]==0}
                if pr:pass1+=1
                else:pass0+=1
    return pass0,pass1

if __name__=="__main__":
    print("PASS",tests(),"normal/pruned random complete cases, plus the explicit pass/fail separations")

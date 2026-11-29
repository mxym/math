#!/usr/bin/env python3
"""Exact finite checks for sector trajectories and physical mask signatures."""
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

def path(C,a,p):
    j=0
    sig=1
    for g in C:
        if g[0]=="H":
            b=1<<g[1]
            e=(p>>j)&1
            if e and a&b:sig=-sig
            a=(a&~b)|(e<<g[1])
            j+=1
        else:
            a,t=monomial(a,g)
            sig*=t
    return a,sig

def phase_formula(n,C,h,out,d,x,z):
    c=0
    for a,p in product(range(1<<n),range(1<<h)):
        u,s=path(C,a,p)
        v,t=path(C,a^x,p^d)
        if u==v:
            c+=s*t*sgn(a&z)*(-1 if u>>out&1 else 1)
    return F(c,1<<(n+h))

def circuits():
    rng=Random(203954)
    test=count=splits=single=0
    for _ in range(90):
        n=rng.randrange(2,5)
        h=0
        C=[]
        while len(C)<rng.randrange(4,15):
            kind=rng.choice(["H","H","X","C","D","D","D"])
            if kind=="H":h+=1
            k={"H":1,"X":1,"C":2,"D":min(3,n)}[kind]
            C.append((kind,*rng.sample(range(n),k)))
        if h>7:continue
        out=rng.randrange(n)
        A=entries(n,C,h,out)
        B,s=rev_sectors(n,C,h,out)
        assert A==B
        if len({d for d,x,z in B})==1:
            single+=1
        assert sum(c*c for c in A.values())==1
        for a in range(1<<n):
            c=sum(v*sgn(z&a) for (d,x,z),v in B.items() if not x)
            U=cols(n,C,0)[a]
            assert c==F(sum(v*v*(-1 if y>>out&1 else 1) for y,v in U.items()),1<<h)
        splitkeys=list(A)
        for idx in rng.sample(splitkeys,min(8,len(splitkeys)))+[
             tuple(rng.randrange(1<<r) for r in (h,n,n)) for j in range(5)]:
            assert phase_formula(n,C,h,out,*idx)==A.get(idx,0)
            test+=1
        count+=1
        splits+=s
    assert single and splits
    # One-character family where retaining an arbitrary flip sector must still work.
    for n in (3,4,5):
        C=[("H",i) for i in range(n)]+[("D",0,1,2),("H",0)]
        A,s=rev_sectors(n,C,n+1,0)
        assert A==entries(n,C,n+1,0)
        assert len({d for d,x,z in A})==1
        assert s>0
        single+=1
    multiple=0
    for hops in [(1,), (1,2), (1,2,1)]:
        C=[('H',i) for i in hops]+[('H',i) for i in hops]+[('D',0,1,2),('H',0)]
        h=2*len(hops)+1
        A,_=rev_sectors(3,C,h,0)
        assert A==entries(3,C,h,0)
        multiple+=len({d for d,x,z in A})>1
    assert multiple>=2
    return count,test,splits,single,multiple

def majority():
    A={1:F(1)}
    n=1
    for t in range(3):
        assert max(abs(c)*F(2,5)**(d.bit_count()) for d,c in A.items())==F(2,5)/(2**t)
        if t:assert len(A)>=1<<(2*3**(t-1))
        if t==2:break
        B={}
        for i in range(3):
            B.update({d<<(n*i):c/2 for d,c in A.items()})
        for (d,a),(e,b),(f,c) in product(A.items(),repeat=3):
            B[d|(e<<n)|(f<<(2*n))]=-a*b*c/2
        assert len(B)==3*len(A)+len(A)**3
        assert sum(c*c for c in B.values())==1
        A=B
        n*=3
    return len(A)

if __name__=="__main__":
    print("PASS",circuits(),"circuits/entries/splits/single/multiple;",
          majority(),"exact depth-two majority Fourier terms")

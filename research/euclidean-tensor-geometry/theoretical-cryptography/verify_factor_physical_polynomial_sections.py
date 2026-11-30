"""Maximal low-degree binary sections and irreducible switched pivot pencils."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from random import Random

from verify_factor_fixed_affine_guard_search import affine, echelon, ix, odd, out, rank, space

def masks(n,d):
    return [sum(1<<i for i in R) for k in range(d+1)
        for R in combinations(range(n),k)]

def xor(seq):
    a=0
    for u in seq:a^=u
    return a

def apply(A,x):
    return xor(A[i] for i in ix(x))

def matrix(A,z):
    n=len(A[0])
    return [sum(out(A[i][j],z)<<i for i in range(len(A))) for j in range(n)]

def sections(A,p,t):
    M=masks(p,t); n=len(A[0]);m=len(A);k=len(M)
    equations=defaultdict(int)
    K=[0]*(n*k)
    for h,row in enumerate(A):
        for j,Q in enumerate(row):
            for ei,e in enumerate(M):
                q=j*k+ei
                for a in Q:
                    w=a|e
                    if w:equations[h,w]^=1<<q
                    else:K[q]^=1<<h
    off,V=affine(tuple((u,0) for u in equations.values() if u),n*k)
    assert not off
    result=[];basis=[]
    for v in V:
        y=apply(K,v)
        if rank(basis+[y])==len(basis):continue
        basis.append(y)
        R=[{e for ei,e in enumerate(M) if v>>(j*k+ei)&1} for j in range(n)]
        result.append(R)
    return basis,result

def verify_random():
    rng=Random(398);hist=Counter()
    P=masks(2,2)
    for k in range(60):
        m=1+k%3;n=1+(k//3)%3;p=2;t=k%2
        A=[[{q for q in P if rng.randrange(3)==0} for j in range(n)] for i in range(m)]
        if k%5==2:
            for j in range(min(m,n)):
                for i in range(m):
                    A[i][j]={0} if i==j else set()
        mat=[matrix(A,z) for z in range(4)]
        C,R=sections(A,p,t)
        cov=masks(p,t);found={0}
        for w in range(1<<(len(cov)*n)):
            outs=[]
            for z,B in enumerate(mat):
                x=sum(xor(w>>(i*len(cov)+j)&1 for j,q in enumerate(cov) if q&z==q)<<i for i in range(n))
                outs.append(apply(B,x))
            if len(set(outs))==1:
                found.add(outs[0])
        assert found==set(space(C))
        d=len(C)
        left=[affine(tuple((row,int(k==i)) for i,row in enumerate(C)),m)[0] for k in range(d)]
        def read(x):
            return sum(odd(x&row)<<i for i,row in enumerate(left))
        for z,B in enumerate(mat):
            RC=[sum(out(Q,z)<<j for j,Q in enumerate(V)) for V in R]
            assert [apply(B,q) for q in RC]==C
            b=rng.randrange(1<<m)
            sign=[1-2*rng.randrange(2) for _ in range(1<<n)]
            freq=Counter()
            S=0
            for w in range(1<<n):
                D=apply(B,w)^b
                x=w^apply(RC,read(D))
                Bx=apply(B,x)
                assert read(Bx)==read(b)
                freq[x]+=1
                if D in found:S+=sign[x]
            assert set(freq)=={x for x in range(1<<n) if read(apply(B,x))==read(b)}
            assert set(freq.values())=={1<<d}
            T=sum(sign[x] for x in range(1<<n) if apply(B,x)==b)
            assert S==(1<<d)*T
        hist[d]+=1
    # A constant section is stricter than a section of a chosen row projection.
    assert sections([[{0}],[{1}]],1,1)[0]==[]
    assert sections([[{0}]],1,1)[0]==[1]
    return dict(hist)

def mul(x,y,p):
    n=p.bit_length()-1
    z=0
    while y:
        if y&1:z^=x
        y>>=1;x<<=1
        if x>>n:x^=p
    return z

def pow(x,e,p):
    z=1
    while e:
        if e&1:z=mul(z,x,p)
        x=mul(x,x,p);e>>=1
    return z

def tr(x,d,p):
    return xor(pow(x,1<<j,p) for j in range(d))

def spread(x,d,p):
    return next(i for i in range(1,d+1) if pow(x,1<<i,p)==x)

def field_cases():
    logs=[]
    for p in (0b10011,0b100101,0b1000011):
        d=p.bit_length()-1;m=(1<<d)-1
        # For these fixed field representations, every nonzero element is a unit.
        assert all(pow(x,m,p)==1 for x in range(1,m+1))
        nu=next(x for x in range(1,m+1) if tr(x,d,p)==1 and spread(x,d,p)==d)
        mu=pow(nu,m-1,p)
        assert mul(mu,nu,p)==1
        L=lambda x:mul(mu,x,p)
        def switch(v):
            Y,X=v&m,v>>d
            y,x=X,L(Y^X)
            return y|(x<<d)
        for v in (range(1,1<<(2*d)) if d<6 else range(1,180)):
            path=[];w=v
            for j in range(2*d):path.append(w);w=switch(w)
            assert rank(path)==2*d
        cols0=[(1<<j)|(L(1<<j)<<d) for j in range(d)]+[1<<(d+j) for j in range(d)]
        cols1=[L(1<<j)<<d for j in range(d)]+[1<<j for j in range(d)]
        A=[[({0} if u>>i&1 else set())|({1} if v>>i&1 else set()) for u,v in zip(cols0,cols1)]
            for i in range(2*d)]
        C,roots=sections(A,1,1)
        assert len(C)==2*d and all(len(V)==2*d for V in roots)
        rnd=Random(p);samples=0
        for z in (0,1):
            for _ in range(80):
                a,b,c,d0=[rnd.randrange(m+1) for _ in range(4)]
                Y=a^(d0 if z else 0)
                X=d0^(0 if z else L(a))
                assert apply(matrix(A,z),Y|(X<<d))==a|(d0<<d)
                assert odd(a&c)^odd(b&d0)^odd(X&b)^odd(Y&c)^((1^z)*odd(b&L(a)))^(z*odd(c&d0))==0
                samples+=1
        logs.append((d,mu,len(C),samples))
    assert 1-(1-F(1,4))**4==F(175,256)>F(2,3)
    assert 4*F(1,16)==F(1,4)<F(1,3)
    return logs

if __name__=="__main__":
    print("largest constant output section versus exhaustive enumeration:",verify_random(),flush=True)
    print("irreducible pivot source size/multiplication element/full section/physical checks:",field_cases(),flush=True)
    print("bounded-degree physical sections: exact PASS")

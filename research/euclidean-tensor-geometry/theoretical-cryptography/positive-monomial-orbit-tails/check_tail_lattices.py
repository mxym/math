#!/usr/bin/env python3
"""Independent exact tail and modular row-space reconstruction controls."""
from fractions import Fraction as F
from math import gcd,lcm
from itertools import product


def mm(A,B,q=None):
    C=[tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A]
    return C if q is None else [tuple(x%q for x in row) for row in C]


def I(s):
    return [tuple(int(i==j) for j in range(s)) for i in range(s)]


def pw(A,n,q=None):
    X=I(len(A))
    while n:
        if n&1:
            X=mm(X,A,q)
        n//=2
        if n:
            A=mm(A,A,q)
    return X


def stacks(T,W,a,P,q=None):
    s=len(T)
    Q=pw(T,P,q)
    D=[tuple((x-y if q is None else (x-y)%q) for x,y in zip(z,w))
       for z,w in zip(Q,I(s))]
    E=mm(mm(W,pw(T,s+a,q),q),D,q)
    out=[]
    # The two factors commute, so E is advanced by the same progression step.
    for _ in range(s):
        out+=E
        E=mm(E,Q,q)
    return out


def rref(A,q=None):
    A=[list(map(F,row)) for row in A] if q is None else [list(row) for row in A]
    r=0
    for j in range(len(A[0])):
        k=next((k for k in range(r,len(A)) if A[k][j]),None)
        if k is None:
            continue
        A[r],A[k]=A[k],A[r]
        d=A[r][j]
        A[r]=[x/d for x in A[r]] if q is None else [(x*pow(d,-1,q))%q for x in A[r]]
        for k,row in enumerate(A):
            if k==r or not row[j]:
                continue
            c=row[j]
            z=[x-c*y for x,y in zip(row,A[r])]
            A[k]=z if q is None else [x%q for x in z]
        r+=1
    return tuple(tuple(row) for row in A[:r])


def rec(x,p,H):
    a,b=p,x
    u,v=0,1
    while b>H:
        n=a//b
        a,b=b,a-n*b
        u,v=v,u-n*v
    if v and abs(v)<=H and gcd(b,v)==1 and (b-x*v)%p==0:
        return F(b,v)
    if x==0:
        return F(0)
    raise ValueError((x,p,H))


def test_rank():
    s=3
    W=[(1,2,4)]
    # Matrix 2 times the swap (12) plus all ones, eigenvalues 5,+2,-2.
    T=[(1,3,1),(3,1,1),(1,1,3)]
    v0=W[0]
    v1=(v0[1],v0[0],v0[2])
    expected=[rref([(1,1,1),v0]),rref([(1,1,1),v1])]
    assert expected[0]!=expected[1]
    checks=largest=0
    for P,a in product((2,4,6,50,600),range(9)):
        R=stacks(T,W,a,P)
        largest=max(largest,max(abs(c).bit_length() for row in R for c in row))
        assert rref(R)==expected[(s+a)%2]
        checks+=1
    # Positive singular case. The equal rows of B put the orbit onto a
    # diagonal subtorus after the first step, even though x initially is off it.
    B=[(2,1),(2,1)]
    Td=list(zip(*B))
    assert rref(stacks(Td,[(2,3)],0,2))==((F(1),F(1)),)
    assert (2,3)[0]!=(2,3)[1]
    P=lcm(*range(1,2*s**4+1))
    a0=[0,1,2,37,P//2,P-2,P-1]
    good=bad=recons=0
    for a in a0:
        err=rref(stacks(T,W,a,P,3),3)
        assert len(err)<2       # 5^P=2^P=(-2)^P=1 modulo 3.
        bad+=1
        for p in (1000003,1000000007,1000000009):
            if pow(2,P,p) in (1,pow(5,P,p)) or pow(5,P,p)==1:
                continue
            md=rref(stacks(T,W,a,P,p),p)
            ans=tuple(tuple(rec(x,p,500) for x in row) for row in md)
            assert ans==expected[(s+a)%2]
            recons+=sum(map(len,ans))
            good+=1
    return checks,largest,P.bit_length(),good,bad,recons


def test_components():
    cases=total=0
    for sizes in [(2,3),(2,3,5),(2,3,5,7),(3,5,7,11)]:
        s=sum(sizes)
        perm=[]
        k=0
        for d in sizes:
            perm+=list(range(k+1,k+d))+[k]
            k+=d
        T=[tuple(1+(j==perm[i]) for j in range(s)) for i in range(s)]
        v=tuple(range(1,s+1))
        original=v
        N=lcm(*sizes)
        gauges=set()
        for a in range(N):
            gauges.add(tuple(x-v[0] for x in v))
            if a<8:
                n=a
                A=mm(T,pw(T,n))
                z=mm(A,[tuple([j]) for j in original])
                vv=tuple(v[j] for j in perm)
                assert tuple(z[j][0]-z[0][0] for j in range(s))==tuple(x-vv[0] for x in vv)
            v=tuple(v[j] for j in perm)
        assert v==original and len(gauges)==N
        total+=N;cases+=1
    return cases,total



def test_gauges():
    from random import Random
    rng=Random(144)
    # Roots 2 and 1 with genuine Jordan parts, an order-four
    # rotation block, and a killed zero eigenvalue.
    J=[(2,1,0,0,0,0,0),(0,2,0,0,0,0,0),
       (0,0,1,1,0,0,0),(0,0,0,1,0,0,0),
       (0,0,0,0,0,-1,0),(0,0,0,0,1,0,0),
       (0,0,0,0,0,0,0)]
    s=len(J)
    K=[tuple(x if 4<=i<=5 and 4<=j<=5 else int(i==j)
             for j,x in enumerate(row)) for i,row in enumerate(J)]
    diag=tuple(0 if i in (0,1,6) else 1 for i in range(s))
    cut=[tuple(diag[i] if i==j else 0 for j in range(s)) for i in range(s)]
    cases=cols=short=long=0
    for t in range(32):
        q=[list(row) for row in I(s)]
        inv=[list(row) for row in I(s)]
        for k in range(16):
            i,j=rng.sample(range(s),2); z=rng.choice([-2,-1,1,2])
            q[i]=[x+z*y for x,y in zip(q[i],q[j])]
            for r in inv:r[j]-=z*r[i]
        assert mm(q,inv)==I(s)
        T=mm(mm(q,J),inv)
        A0=(1,0,1,0,t%2,0,1)
        A1=(0,1,0,1,0,t%2,1)
        W=mm([A0,A1],inv)
        # A genuine nonconstant observed part remains, but the
        # surviving constants do not inherit its large powers.
        P=4*(1+t%3)
        signatures=[]
        for a in range(P):
            r=rref(stacks(T,W,a,P))
            piv=[next(j for j,x in enumerate(row) if x) for row in r]
            U=[]
            for j in range(s):
                if j in piv:continue
                v=[F(0)]*s;v[j]=F(1)
                for k,i in enumerate(piv):v[i]=-r[k][j]
                den=lcm(*(x.denominator for x in v))
                U.append(tuple(int(x*den) for x in v))
            U=list(zip(*U))
            exact=mm(mm(W,pw(T,s+a)),U)
            normalized=mm(mm(mm(mm(mm(W,q),cut),pw(K,(s+a)%4)),inv),U)
            assert exact==normalized
            signatures.append((r,tuple(exact)))
            cols+=len(U[0])
        d=P
        for p in (2,3):
            while d%p==0 and signatures[d//p]==signatures[0]:
                d//=p
        assert d==len(set(signatures)) and d==(4 if t%2 else 1)
        short+=d==1;long+=d==4;cases+=1
    return cases,cols,short,long

if __name__=="__main__":
    print("Exact sampled tails / max written bits / huge period bits / modular good and bad / reconstructed coordinates:",
          *test_rank())
    print("Positive matrices with entries 1 or 2 / distinct diagonal-coset components:",*test_components())

    print("Gauge panels / exact exponent columns / periods one and four:",*test_gauges())

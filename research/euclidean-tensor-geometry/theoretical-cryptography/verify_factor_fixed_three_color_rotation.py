"""Exact certificate for native timing rotations on the canonical fixed-three sector."""
from collections import Counter
from itertools import product
from math import comb
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")

N=512
row=[tuple(3*r+c for c in range(3)) for r in range(3)]
col=[tuple(3*r+c for r in range(3)) for c in range(3)]
diag=[tuple(3*r+(j-r)%3 for r in range(3)) for j in range(3)]
S=tuple(3*((-i-j)%3)+i for i in range(3) for j in range(3))


def perm(x,P):
    return sum(1<<P[j] for j in range(9) if x>>j&1)


def canon(M):
    return {tuple(sorted(T)) for T in M}


def bank_relabel(M,P):
    return canon(tuple(tuple(P[i] for i in T) for T in M))


def orbits():
    G=[tuple(3*((a*i+b)%3)+(a*j+c)%3 for i in range(3) for j in range(3))
       for a in [1,2] for b,c in product(range(3),repeat=2)]
    assert len(set(G))==18
    for P in G:
        assert all(bank_relabel(M,P)==canon(M) for M in (row,col,diag))
    assert [bank_relabel(M,S) for M in (row,col,diag)]==list(map(canon,(col,diag,row)))
    seen=set()
    O=[]
    for x in range(N):
        if x not in seen:
            z=sorted({perm(x,P) for P in G})
            seen.update(z)
            O.append(z)
    assert Counter(map(len,O))=={1:2,3:8,9:22,18:16}
    return O


def walsh(a):
    a=a[:]
    step=1
    while step<len(a):
        for j in range(0,len(a),2*step):
            for k in range(j,j+step):
                x,y=a[k],a[k+step]
                a[k],a[k+step]=x+y,x-y
        step*=2
    return a


def sign(M):
    E=[sum(1<<i for i in T) for T in M]
    return [(-1)**sum(x&t==t for t in E) for x in range(N)]


def mul(A,B):
    C=list(zip(*B))
    return [[sum(x*y for x,y in zip(a,b)) for b in C] for a in A]


def matrix(O,rng):
    d=sign(row)
    H=[[sum((-1)**(perm(U[0],S)&y).bit_count()*d[y] for y in V)
        for V in O] for U in O]
    s=list(map(len,O))
    assert all(sum(a*b*u for a,b,u in zip(A,B,s))==N*s[i]*(i==j)
               for i,A in enumerate(zip(*H)) for j,B in enumerate(zip(*H)))
    for _ in range(12):
        v=[rng.randrange(-5,6) for _ in O]
        full=[0]*N
        for a,q in zip(v,O):
            for x in q:
                full[x]=d[x]*a
        w=walsh(full)
        for U,q in zip(H,O):
            assert all(w[perm(x,S)]==sum(a*b for a,b in zip(U,v)) for x in q)
    return H


def charpoly(A):
    """Ascending integer coefficients; Newton identities over exact traces."""
    r=len(A)
    P=A
    tr=[0]
    for i in range(r):
        tr.append(sum(P[j][j] for j in range(r)))
        if i+1<r:
            P=mul(P,A)
    c=[1]
    for i in range(1,r+1):
        q,rem=divmod(-sum(c[i-j]*tr[j] for j in range(1,i+1)),i)
        assert rem==0
        c.append(q)
    return c[::-1]


def evalpoly(p,x,mod=0):
    v=0
    for a in reversed(p):
        v=a+v*x
        if mod:
            v%=mod
    return v


def det_at_mod(A,x,p):
    B=[[(x*(i==j)-a)%p for j,a in enumerate(row)] for i,row in enumerate(A)]
    prod=1
    for j in range(len(B)):
        k=next((i for i in range(j,len(B)) if B[i][j]),None)
        if k is None:
            return 0
        if k!=j:
            prod=-prod
            B[j],B[k]=B[k],B[j]
        v=B[j][j]
        prod=prod*v%p
        inv=pow(v,-1,p)
        L=B[j]
        for i in range(j+1,len(B)):
            b=B[i]
            c=b[j]*inv%p
            B[i][j:]=[(s-c*t)%p for s,t in zip(b[j:],L[j:])]
    return prod%p


def divlinear(B,a):
    q=[0]*(len(B)-1)
    for k in range(len(B)-1,0,-1):
        q[k-1]=B[k]+(a*q[k] if k<len(q) else 0)
    return q,B[0]+a*q[0]


def trace_poly(B):
    for _ in range(10):
        B,rem=divlinear(B,N)
        assert rem==0
    assert len(B)==39 and evalpoly(B,N)!=0
    R=B[:]
    f=[0]*20
    for j in range(19,-1,-1):
        a=R[19+j]
        f[j]=a
        for k in range(j+1):
            R[19+j-2*k]-=a*comb(j,k)*N**(2*k)
    assert not any(R) and f[-1]==1 and f[-2]==4800
    return f


def trim(a,p):
    a=[x%p for x in a]
    while a and not a[-1]:
        a.pop()
    return a


def rem(a,b,p):
    a=trim(a,p)
    d=pow(b[-1],-1,p)
    while len(a)>=len(b):
        k=len(a)-len(b)
        c=a[-1]*d%p
        for j,x in enumerate(b):
            a[j+k]=(a[j+k]-c*x)%p
        while a and not a[-1]:
            a.pop()
    return a


def gcd(a,b,p):
    a,b=trim(a,p),trim(b,p)
    while b:
        a,b=b,rem(a,b,p)
    return a


def pmul(a,b,f,p):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return rem(out,f,p)


def ppow(a,k,f,p):
    b=[1]
    while k:
        if k&1:
            b=pmul(b,a,f,p)
        if k>1:
            a=pmul(a,a,f,p)
        k//=2
    return b


def minusX(a):
    t=a[:]+[0]*max(0,2-len(a))
    t[1]-=1
    return t


def verify():
    rng=Random(2026120104)
    O=orbits()
    B=matrix(O,rng)
    A=mul(B,B)
    cp=charpoly(A)
    for p in (1009,1013,1019,1021):
        for j in range(4):
            z=rng.randrange(p)
            assert evalpoly(cp,z,p)==det_at_mod(A,z,p)
    f=trace_poly(cp)
    # Degree 19 is prime. Frobenius tests imply irreducibility over F_101:
    # no linear factors, and every irreducible factor has degree dividing 19.
    g=[0,1]
    for t in range(19):
        g=ppow(g,101,f,101)
        if t==0:
            assert len(gcd(f,minusX(g),101))==1
    assert g==[0,1]
    dp=[j*x for j,x in enumerate(f) if j]
    assert len(gcd(f,dp,23))==1
    a,b=evalpoly(f,2*N),evalpoly(f,-2*N)
    assert a%23==0 and a%23**2!=0 and b%23!=0
    assert a//2**160==23*41*6163607 and a%2**160==0 and b==-9*2**160
    assert sum(x*y for x,y in zip(sign(row),sign(col)))==176
    assert sum(x*y for x,y in zip(sign(row),sign(diag)))==176
    v=walsh([a*b for a,b in zip(walsh(sign(row)),sign(col))])
    assert sum(x*x for x in v)==N**3
    S2=tuple(S[S[j]] for j in range(9))
    assert all(128*sum(v[x]*v[perm(x,P)] for x in range(N))==41*N**3 for P in (S,S2))
    print("invariant sector",len(O),"weighted orthogonality and 12 physical local checks")
    print("trace degree",len(f)-1,"monic next coefficient",f[-2],"16 determinant controls")
    print("mod101 Frobenius irreducibility; at23 squarefree with one odd radicand")
    print("one- and two-bank state overlaps after nontrivial color rotation: 11/32, 41/128")
    print("No frozen circuit, timed recurrence, or practical error bound claimed.")


if __name__=="__main__":
    verify()

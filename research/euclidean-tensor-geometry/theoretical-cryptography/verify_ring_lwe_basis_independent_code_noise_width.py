#!/usr/bin/env python3
"""Small synthetic checks of the block entropy, transfer and split allocation."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import combinations, permutations, product
from math import log, prod
from random import Random

rng=Random(95313)


def rank(A,q):
    A=[list(r) for r in A]
    if not A:return 0
    cnt=0
    for i in range(len(A[0])):
        k=next((j for j in range(cnt,len(A)) if A[j][i]%q),None)
        if k is None:continue
        A[cnt],A[k]=A[k],A[cnt]
        z=pow(A[cnt][i],-1,q)
        A[cnt]=[(v*z)%q for v in A[cnt]]
        for j in range(cnt+1,len(A)):
            z=A[j][i]
            A[j]=[(x-z*y)%q for x,y in zip(A[j],A[cnt])]
        cnt+=1
    return cnt


def block(U,I,J):return [[U[i][j] for j in J] for i in I]


def vec(A,x,q):
    return tuple(sum(s*t for s,t in zip(row,x))%q for row in A)


def mul(A,B,q):
    return [[sum(s*t for s,t in zip(a,b))%q for b in zip(*B)] for a in A]


def inv(A,q):
    n=len(A)
    M=[list(x)+[int(i==j) for j in range(n)] for i,x in enumerate(A)]
    for j in range(n):
        c=next(k for k in range(j,n) if M[k][j]%q)
        M[j],M[c]=M[c],M[j]
        z=pow(M[j][j],-1,q)
        M[j]=[(z*x)%q for x in M[j]]
        for k in range(n):
            if j==k:continue
            z=M[k][j]
            M[k]=[(x-z*y)%q for x,y in zip(M[k],M[j])]
    return [r[n:] for r in M]


def norm(w):
    return [F(x,sum(w)) for x in w]


def H(nu):
    return -sum(float(v)*log(float(v)) for v in nu if v)


def noise_table(q,d):
    return [norm([8+rng.randrange(12)]+[1+rng.randrange(6) for _ in range(q-1)])
            for _ in range(d)]


def marg(A,points,weights,q):
    out=defaultdict(F)
    for x,w in zip(points,weights):
        out[vec(A,x,q)]+=w
    return H(out.values())


def draw(q,d,rows=None):
    rows=d if rows is None else rows
    while True:
        A=[[rng.randrange(q) for _ in range(d)] for _ in range(rows)]
        if rank(A,q)==rows:return A


def entropy_tests():
    cnt=0
    for q,d in ((3,3),(3,4),(5,3)):
        E=tuple(range(d))
        allx=list(product(range(q),repeat=d))
        for _ in range(14):
            pp=noise_table(q,d)
            HH=[H(p) for p in pp]
            floor=min(q*min(p) for p in pp)
            dmin=min(log(q)-h for h in HH)
            gamma=float(floor)*dmin
            w=[prod(p[i] for p,i in zip(pp,x)) for x in allx]
            M=draw(q,d)
            m=rng.randrange(1,d)
            Q=draw(q,d,rows=m)
            G=[[z%q for z in a] for a in zip(*Q)] # image generator
            GM=mul(M,G,q)
            choices=[(E[:j],E[j:]) for j in range(1,d)]
            choices.append((E[:1],E[1:2],E[2:]))
            for S in choices:
                lens=[len(x) for x in S]
                found=False
                for Pperm in permutations(E):
                    P=[]; j=0
                    for length in lens:
                        P.append(Pperm[j:j+length])
                        j+=length
                    if all(rank(block(M,S0,P0),q)==len(S0) for S0,P0 in zip(S,P)):
                        found=True
                        break
                assert found
                lhs=rhs=loss=I=0.
                for S0,P0 in zip(S,P):
                    complement=tuple(i for i in E if i not in P0)
                    cross=rank(block(M,S0,complement),q)
                    hs=marg([M[i] for i in S0],allx,w,q)
                    assert hs+2e-10>=sum(HH[i] for i in P0)+gamma*cross
                    loss+=cross
                    I+=hs
                    lhs+=rank([GM[i] for i in S0],q)
                    rhs+=rank([G[i] for i in P0],q)
                    cnt+=1
                assert I-sum(HH)+2e-10>=gamma*loss
                assert lhs+loss>=rhs
                assert lhs+(I-sum(HH))/gamma+1e-8>=rhs
    return cnt


def transfers():
    count=0
    for q,d in ((3,3),(5,3),(3,4)):
        points=list(product(range(q),repeat=d))
        E=tuple(range(d))
        for _ in range(14):
            pp=noise_table(q,d)
            w=[prod(p[i] for p,i in zip(pp,x)) for x in points]
            N=draw(q,d); T=draw(q,d); M=mul(T,N,q)
            for j in range(1,d):
                L,R=E[:j],E[j:]
                cost=rank(block(T,L,R),q)+rank(block(T,R,L),q)
                Id=[[int(i==j) for j in E] for i in E]
                RL=rank([Id[i] for i in L]+[T[i] for i in L],q)
                RR=rank([Id[i] for i in R]+[T[i] for i in R],q)
                assert RL+RR-d==cost
                left=sum(marg([M[i] for i in S],points,w,q) for S in (L,R))
                right=sum(marg([N[i] for i in S],points,w,q) for S in (L,R))
                assert left<=right+cost*log(q)+1e-10
                count+=1
    return count


def split_allocation():
    q=5;n=2;k=2;l=3
    slots=tuple(range(n*k))
    E=tuple(range(n*l))
    # Split roots of X^2+1 are 2,3; use rows from transpose of inverse eval.
    B=[list(x) for x in zip(*inv([[1,2],[1,3]],q))]
    okay=0
    for mask in range(1,1<<(n*l)):
        P=[tuple(j for j in range(n) if mask>>(n*i+j)&1) for i in range(l)]
        m=min(n*k,sum(map(len,P)))
        for choice in product(range(l+1), repeat=n*k):
            S=[tuple(i for i in slots if choice[i]==j) for j in range(l)]
            if sum(map(len,S))!=m:continue
            R0=[tuple(i%n for i in s) for s in S]
            if not all(rank(block(B,r,p),q)==len(r) for r,p in zip(R0,P)):
                continue
            J=[]
            for r,p in zip(R0,P):
                J.append(next(t for t in combinations(p,len(r))
                              if rank(block(B,r,t),q)==len(r)))
            break
        else:raise AssertionError(mask)
        rflat=tuple(i for s in S for i in s)
        mat0=[[rng.randrange(q) for _ in slots] for i in range(l)]
        def build(diag):
            mat=[row[:] for row in mat0]
            pos=0
            for i,s in enumerate(S):
                for j in s:
                    mat[i][j]=diag[pos]
                    pos+=1
            out=[[] for _ in range(m)]
            for i,(a,p,r) in enumerate(zip(S,J,R0)):
                if not a:continue
                D=[[mat[i][j]*B[j%n][b]%q for b in p] for j in rflat]
                W=mul(D,inv(block(B,r,p),q),q)
                for j,row in enumerate(W):out[j]+=row
            return out
        X=build([0]*m)
        for r in range(m):
            Y=build([int(r==i) for i in range(m)])
            assert all((Y[i][j]-X[i][j])%q==int(i==j==r)
                       for i,j in product(range(m),repeat=2))
            okay+=1
    return okay


if __name__=="__main__":
    print("PASS block entropy / basis transfer / replicated split pivots =",
          entropy_tests(),transfers(),split_allocation())

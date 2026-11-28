#!/usr/bin/env python3
"""Exact checks for the four/eight-H global-gap addendum."""
from fractions import Fraction as Q
from random import Random
from itertools import product

if not __debug__:
    raise RuntimeError("These exact checks require normal, non-optimized Python.")


def zeros(n,m=None):
    if m is None:
        m=n
    return [[Q(0)]*m for _ in range(n)]


def ident(n):
    A=zeros(n)
    for i in range(n):
        A[i][i]=Q(1)
    return A


def mv(A,x):
    return [sum(v*w for v,w in zip(r,x) if v and w) for r in A]


def mat(A,B):
    BT=list(zip(*B))
    return [mv(BT,x) for x in A]


def gram(B):
    return mat(list(zip(*B)),B)


def quadratic(A,x):
    return sum(u*v for u,v in zip(x,mv(A,x)))


def psd(A):   
    # Exact zero-pivot-aware Schur PSD test, no numerical eigenvalues.
    R=[v[:] for v in A]
    while R:
        if any(R[i][i]<0 for i in range(len(R))):
            return False
        j=next((i for i in range(len(R)) if R[i][i]>0),None)
        if j is None:
            return not any(v for r in R for v in r)
        s=[i for i in range(len(R)) if i!=j]
        R=[[R[u][v]-R[u][j]*R[j][v]/R[j][j] for v in s] for u in s]
    return True


def shift(A,c,s=1):
    return [[s*x+(c if i==j else 0) for j,x in enumerate(r)] for i,r in enumerate(A)]


def dilation(B):
    n,m=len(B),len(B[0])
    R=zeros(n+m)
    for i,j in product(range(n),range(m)):
        R[i][n+j]=R[n+j][i]=B[i][j]
    return R


def four_h():
    rng=Random(4266703)
    cases=0
    for _ in range(120):
        U=ident(8)
        for t in range(4):
            rng.shuffle(U)                      # a basis permutation
            axis=1<<rng.randrange(3)
            for i in range(8):
                if i & axis:
                    continue
                j=i^axis
                a,b=U[i],U[j]
                U[i]=[c+d for c,d in zip(a,b)]
                U[j]=[c-d for c,d in zip(a,b)]
        assert gram(U)==shift(zeros(8),16)
        ins=rng.sample(range(8),rng.randrange(1,6))
        accept=rng.sample(range(8),rng.randrange(1,8))
        reject=[r for r in range(8) if r not in accept]
        B=[[U[i][j] for j in ins] for i in accept]
        C=[[U[i][j] for j in ins] for i in reject]
        GB,GC=gram(B),gram(C)
        assert all(GB[i][j]+GC[i][j]==16*(i==j) for i,j in product(range(len(ins)),repeat=2))
        for D,G in [(dilation(B),GB),(dilation(C),GC)]:
            assert psd(shift(D,2))==psd(shift(D,2,-1))
            assert psd(shift(D,2,-1))==psd(shift(G,4,-1))
        cases+=1
    return cases


def negproj(p,minus):
    d=len(p)
    E=zeros(d)
    for i,j in enumerate(p):
        assert p[j]==i
        E[i][i]+=Q(1,2)
        E[i][j]-=Q(-1 if i in minus else 1,2)
        if i in minus:
            assert i==j
    return E


def signed_measurements():
    rng=Random(2532286)
    checks=0
    for n in range(2,18):
        for q in range(10):
            p=list(range(n))
            labels=list(range(n))
            rng.shuffle(labels)
            for i in range(q%((n//2)+1)):
                a,b=labels[2*i:2*i+2]
                p[a],p[b]=b,a
            minus={i for i in range(n) if p[i]==i and rng.randrange(2)}
            # Amplitudes of the flag-1 branch after the real H–swap–H
            # (two factors sqrt(2) cancel) and the fixed-point XOR:
            B=zeros(n)
            for i in range(n):
                if i in minus:
                    B[i][i]=1
                else:
                    B[i][i]+=Q(1,2)
                    B[p[i]][i]-=Q(1,2)
            assert gram(B)==negproj(p,minus)
            checks+=1
    return checks


def eight_h():
    rng=Random(6811616)
    cases=0
    for a in range(1,5):
        nt=1<<a
        m=2*nt
        r=2*a
        N=m+(r+1)+1
        extra=N-1
        for _ in range(12):
            steps=[rng.randrange(2) for t in range(nt-1)]
            start=rng.randrange(2)
            win=rng.randrange(2)
            path=[start]
            for k in steps:
                path.append(k^path[-1])
            p0=list(range(N))
            p1=list(range(N))
            for t,k in enumerate(steps):
                P=p0 if t%2==0 else p1
                for state in (0,1):
                    x,y=2*t+state,2*(t+1)+(state^k)
                    P[x],P[y]=y,x
            minus1={start^1,2*(nt-1)+(win^1)}
            assert all(p1[i]==i for i in minus1|{start})
            old0,old1=negproj(p0[:m],set()),negproj(p1[:m],minus1)
            E=[[i+j for i,j in zip(u,v)] for u,v in zip(old0,old1)]
            p1[start],p1[m]=m,start
            for t in range(r):
                P=p0 if t%2==0 else p1
                x,y=m+t,m+t+1
                assert P[x]==x and P[y]==y
                P[x],P[y]=y,x
            L0,L1=negproj(p0,{extra}),negproj(p1,minus1)
            L=[[i+j for i,j in zip(u,v)] for u,v in zip(L0,L1)]
            L[start][start]-=Q(1,4)
            for j in range(m,m+r+1):
                L[j][j]+=Q(1,4)
            assert L[extra][extra]==1 and sum(bool(x) for x in L[extra])==1
            assert L[:m]==[
                [E[i][j]+Q(i==j==start,4) for j in range(m)]+
                [-Q(i==start,2)]+[Q(0)]*(r+1)
                for i in range(m)]
            for x,y in product(range(r+1),repeat=2):
                assert L[m+x][m+y]== (
                    (Q(3,4) if x==r else Q(5,4)) if x==y
                    else -Q(1,2) if abs(x-y)==1 else 0)
            g=Q(4,3)
            for j in range(r):
                g=1/(Q(5,4)-g/4)
            delta=Q(1,2*nt*nt)
            eta=(g-1)/4
            assert 0<eta<delta
            S=[row[:] for row in E]
            S[start][start]-=eta
            h=[Q(0)]*m
            for i,b in enumerate(path):
                h[2*i+b]=1
            if path[-1]==win:
                assert mv(E,h)==[0]*m and quadratic(S,h)<0
            else:
                assert psd(shift(E,-delta)) and psd(S)
            # Exact weighted mixture on the whole extended state.
            M=shift(L,Q(1,4),Q(-1,16))
            for i,j in product(range(N),repeat=2):
                term=Q(7,64)*(i==j)
                term+=Q(1,16)*(2*(i==j)-L0[i][j]-L1[i][j])
                term+=Q(1,64)*((i==j)-(i==j and m<=i<m+r+1)+(i==j==start))
                assert term==M[i][j]
            cases+=1
    return cases


def main():
    a,b,c=four_h(),signed_measurements(),eight_h()
    assert (a,b,c)==(120,160,48)
    print("PASS",a,"four-H dilations;",b,"signed involution measurements;",
          c,"eight-H mixed clocks")


if __name__=="__main__":
    main()

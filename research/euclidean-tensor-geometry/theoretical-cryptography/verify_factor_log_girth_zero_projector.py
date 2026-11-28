#!/usr/bin/env python3
"""Exact finite replay for the pendant congruence and the zero-mass scale."""
from fractions import Fraction as Q
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O.")

def zero(n,m):
    return [[Q(0)]*m for i in range(n)]

def mat(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]

def transpose(A):
    return [list(row) for row in zip(*A)]

def rank(A):
    m=len(A); n=len(A[0])
    A=[row[:] for row in A]
    k=0
    for j in range(n):
        r=next((i for i in range(k,m) if A[i][j]),None)
        if r is None: continue
        A[k],A[r]=A[r],A[k]
        for i in range(k+1,m):
            c=A[i][j]/A[k][j]
            if not c: continue
            for l in range(j,n): A[i][l]-=c*A[k][l]
        k+=1
        if k==m: break
    return k

def pendant_replay():
    rng=Random(5455)
    count=0
    for n in range(2,13):
        for t in range(24):
            adj=zero(n,n)
            for j in range(n-1):
                v=rng.choice((0,1,1,2,-1,-2))
                adj[j][j+1]=adj[j+1][j]=Q(v)
            U=[j for j in range(n) if rng.randrange(2)]
            D=[j for j in range(n) if j not in U]
            if not U or not D: continue
            n0,n1=len(U),len(D)
            w=[Q(rng.choice((2,3))) for j in D]
            B=[[adj[j][k] for k in U] for j in U]
            E0=[[adj[j][k] for k in D] for j in U]
            M=[[adj[j][k] for k in D] for j in D]
            F=zero(2*n1,2*n1); Fi=zero(2*n1,2*n1)
            for i in range(n1):
                for j in range(n1):
                    F[i][j]=M[i][j]
                    Fi[n1+i][n1+j]=-M[i][j]/(w[i]*w[j])
                F[i][n1+i]=F[n1+i][i]=w[i]
                Fi[i][n1+i]=Fi[n1+i][i]=1/w[i]
            ident=lambda n:[[Q(i==j) for j in range(n)] for i in range(n)]
            assert mat(F,Fi)==ident(2*n1)
            E=[row+[Q(0)]*n1 for row in E0]
            C=mat(E,Fi)
            assert mat(C,transpose(E))==zero(n0,n0)
            dim=n0+2*n1
            diag=[row+[Q(0)]*(2*n1) for row in B]
            diag += [[Q(0)]*n0+row for row in F]
            T=ident(dim)
            for i,row in enumerate(C):
                T[i][n0:]=row
            actual=[row+E[i] for i,row in enumerate(B)]
            actual += [row+F[i] for i,row in enumerate(transpose(E))]
            assert actual==mat(mat(T,diag),transpose(T))
            assert rank(actual)==rank(B)+2*n1
            count+=1
    return count

def barrier(T):
    m,z=4,1
    while z<T+1: z*=4; m+=1
    return m

def clock(T,m,unsigned):
    # Entries are squared edge weights.
    return [1,2,1,1,1,2]*m+[1,1]+[4 if unsigned else 2,1,1]*T+[1]

def check_runs():
    rng=Random(897)
    checks=0; rows=0
    for T in list(range(1,121))+[127,254,255,256,257,1023,1024,3300]:
        m=barrier(T)
        assert 4**m<=1024*(T+1)
        for unsigned in (False,True):
            a=clock(T,m,unsigned)
            w=a+a[::-1]
            p=0; lo=hi=0
            for i,x in enumerate(w):
                p+=((x.bit_length()-1)*(1 if i%2==0 else -1))
                lo=min(lo,p); hi=max(hi,p)
            assert hi-lo<=4*m+4
            # Directly check inverse entries on consecutive runs, allowing either
            # parity of the run's first vertex.
            for r in range(6):
                left=rng.randrange(len(w))
                run=w[left:left+rng.randrange(1,1+min(24,len(w)-left))]
                q=(len(run)+1)//2
                for j in range(q):
                    z=Q(1,run[2*j])
                    for i in range(j,q):
                        if i>j: z*=Q(run[2*i-1],run[2*i])
                        assert z<=2**(4*m+4)
                        rows+=1
            checks+=1
    return checks,rows

def atom_scale():
    ms=[]
    for r in range(200):
        w2=[2]*r+[4]+[2]*r
        v=Q(1,w2[0]); root2=v
        for i in range(1,r+1):
            v*=Q(w2[2*i-1],w2[2*i])
            root2+=v
        j=r//2
        expected=Q(3*j+1,4) if r%2==0 else Q(3*(j+1),2)
        assert root2==expected
        W=1+3*root2
        assert W>=1 and W<=3*(r+1)
        ms.append(W)
    assert ms[7]==19 and ms[8]==Q(43,4)
    return len(ms)

if __name__=="__main__":
    assert Q(1,324)-Q(2,10**4)>Q(1,400)
    assert 1024>17**2
    a=pendant_replay()
    b,c=check_runs()
    p=atom_scale()
    print("PASS locally gapped zero-projector: pendant congruences, clock types, run entries, chain atom scales:",a,b,c,p)

#!/usr/bin/env python3
"""Exact checks of the two affine-pencil reductions and the skew example."""
import random
from fractions import Fraction as Q

def rref(A,n=None):
    R=[list(map(Q,a)) for a in A]
    n=(len(R[0]) if R else 0) if n is None else n
    base=[]
    for j in range(n):
        h=len(base)
        i=next((k for k in range(h,len(R)) if R[k][j]),None)
        if i is None:
            continue
        R[i],R[h]=R[h],R[i]
        b=R[h][j]; R[h]=[a/b for a in R[h]]
        for i in range(len(R)):
            if i!=h and R[i][j]:
                b=R[i][j];R[i]=[a-b*c for a,c in zip(R[i],R[h])]
        base.append(j)
    return R,base

def rank(A):
    return len(rref(A)[1])

def kernel(A,n):
    R,base=rref(A,n)
    K=[]
    for j in range(n):
        if j not in base:
            a=[Q(0)]*n; a[j]=Q(1)
            for i,k in enumerate(base):
                a[k]=-R[i][j]
            K.append(a)
    return K

def rem_Z(f,c):
    n=len(c); x=list(f)+[Q(0)]*max(0,n-len(f))
    for j in range(len(x)-1,n-1,-1):
        phi=x[j]
        for k in range(n):
            x[j-n+k]-=c[k]*phi
    return x[:n]

def rows_from_cols(M):
    return list(map(list,zip(*M)))

def reverse():
    rng=random.Random(1445); panels=0; ranks=0; rankdrops=0
    for r in range(1,5):
        for v in range(1,5):
            for _ in range(10):
                A=[[[rng.randrange(-2,3) for j in range(r)] for i in range(r)]
                    for k in range(v+1)]
                L=[sum([A[k][i] for k in range(v+1)],[]) for i in range(r)]
                V=kernel(L,r*(v+1))
                W=[[[0] for i in range(r)]+[[0]*j+[1]] for j in range(v)]
                Pol=[[[z[k*r+i] for k in range(v+1)] for i in range(r)]+[[0]]
                      for z in V]+W
                # Each coordinate is multiplied by t to normalize the matrix.
                Pol=[[[0]+a for a in Z] for Z in Pol]
                for _ in range(4):
                    c=[rng.choice((-3,-2,-1,1,2,3)) for j in range(v)]
                    R=rows_from_cols([sum([rem_Z(f,c) for f in Z],[]) for Z in Pol])
                    S=[[A[v][i][j]+sum(c[k]*A[k][i][j] for k in range(v))
                        for j in range(r)] for i in range(r)]
                    assert len(Pol)-rank(R)==r-rank(S)
                    ranks+=1;rankdrops+=rank(S)<r
                if v>1:
                    low=[-2]+[0]*(v-2)
                    R=rows_from_cols([sum([rem_Z(f,low) for f in Z],[]) for Z in Pol])
                    assert rank(R)<len(Pol)
                high=[-2]+[0]*v
                R=rows_from_cols([sum([rem_Z(f,high) for f in Z],[]) for Z in Pol])
                assert rank(R)==len(Pol)
                panels+=1
    print("Pencil encodings / scalar rank-defect checks / nonzero defects:",panels,ranks,rankdrops)

def upper():
    rng=random.Random(748); checks=0; cases=0
    for v in range(1,5):
        for h in range(1,4):
            for deg in range(5):
                m=rng.randrange(1,7)
                F=[[[rng.randrange(-2,3) for k in range(deg+1)]
                    for j in range(m)] for i in range(h)]
                N=v*h*(deg+1)
                for _ in range(2):
                    c=[rng.randrange(-2,3) for k in range(v)]
                    S=[[0]*(N+m) for row in range(N+v*h)]
                    C=[[int(i==j+1) if j!=v-1 else -c[i] for j in range(v)]
                       for i in range(v)]
                    for i in range(h):
                        for k in range(deg+1):
                            pos=(i*(deg+1)+k)*v
                            for l in range(v):
                                S[pos+l][pos+l]=1
                                if k!=deg:
                                    for j in range(v):
                                        S[pos+l][pos+v+j]=-C[l][j]
                            for j in range(m):
                                S[pos][N+j]=-F[i][j][k]
                        for l in range(v):
                            S[N+i*v+l][i*(deg+1)*v+l]=1
                    T=rows_from_cols([sum([rem_Z(F[i][j],c) for i in range(h)],[])
                                      for j in range(m)])
                    assert rank(S)==N+rank(T)
                    checks+=1
                cases+=1
    B=((1,0),(0,-1)); C=((0,1),(1,0)); I=((1,0),(0,1)); Z=((0,0),(0,0))
    minus=lambda x:tuple(tuple(-v for v in r) for r in x)
    R=[]
    for group in ((Z,I,B),(minus(I),Z,C),(minus(B),minus(C),Z)):
        for i in range(2):
            R.append(sum([list(A[i]) for A in group],[]))
    assert rank(R)==6 and rank([[0,1,2],[-1,0,3],[-2,-3,0]])==2
    print("Horner companion systems / exact Schur ranks / strict block-substitution rank:",cases,checks,rank(R))

if __name__=="__main__":
    reverse()
    upper()

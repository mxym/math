"""Recompute both Schur principal factors. Requires only Python 3 standard modules."""
from anchor_verify import read
from fractions import Fraction as F
from itertools import combinations
from math import lcm
from pathlib import Path
import sys
from array import array
def pivs(A,prime):
    a=[[v%prime if prime else F(v)for v in row]for row in A];n=len(a);k=0;p=[]
    for j in range(n):
        h=next((i for i in range(k,n) if a[i][j]),None)
        if h is None:continue
        a[k],a[h]=a[h],a[k];v=a[k][j];a[k]=[x*pow(v,-1,prime)%prime if prime else x/v for x in a[k]]
        for i in range(k+1,n):
            c=a[i][j]
            if c:a[i]=[(x-c*y)%prime if prime else x-c*y for x,y in zip(a[i],a[k])]
        k+=1;p.append(j)
    return p
def inverse(A,prime):
    n=len(A);a=[[v%prime if prime else F(v)for v in row]+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
    for j in range(n):
        h=next(i for i in range(j,n)if a[i][j])
        a[j],a[h]=a[h],a[j];v=a[j][j];a[j]=[x*pow(v,-1,prime)%prime if prime else x/v for x in a[j]]
        for i in range(n):
            if i==j:continue
            c=a[i][j]
            if c:a[i]=[(x-c*y)%prime if prime else x-c*y for x,y in zip(a[i],a[j])]
    return [row[n:] for row in a]
def main():
    (l,r)=read('pair-11.txt');input_sides=(l,r)
    A=[[0]*39 for _ in range(39)]
    for i in range(3):
        for j in range(3):A[i][j]=int(i!=j)
    for t,(_,W,D,T,G)in enumerate(input_sides):
        b=3+18*t
        for i in range(18):
            A[i//6][b+i]=A[b+i][i//6]=1;A[b+i][b:b+18]=G[i]
        for i,j in combinations(range(18),2):
            assert D[i][j]==D[j][i]==2-A[b+i][b+j]-sum(a*c for a,c in zip(A[b+i],A[b+j]))
        triples=[list(v)for v in combinations(range(18),3)if len({j//6 for j in v})>=2 and all(D[i][j]for i,j in combinations(v,2))and all((i in v)+sum(G[i][j]for j in v)<=2 for i in range(18))]
        assert triples==T
    for prime,diag,co,w,file in ((7,3,-1,4,'pair-11.gram'),(0,27,-9,1,'real-11.bin')):
        a=[[diag*(i==j)+co*A[i][j]+w for j in range(39)]for i in range(39)]
        ix=pivs(a,prime);n=len(ix);assert n==(30 if prime else 35)
        B=[[a[i][j] for j in ix]for i in ix];J=inverse(B,prime);den=1 if prime else lcm(*(F(v).denominator for row in J for v in row));assert den==(1 if prime else 21168)
        J=[[int(v*den)for v in row]for row in J]
        for i in range(n):
            for j in range(n):
                x=sum(B[i][k]*J[k][j]for k in range(n))-den*(i==j);assert (x%prime if prime else x)==0
        names={i:k for k,i in enumerate(ix)}
        L,R=([[names[b+z]for z in v if b+z in names]for v in T]for b,T in ((3,l[3]),(21,r[3])))
        sums=[sum(row)for row in J];tot=sum(sums)
        def scalar(x):return co*w*sum(sums[i]for i in x)
        def gram(x,y):return co*co*sum(J[i][j]for i in x for j in y)
        def sections():
            if not prime:yield den
            yield w*w*tot
            for a0 in (L,R):
                for v in a0:yield scalar(v)
            for x,y in ((L,L),(R,R),(L,R)):
                for u in x:
                    for v in y:yield gram(u,v)
        if prime:data=bytes(v%prime for v in sections())
        else:
            out=array('i',sections());assert out.itemsize==4
            if sys.byteorder!='little':out.byteswap()
            data=out.tobytes()
        Path(file).write_bytes(data);print(file,'rank',n,'denominator',den,'bytes',len(data))
if __name__=='__main__':main()

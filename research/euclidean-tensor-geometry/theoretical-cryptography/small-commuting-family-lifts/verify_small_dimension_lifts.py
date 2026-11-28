#!/usr/bin/env python3
"""Independent direct mixed-characteristic lifting of low-grade fixtures."""
from collections import Counter
from itertools import combinations, product
from random import Random

def zero(r,c):
    return [[0]*c for _ in range(r)]

def ident(n):
    out=zero(n,n)
    for i in range(n):
        out[i][i]=1
    return out

def mm(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]

def diff(A,B):
    return [[a-b for a,b in zip(x,y)] for x,y in zip(A,B)]

def mod(A,p):
    return [[x%p for x in row] for row in A]

def comm(A,B):
    return diff(mm(A,B),mm(B,A))

def add(D,k,d,p):
    z=(D.get(k,0)+d)%p
    if z:
        D[k]=z
    else:
        D.pop(k,None)

def linear_lift(As,p):
    n=len(As[0]); m=len(As); nv=m*n*n
    eq=[]
    defects=0
    for i,j in combinations(range(m),2):
        A,B=As[i],As[j]
        F=comm(A,B)
        for x,y in product(range(n),repeat=2):
            assert F[x][y]%p==0
            t=(-F[x][y]//p)%p
            defects+=bool(t)
            D={}
            if t:
                D[nv]=t
            for k in range(n):
                add(D,(i*n+x)*n+k,B[k][y],p)
                add(D,(i*n+k)*n+y,-B[x][k],p)
                add(D,(j*n+x)*n+k,-A[k][y],p)
                add(D,(j*n+k)*n+y,A[x][k],p)
            if D:
                eq.append(D)
    basis={}
    for D in eq:
        while D:
            i=min(D)
            u=D[i]
            if i not in basis:
                assert i<nv, ("inconsistent",p,n,As)
                w=pow(u,-1,p)
                basis[i]={j:x*w%p for j,x in D.items()}
                break
            for j,x in basis[i].items():
                add(D,j,-u*x,p)
    V=[0]*(nv+1); V[nv]=-1
    for i,D in sorted(basis.items(),reverse=True):
        V[i]=-sum(x*V[j] for j,x in D.items() if j!=i)%p
    Bs=[[[A[x][y]+p*V[(i*n+x)*n+y] for y in range(n)] for x in range(n)]
        for i,A in enumerate(As)]
    for A,B in combinations(Bs,2):
        assert not any(z%p**2 for row in comm(A,B) for z in row)
    assert [mod(B,p) for B in Bs]==As
    return defects

def mixed_basis(As,p,rng):
    n=len(As[0])
    for _ in range(2*n):
        i,j=rng.sample(range(n),2); c=rng.randint(1,p-1)
        L=ident(n); R=ident(n)
        L[i][j]=c; R[i][j]=-c
        As=[mod(mm(mm(L,A),R),p) for A in As]
    # A permutation and linear combinations of all displayed operators are also allowed.
    if len(As)>2:
        i,j=rng.sample(range(len(As)),2)
        As[i]=mod(diff(As[i],As[j]),p)
    return As

def embed(U,W,Z):
    top=len(U[0]); mid=len(U); bot=len(W)
    A=zero(top+mid+bot,top+mid+bot)
    for i in range(mid):
        A[top+i][:top]=U[i]
    for i in range(bot):
        A[top+mid+i][:top]=Z[i]
        A[top+mid+i][top:top+mid]=W[i]
    return A

def random_matrix(a,b,p,rng):
    return [[rng.randrange(p) for _ in range(b)] for _ in range(a)]

def top_case(p,rng,common_kernel=False):
    top=2 if common_kernel else 1
    mid=2 if common_kernel else rng.randrange(2,4)
    bot=2 if common_kernel else 5-mid
    m=4
    U=[zero(mid,top) for _ in range(m)]
    for i in range(mid):
        U[i][i][0]=1
    W=[zero(bot,mid) for _ in range(m)]
    for i in range(mid):
        for j in range(i,mid):
            for k in range(bot):
                W[i][k][j]=W[j][k][i]=rng.randrange(p)
    return [embed(u,w,random_matrix(bot,top,p,rng)) for u,w in zip(U,W)]

def middle_case(p,rng):
    v=[rng.randrange(p) for _ in range(2)]
    r=[rng.randrange(p) for _ in range(3)]
    As=[]
    for _ in range(4):
        c=rng.randrange(p)
        As.append(embed([[c*x%p for x in r]],[[c*x%p] for x in v],
                        random_matrix(2,3,p,rng)))
    return As

def invertible_U_case(p,rng,rank):
    U=[ident(2)]
    if rank in (0,1):
        if rank==0:
            for _ in range(3):
                U.append(random_matrix(2,2,p,rng))
        else:
            b,c=rng.randrange(p),rng.randrange(p)
            for _ in range(3):
                t,d=rng.randrange(p),rng.randrange(p)
                U.append([[(d+b*t)%p,t],[(c*t)%p,d]])
    else:
        for _ in range(3):
            a,b=rng.randrange(p),rng.randrange(p)
            U.append([[a,b],[0,a]])
    W=[[int(rank>0),0],[0,int(rank==2)]]
    return [embed(u,mm(W,u),random_matrix(2,2,p,rng)) for u in U]

def long_case(p,rng,jordan):
    A=zero(6,6)
    for i in range(3):
        A[i+1][i]=1
    out=[A]
    b1=random_matrix(1,2,p,rng)[0]
    c1=random_matrix(1,2,p,rng)[0]
    if jordan and rng.randrange(4)==0:
        b1[0]=c1[1]=0
    for i in range(4):
        M=zero(6,6)
        coeff=[0]+[rng.randrange(p) for _ in range(3)]
        for j in range(4):
            for k in range(j,4):
                M[k][j]=coeff[k-j]
        if not jordan:
            b=random_matrix(1,2,p,rng)[0]
            c=b[:]
        elif not i:
            b,c=b1,c1
            M[4][5]=1
        else:
            if not (b1[0] or c1[1]):
                be,ga=rng.randrange(p),rng.randrange(p)
            else:
                sc=rng.randrange(p)
                ga,be=c1[1]*sc%p,b1[0]*sc%p
            b,c=[0,be],[ga,0]
        M[3][4:]=b
        M[4][0],M[5][0]=c
        out.append(M)
    return out

def scalar_extension_case(p):
    A=zero(6,6); B=zero(6,6)
    for k in range(4):
        A[k+2][k]=1
    # X^2+X+1 for characteristic 2; X^2+1 for 3 and X^2+2 for 5.
    a,b={2:(1,1),3:(1,0),5:(2,0)}[p]
    for i in range(0,6,2):
        B[i+1][i]=1
        B[i][i+1]=(-a)%p
        B[i+1][i+1]=(-b)%p
    return [A,B,mod(mm(A,B),p),mod(mm(A,A),p)]

def cyclic2_case(p,rng):
    V=tuple(product(range(2),range(3)))
    x=zero(6,6); y=zero(6,6)
    for i,(a,b) in enumerate(V):
        if (a+1,b) in V:
            x[V.index((a+1,b))][i]=1
        if (a,b+1) in V:
            y[V.index((a,b+1))][i]=1
    xy=mm(x,y); yy=mm(y,y); xyy=mm(x,yy)
    out=[x,y]
    for _ in range(2):
        a,b,c,d,e=[rng.randrange(p) for _ in range(5)]
        out.append([[a*x[i][j]+b*y[i][j]+c*xy[i][j]+d*yy[i][j]+e*xyy[i][j]
                     for j in range(6)] for i in range(6)])
    return out

def main():
    rng=Random(0x72AB8)
    ct=Counter(); nc=0
    for p in (2,3,5):
        for it in range(16):
            x=top_case(p,rng)
            M={
                "top":x,
                "bottom":[[list(row) for row in zip(*C)] for C in x],
                "middle":middle_case(p,rng),
                "kernel":top_case(p,rng,common_kernel=True),
                "U0":invertible_U_case(p,rng,0),
                "U1":invertible_U_case(p,rng,1),
                "U2":invertible_U_case(p,rng,2),
                "long0":long_case(p,rng,False),
                "long1":long_case(p,rng,True),
                "extension":scalar_extension_case(p),
                "cyclic2":cyclic2_case(p,rng),
            }
            for t,As in M.items():
                nf=linear_lift(mixed_basis([mod(a,p) for a in As],p,rng),p)
                ct[t]+=1
                nc+=bool(nf)
    print("fixture counts by mechanism:",tuple(sorted(ct.items())))
    print("exact mixed-characteristic lifts / nonzero naive defects:",sum(ct.values()),nc)
    print("PASS direct small-matrix replay")

if __name__=="__main__":
    main()

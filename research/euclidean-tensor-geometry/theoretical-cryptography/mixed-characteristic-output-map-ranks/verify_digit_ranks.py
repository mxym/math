#!/usr/bin/env python3
"""Same-characteristic rank / digit counts by independent finite-field Gaussian elimination."""
from itertools import product
from math import comb
from random import Random


class Field:
    def __init__(self,p,low):
        self.p=p
        self.n=len(low)
        self.q=q=p**self.n
        ds=[tuple((i//p**j)%p for j in range(self.n)) for i in range(q)]
        def code(x):
            return sum((a%p)*p**j for j,a in enumerate(x))
        self.a=[[code([x+y for x,y in zip(u,v)]) for v in ds] for u in ds]
        self.nz=[code([-x for x in u]) for u in ds]
        self.m=[]
        for u in ds:
            row=[]
            for v in ds:
                w=[0]*(2*self.n-1)
                for j,x in enumerate(u):
                    for k,y in enumerate(v):
                        w[j+k]=(w[j+k]+x*y)%p
                for j in range(len(w)-1,self.n-1,-1):
                    for k,x in enumerate(low):
                        w[j-self.n+k]=(w[j-self.n+k]-w[j]*x)%p
                row.append(code(w[:self.n]))
            self.m.append(row)
        self.inv=[0]+[self.m[x].index(1) for x in range(1,q)]
    def pow(self,x,n):
        r=1
        for _ in range(n):
            r=self.m[r][x]
        return r
    def dot(self,x,y):
        r=0
        for a,b in zip(x,y):
            r=self.a[r][self.m[a][b]]
        return r
    def rank(self,rows):
        F=[list(x) for x in rows]
        t=0
        for j in range(len(F[0])):
            k=next((k for k in range(t,len(F)) if F[k][j]),None)
            if k is None:
                continue
            F[k],F[t]=F[t],F[k]
            iv=self.inv[F[t][j]]
            for i in range(t+1,len(F)):
                if F[i][j]:
                    a=self.nz[self.m[iv][F[i][j]]]
                    F[i][j:]=[self.a[v][self.m[a][u]] for u,v in zip(F[t][j:],F[i][j:])]
            t+=1
            if t==len(F):
                break
        return t


def digit_count(n,e,p):
    r=1
    while e:
        r*=comb(n+e%p-1,e%p)
        e//=p
    return r


def polyvalue(x,co,F):
    ans=0
    for c in reversed(co):
        ans=F.a[F.m[ans][x]][c]
    return ans


def witness(x,y,F):
    n=len(x)
    r=[0]*n
    h=0
    c=1
    for t in x:
        r=r[1:]+[F.m[c][t]]
    for t in y:
        h=F.a[h][F.m[t][r[0]]]
        r=r[1:]+[0]
    return h


def test():
    rng=Random(980171)
    B=[(Field(2,(0,)),(1,2,3,4)),(Field(3,(0,)),(1,2,3)),
       (Field(2,(1,1)),(1,2,3)),(Field(2,(1,1,0)),(1,2)),
       (Field(3,(1,0)),(1,2)),(Field(5,(0,)),(1,2))]
    checks=0
    register=0
    descent=0
    for F,dims in B:
        polys=[]
        for e in (0,1,F.p if F.p<F.q else 1,F.q-1):
            polys.append(tuple(int(i==e) for i in range(F.q)))
        polys.extend(tuple(rng.randrange(F.q) for e in range(F.q)) for _ in range(6))
        for n in dims:
            X=list(product(range(F.q),repeat=n))
            D=[[F.dot(x,y) for y in X] for x in X]
            for co in polys:
                table=[polyvalue(x,co,F) for x in range(F.q)]
                M=[[table[z] for z in row] for row in D]
                assert F.rank(M)==sum(digit_count(n,e,F.p) for e,a in enumerate(co) if a)
                checks+=1
            for _ in range(200):
                i,j=rng.randrange(len(X)),rng.randrange(len(X))
                assert witness(X[i],X[j],F)==D[i][j]
                register+=1
            if F.q==4:
                T=[[F.a[z][F.m[z][z]] for z in row] for row in D]
                assert all(x in (0,1) for r in T for x in r)
                assert F.rank(T)==B[0][0].rank(T)==2*n
                descent+=1
    F2,F4=B[0][0],B[2][0]
    mixed=0
    for n,h in ((1,1),(2,1),(1,2),(2,2),(3,1)):
        A=list(product(product(range(2),repeat=n),product(range(4),repeat=h)))
        for _ in range(5):
            coeff=[[rng.randrange(4) for j in range(4)] for i in range(2)]
            tbl=[[polyvalue(y,coeff[0],F4) if x==0 else
                  F4.a[polyvalue(y,coeff[0],F4)][polyvalue(y,coeff[1],F4)]
                  for y in range(4)] for x in range(2)]
            M=[[tbl[F2.dot(x,u)][F4.dot(y,v)] for u,v in A] for x,y in A]
            assert F4.rank(M)==sum(digit_count(n,i,2)*digit_count(h,j,2)
                                   for i,j in product(range(2),range(4)) if coeff[i][j])
            mixed+=1
    print(f"same-characteristic exact kernel ranks {checks}; heterogeneous same-characteristic tables {mixed}")
    print(f"physical fixed-alphabet register pairs {register}; restricted-output field descents {descent}")


if __name__=="__main__":
    test()

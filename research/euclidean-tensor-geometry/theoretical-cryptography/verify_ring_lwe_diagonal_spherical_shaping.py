#!/usr/bin/env python3
"""Exact small forward identities for diagonal covariance shaping."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def shift(x,d):
    return tuple(v for i in range(0,len(x),d) for v in (-x[i+d-1],*x[i:i+d-1]))


def rank(rows):
    piv={}
    for row in rows:
        m=list(map(F,row))
        for j in range(len(m)):
            x=m[j]
            if x:
                if j in piv:
                    m=[a-x*b for a,b in zip(m,piv[j])]
                else:
                    piv[j]=[a/x for a in m]
                    break
    return len(piv)


def zero(p,q):
    return tuple(tuple(0 for _ in range(q)) for _ in range(p))


def add(A,B):
    return tuple(tuple(a+b for a,b in zip(x,y)) for x,y in zip(A,B))


def scale(k,A):
    return tuple(tuple(k*a for a in row) for row in A)


def eye(D):
    return tuple(tuple(int(i==j) for j in range(D)) for i in range(D))


def outer(x,y):
    return tuple(tuple(a*b for b in y) for a in x)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def tr(A):
    return tuple(zip(*A))


def mm(A,B):
    return tuple(tuple(dot(a,b) for b in tr(B)) for a in A)


def sym(x,d,weights=None):
    G=zero(len(x),len(x))
    if weights is None:
        weights=(1,)*d
    for w in weights:
        G=add(G,scale(w,outer(x,x)))
        x=shift(x,d)
    return G


def unit(D,j):
    return tuple(int(i==j) for i in range(D))


def top(A):
    return tuple(A[i][j] for i in range(len(A)) for j in range(i,len(A)))


def span_and_fixture():
    count=0
    for d,r in [(1,1),(1,2),(1,4),(2,1),(2,2),(4,1),(4,3),(8,2)]:
        D=d*r
        es=[unit(D,j) for j in range(D)]
        forms=[sym(e,d) for e in es]
        forms += [sym(tuple(a+b for a,b in zip(e,f)),d) for e,f in combinations(es,2)]
        dim=r*(r+1)//2 if d==1 else (d//2)*r*r
        assert rank(map(top,forms))==dim
        I=eye(D)
        assert rank(map(top,[I,*forms]))==dim
        cols=es+[tuple(0 for _ in range(D))]
        repeats=[2+(j%2) for j in range(len(cols))]
        m=sum(repeats)
        # Same total assigned to each prototype, though multiplicities differ.
        geom=zero(D,D)
        weights=[]
        for x,k in zip(cols,repeats):
            for _ in range(k):
                u=F(m,len(cols)*k)
                assert F(1,2)<=u<=F(3,2)
                weights.append(u)
                geom=add(geom,scale(u,sym(x,d)))
        assert sum(weights)==m
        nu_star=F(1,len(cols))
        assert geom==scale(m*d*nu_star,I)
        count += len(forms)
    return count


def check_rotation_average():
    rng=Random(172)
    count=0
    for d,r in product([1,2,4,8],[1,2,3]):
        D=d*r
        for _ in range(10):
            x=tuple(rng.randrange(-2,3) for _ in range(D))
            coeff=[F(rng.randrange(1,10),7) for _ in range(d)]
            direct=zero(D,D)
            for k in range(d):
                direct=add(direct,sym(x,d,coeff[k:]+coeff[:k]))
            assert direct==scale(sum(coeff),sym(x,d))
            count+=1
    return count


def invert(A):
    n=len(A)
    rows=[list(map(F,row))+list(e) for row,e in zip(A,eye(n))]
    for i in range(n):
        p=next(j for j in range(i,n) if rows[j][i])
        rows[i],rows[p]=rows[p],rows[i]
        s=rows[i][i]
        rows[i]=[x/s for x in rows[i]]
        for j in range(n):
            if j!=i:
                s=rows[j][i]
                rows[j]=[a-s*b for a,b in zip(rows[j],rows[i])]
    return tuple(tuple(row[n:]) for row in rows)


def vv(x):
    return tuple((v,) for v in x)


def minus(x,y):
    return tuple(a-b for a,b in zip(x,y))


def plus(x,y):
    return tuple(a+b for a,b in zip(x,y))


def scalar(x,B,y):
    return mm(mm((x,),B),vv(y))[0][0]


def fiber_identity():
    f=0
    for A,ker in [(((1,1,1),),(1,-1,0)),(((1,1,0),(0,1,1)),(1,-1,1)),
                  (((1,0,1),(0,1,2)),(1,2,-1))]:
        assert mm(A,vv(ker))==vv((0,)*len(A))
        for weights in product((F(2),F(3,2),F(5,2)),repeat=3):
            W=tuple(tuple(weights[i]*b for b in e) for i,e in enumerate(eye(3)))
            W1=invert(W)
            H=invert(mm(mm(A,W),tr(A)))
            B=mm(mm(W,tr(A)),H)
            for y in product((-1,0,3),repeat=len(A)):
                v=tuple(x for x, in mm(B,vv(y)))
                assert mm(A,vv(v))==vv(y)
                assert scalar(v,W1,ker)==0
                assert scalar(v,W1,v)==scalar(y,H,y)
                for j in (-6,0,7):
                    t=tuple(j*k for k in ker)
                    u=plus(v,t)
                    assert scalar(u,W1,u)==scalar(y,H,y)+scalar(t,W1,t)
                    f+=1
    return f


def main():
    print('PASS orbit feature rows / rotation averages / affine fibers =',
          span_and_fixture(),check_rotation_average(),fiber_identity())


if __name__=='__main__':
    main()

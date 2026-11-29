#!/usr/bin/env python3
"""Finite arithmetic test for an identity of fully prescribed matrix laws."""
from fractions import Fraction as F
from itertools import product


class Ring:
    def __init__(self,q,d):
        self.q,self.d=q,d
        self.size=q**d
        assert d in [1,2]
        if d==1:
            self.add=lambda a,b:(a+b)%q
            self.mul=lambda a,b:(a*b)%q
        else:
            self.add=lambda a,b:((a+b)%q)+q*((a//q+b//q)%q)
            self.mul=lambda a,b:((a%q*(b%q)-a//q*(b//q))%q)+q*((a%q*(b//q)+a//q*(b%q))%q)

    def dot(self,x,y):
        a=0
        for i,j in zip(x,y):
            a=self.add(a,self.mul(i,j))
        return a

    def mat(self,a,b):
        return tuple(tuple(self.dot(x,y) for y in zip(*b)) for x in a)

    def neg(self,a):
        return next(b for b in range(self.size) if self.add(a,b)==0)

    def addmat(self,a,b):
        return tuple(tuple(self.add(x,y) for x,y in zip(u,v)) for u,v in zip(a,b))


def eye(n):
    return tuple(tuple(int(j==i) for j in range(n)) for i in range(n))


def zero(n,m):
    return tuple((0,)*m for _ in range(n))


def horiz(X,Y):
    return tuple(x+y for x,y in zip(X,Y))


def array_iter(T,n,m):
    for a in product(T,repeat=n*m):
        yield tuple(a[i*m:(i+1)*m] for i in range(n))


def complete(R,m,r):
    rows=range(R.size)
    all_X=tuple(array_iter(rows,r,m))
    all_V=tuple(array_iter(rows,m,r))
    n_pairs=0
    for Xm in all_X:
        negX=tuple(tuple(R.neg(x) for x in row) for row in Xm)
        for V in all_V:
            Ht=horiz(Xm,R.addmat(R.mat(Xm,V),eye(r)))
            E=R.addmat(eye(m),R.mat(V,Xm))+negX
            assert R.mat(Ht,E)==zero(r,m)
            # Check the entire annihilator by a second direct predicate.
            En=tuple(zip(*E))
            full={a for a in product(rows,repeat=m+r)
                  if all(R.dot(a,h)==0 for h in Ht)}
            values={tuple(R.dot(a,e) for e in E)
                    for a in product(rows,repeat=m)}
            assert len(values)==R.size**m
            assert full==values
            n_pairs+=len(full)
    return len(all_X)*len(all_V),n_pairs


def covariance_fixture():
    # A rational multiple of each signed rotation has the same aggregate
    # after scaling its scalar-coordinate variances blockwise.
    n=0
    for a,b,c,t in product(range(-3,4), repeat=4):
        X=((a,b),(c,t))
        Y=((-b,a),(-t,c))
        C=[[sum(X[i][j]*X[k][j]+Y[i][j]*Y[k][j] for j in range(2))
            for k in range(2)] for i in range(2)]
        u=F(7,5)
        D=[[sum(u*X[i][j]*X[k][j]+u*Y[i][j]*Y[k][j] for j in range(2))
            for k in range(2)] for i in range(2)]
        assert all(D[i][j]==u*C[i][j] for i in range(2) for j in range(2))
        n+=1
    return n


def main():
    nr=np=0
    for q,d,m,r in [(2,1,1,2),(4,1,1,2),(4,1,2,1),(6,1,2,1),
                    (2,2,2,1),(4,2,1,1)]:
        a,b=complete(Ring(q,d),m,r)
        nr+=a
        np+=b
    print('PASS fixed completions / exact modular rows / covariance fixtures =',
          nr,np,covariance_fixture())


if __name__=='__main__':
    main()

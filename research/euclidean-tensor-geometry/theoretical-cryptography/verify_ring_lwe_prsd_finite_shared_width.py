#!/usr/bin/env python3
"""Exact finite checks for known Gamma mixture approximation proof identities."""
from fractions import Fraction as F
from random import Random

class C:
    """Gaussian rationals, solely for finite harmonic projector fixtures."""
    def __init__(self, re=0, im=0):
        self.re=F(re)
        self.im=F(im)

    def __add__(self, b):
        b=b if isinstance(b,C) else C(b)
        return C(self.re+b.re, self.im+b.im)
    __radd__=__add__

    def __neg__(self):
        return C(-self.re,-self.im)

    def __sub__(self,b):
        return self+-b

    def __mul__(self,b):
        b=b if isinstance(b,C) else C(b)
        return C(self.re*b.re-self.im*b.im,self.re*b.im+self.im*b.re)
    __rmul__=__mul__

    def __truediv__(self,b):
        b=b if isinstance(b,C) else C(b)
        z=self*b.conj()
        d=b.abs2()
        return C(z.re/d,z.im/d)

    def __eq__(self,b):
        b=b if isinstance(b,C) else C(b)
        return (self.re,self.im)==(b.re,b.im)

    def conj(self):
        return C(self.re,-self.im)

    def abs2(self):
        return self.re*self.re+self.im*self.im

def dagger(a):
    return [[z.conj() for z in col] for col in zip(*a)]

def eye(n):
    return [[C(int(i==j)) for j in range(n)] for i in range(n)]

def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def inv(a):
    n=len(a); rows=[row+ex for row,ex in zip(a,eye(n))]
    for j in range(n):
        k=next(k for k in range(j,n) if rows[k][j]!=0)
        rows[k],rows[j]=rows[j],rows[k]
        x=rows[j][j]; rows[j]=[z/x for z in rows[j]]
        for k in range(n):
            if k!=j:
                y=rows[k][j]
                rows[k]=[a-y*b for a,b in zip(rows[k], rows[j])]
    return [row[n:] for row in rows]

def circle(t):
    return C((1-t*t)/(1+t*t),2*t/(1+t*t))

def modes(z,d):
    w=[C(1)]
    for _ in range(1,d):
        w.append(w[-1]*z)
    return w

def test_projectors():
    rng=Random(1675230); n=0
    grid=[F(i,3) for i in range(-6,7)]
    for m in range(1,5):
        for _ in range(6):
            D=2*m
            nodes=[circle(t) for t in rng.sample(grid,m)]
            V=list(map(list,zip(*(modes(z,D) for z in nodes))))
            Vt=dagger(V)
            Proj=mul(mul(V,inv(mul(Vt,V))),Vt)
            P=[[C(int(i==j))-p for j,p in enumerate(row)]
               for i,row in enumerate(Proj)]
            assert dagger(P)==P and mul(P,P)==P
            assert mul(P,V)==[[C() for _ in range(m)] for _ in range(D)]
            assert sum(P[i][i] for i in range(D))==m
            for t in grid:
                w=modes(circle(t),D)
                # Trigonometric coefficients of p, normalized by dimension.
                coeff={j:sum(P[h][h+j] for h in range(D)
                            if 0<=h+j<D)/D for j in range(-D+1,D)}
                v=sum(coeff[j]*(w[j] if j>=0 else w[-j].conj())
                      for j in coeff)
                direct=mul(mul(dagger([[z] for z in w]),P),[[z] for z in w])[0][0]/D
                assert v==direct and v.im==0 and 0<=v.re<=1
                assert coeff[0]==C(F(1,2))
                n+=1
    return n

def test_legendre():
    # Rational matrix similar to the normalized-Legendre Jacobi matrix.
    # Eigenvalue quadrature integrates moments through degree 2*m-1.
    n=0
    for m in range(1,22):
        b=[F(0)]+[F(j*j,4*j*j-1) for j in range(1,m)]
        v=[F(1)]+[F(0)]*(m-1)
        for h in range(2*m):
            assert v[0]==(F(1,h+1) if h%2==0 else 0)
            v=[(b[i]*v[i-1] if i else 0)+(v[i+1] if i+1<m else 0)
               for i in range(m)]
            n+=1
    return n

def test_disk_minorization():
    n=m=0
    for h in (F(1,8),F(1,3),F(1),F(3,2)):
        for x in (h,2*h,3*h,1+h):
            for i in range(-8,9):
                for j in range(-8,9):
                    z=C(h*i/4,h*j/4)
                    if z.abs2()<=4*h*h:
                        assert ((C(x)+z)*(C(x)+z)-C(x*x)).abs2()<=(8*x*h)**2
                        n+=1
    for beta in (F(0),F(1,89),F(1),F(91),F(50173,4)):
        for low in (F(1,57),F(1,8),F(1,2)):
            for high in (F(2),F(11,3),F(19)):
                for r in range(21):
                    v=low+(high-low)*r/20
                    assert (beta+v)/(beta+high)>=v/high
                    m+=1
    return n,m

def test_gamma_reciprocals():
    n=0
    for k in range(1,9):
        x=F(k,2)
        for t in [F(j,3) for j in range(-7,8)]:
            inv_norm=F(1); shifted=F(1)
            d=C()
            for j in range(20):
                u=x+j
                inv_norm*=u*u/(u*u+t*t)
                shifted*=(u+1)**2/((u+1)**2+t*t)
                d+=C(1)/u-C(1)/C(u,t)
                assert shifted/inv_norm==(1+(t/x)**2)/(1+(t/(u+1))**2)
                assert d.abs2()<=(abs(t)*(x**-2+x**-1))**2
                n+=1
    return n

if __name__=="__main__":
    print("PASS Legendre moments / harmonic projectors / complex disks / density ratios / gamma products:",
          test_legendre(),test_projectors(),*test_disk_minorization(),test_gamma_reciprocals())

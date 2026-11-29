"""Exact structural tests for FactorRowSmallGaussianSpinDynamics.md (stdlib)."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run in normal mode, not with -O")


@dataclass(frozen=True)
class G:
    x: F = F(0)
    y: F = F(0)

    @staticmethod
    def get(a):
        return a if isinstance(a,G) else G(F(a))

    def __add__(self,a):
        a=G.get(a)
        return G(self.x+a.x,self.y+a.y)

    __radd__=__add__

    def __neg__(self):
        return G(-self.x,-self.y)

    def __sub__(self,a):
        return self+-G.get(a)

    def __rsub__(self,a):
        return G.get(a)+-self

    def __mul__(self,a):
        a=G.get(a)
        return G(self.x*a.x-self.y*a.y,self.x*a.y+self.y*a.x)

    __rmul__=__mul__

    def __truediv__(self,a):
        a=G.get(a)
        d=a.x*a.x+a.y*a.y
        return self*G(a.x/d,-a.y/d)

    def star(self):
        return G(self.x,-self.y)

    def __bool__(self):
        return bool(self.x or self.y)


ZERO=G()
ONE=G(F(1))
ROOTS=(ONE,G(F(0),F(1)),-ONE,G(F(0),F(-1)))


def add(a,x,c):
    if c:
        z=a.get(x,ZERO)+c
        if z:
            a[x]=z
        else:
            a.pop(x,None)


def transpose(a):
    return [list(r) for r in zip(*a)]


def mm(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]


def mplus(a,b):
    return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]


def msub(a,b):
    return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]


def eye(n):
    return [[G(F(i==j)) for j in range(n)] for i in range(n)]


def diag(xs):
    return [[x if i==j else ZERO for j in range(len(xs))] for i,x in enumerate(xs)]


def detinv(a,want_inv=False):
    n=len(a)
    s=[list(r)+v for r,v in zip(a,eye(n))]
    d=ONE
    for j in range(n):
        k=next((k for k in range(j,n) if s[k][j]),None)
        if k is None:
            if want_inv:
                raise AssertionError("singular test matrix")
            return ZERO,None
        if k!=j:
            s[k],s[j]=s[j],s[k]
            d=-d
        z=s[j][j]
        d*=z
        s[j]=[v/z for v in s[j]]
        for r in range(n):
            if r!=j and s[r][j]:
                t=s[r][j]
                s[r]=[x-t*y for x,y in zip(s[r],s[j])]
    return d,[r[n:] for r in s]


def to_fock(x):
    return tuple(int(l==j) for l in x for j in (1,2))


def site_occ(x):
    return tuple(x[j]+x[j+1] for j in range(0,len(x),2))


def step(x,cre,ann):
    y=list(x)
    coeff=1
    for i in ann:
        coeff*=y[i]
        if not coeff:
            return 0,None
        y[i]-=1
    for i in cre:
        y[i]+=1
    return coeff,tuple(y)


def verify_leading_and_legal():
    rng=Random(146)
    n=3
    nm=2*n
    legal=coll_hop=coll_one=coll_two=nz_res=0
    for _ in range(10):
        A=[]
        for i in range(n):
            rr=[]
            for k in range(2):
                z=[[ZERO for j in range(3)] for i in range(3)]
                for r in range(3):
                    for c in range(r+1):
                        a=F(rng.randrange(-6,7),7) if r or c else F(0)
                        b=F(rng.randrange(-5,6),9) if r!=c else F(0)
                        z[r][c]=G(a,b)
                        z[c][r]=G(a,-b)
                rr.append(z)
            A.append(rr)
        pairs=[(i,j,a,c,F(rng.randrange(-5,6),8))
               for i in range(n) for j in range(i+1,n)
               for a,c in product(range(2),repeat=2)]
        B=[[ZERO for j in range(nm)] for i in range(nm)]
        Q=[[ZERO for j in range(nm)] for i in range(nm)]
        for i,j,a,c,w in pairs:
            for u,v in product(range(2),repeat=2):
                x,y=2*i+u,2*j+v
                f=A[i][a][u+1][0]
                g=A[j][c][v+1][0]
                k=w*f*g
                b=w*f*g.star()
                Q[x][y]+=k
                Q[y][x]+=k
                B[x][y]+=b
                B[y][x]+=b.star()
        assert transpose(Q)==Q and transpose([[x.star() for x in r] for r in B])==B
        assert all(not Q[i][j] and not B[i][j]
                   for i,j in product(range(nm),repeat=2) if i//2==j//2)
        p=mplus(B,Q)
        q=msub(B,Q)
        D=([[x.y for x in r]+[x.x for x in s] for r,s in zip(p,q)]+
           [[-x.x for x in r]+[x.y for x in s] for r,s in zip(p,q)])
        omega=[[F(1) if j-i==nm else F(-1) if i-j==nm else F(0)
                for j in range(2*nm)] for i in range(2*nm)]
        assert all(not x for r in mplus(mm(D,omega),mm(omega,transpose(D))) for x in r)
        for x in product(range(3),repeat=n):
            support={i for i,t in enumerate(x) if t}
            xv=to_fock(x)
            full={}
            res={}
            for i,j,a,c,w in pairs:
                for y,z in product(range(3),repeat=2):
                    t=w*A[i][a][y][x[i]]*A[j][c][z][x[j]]
                    dest=list(x)
                    dest[i]=y
                    dest[j]=z
                    out=to_fock(dest)
                    add(full,out,t)
                    if bool(y and x[i]) or bool(z and x[j]):
                        add(res,out,t)
                        if t:
                            d={i for i,v in enumerate(dest) if v}
                            assert d==support or len(d^support)==1
            coeffs={}
            for i,j in product(range(nm),repeat=2):
                if B[i][j]:
                    k,out=step(xv,(i,),(j,))
                    add(coeffs,out,k*B[i][j])
                if Q[i][j]:
                    k,out=step(xv,(i,j),())
                    add(coeffs,out,Q[i][j]*F(k,2))
                    k,out=step(xv,(),(i,j))
                    add(coeffs,out,Q[i][j].star()*F(k,2))
            if not support:
                assert not res and coeffs==full
            pl={}
            for out,a in coeffs.items():
                ss=site_occ(out)
                collisions={i for i,k in enumerate(ss) if k>1}
                if not collisions:
                    pl[out]=a
                    legal+=1
                    continue
                assert max(ss)==2 and collisions<=support
                shift=sum(ss)-len(support)
                if shift==0:
                    assert len(collisions)==1
                    coll_hop+=1
                else:
                    assert shift==2 and len(collisions) in (1,2)
                    if len(collisions)==1:
                        coll_one+=1
                    else:
                        coll_two+=1
            for y,a in res.items():
                add(pl,y,a)
                nz_res+=1
            assert pl==full
    assert min(legal,coll_hop,coll_one,coll_two,nz_res)>0
    return legal,coll_hop,coll_one,coll_two,nz_res


def covariance_two_mode(s):
    t=s*s
    a=G((1+t)/(2*(1-t)))
    b=G(s/(1-t))
    return [[a,ZERO,b,ZERO],[ZERO,a,ZERO,-b],
            [b,ZERO,a,ZERO],[ZERO,-b,ZERO,a]]


def determinant_matrix(V,z,t=F(1)):
    A=msub(V,diag([G(F(1,2))]*len(V)))
    E=diag([t*(ONE-v) for v in z for _ in (0,1)])
    M=mplus(eye(len(V)),mm(A,E))
    return A,E,M


def verify_counts():
    weights=list(ROOTS)+[G(F(2,3)),G(F(3,5),F(4,5)),G(F(-1,4),F(-1,6))]
    mat_checks=acc_checks=univ_checks=fft=0
    for s in (F(1,4),F(1,2),F(3,4)):
        rootlambda=s*s
        V=covariance_two_mode(s)
        for z,w in product(weights,repeat=2):
            A,E,M=determinant_matrix(V,(z,w))
            d,B=detinv(M,True)
            g=G(1-rootlambda)/(ONE-rootlambda*z*w)
            assert d*g*g==ONE
            assert mm(B,M)==eye(4)
            mat_checks+=1
            for scale in (F(1,5),F(2,3),F(1)):
                A,E,M=determinant_matrix(V,(z,w),scale)
                Z=[E[i][i] for i in range(len(E))]
                if all(Z):
                    R=[ONE/x for x in Z]
                    assert all(x.x>=F(1,2) for x in R)
                    inv1=detinv(M,True)[1]
                    centered=detinv(mplus(A,diag(R)),True)[1]
                    assert inv1==msub(eye(4),mm(A,centered))
                    acc_checks+=1
        for r0,r1 in product(range(4),repeat=2):
            p=ZERO
            for u,v in product(range(4),repeat=2):
                g=G(1-rootlambda)/(ONE-rootlambda*ROOTS[(u-v)%4])
                p+=g*ROOTS[(-u*r0-v*r1)%4]
            p=p/16
            want=G((1-rootlambda)*rootlambda**r0/(1-rootlambda**4)) if r1==(-r0)%4 else ZERO
            assert p==want
            fft+=1
    for v in (F(1,5),F(3,4),F(3)):
        thermal=diag([G(v+F(1,2))]*2)
        squeeze=diag([G(v/2),G(1/(2*v))])
        lam=((v-1)/(v+1))**2
        for z in weights:
            a,b,c=determinant_matrix(thermal,(z,))
            d,_=detinv(c)
            p=ONE+v*(ONE-z)
            assert d==p*p
            a,b,c=determinant_matrix(squeeze,(z,))
            d,_=detinv(c)
            assert d==(ONE-lam*z*z)/(1-lam)
            univ_checks+=2
    return mat_checks,acc_checks,univ_checks,fft


if __name__=='__main__':
    print("legal Gaussian, hopping collisions, single/double pair collisions, legal residuals:",
          *verify_leading_and_legal())
    print("two-mode determinants, inverse branch matrices, one-mode determinants, signed Fourier terms:",
          *verify_counts())
    print("PASS")

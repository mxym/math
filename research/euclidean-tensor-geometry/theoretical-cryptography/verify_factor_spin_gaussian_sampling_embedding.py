"""Exact Dicke, Pauli and Cayley fixtures for FactorSpinGaussianSamplingEmbedding.md."""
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



from math import comb, factorial
from itertools import combinations


def or_p(a):
    return sum(1<<x for x in a)


def supports(k,M,g):
    return [or_p(range0) << (g*M) for range0 in combinations(range(M),k)]


def qp_weight(s,M,n):
    return tuple(((s>>(i*M))&((1<<M)-1)).bit_count() for i in range(n))


def spin_squeeze(s,M,n,q):
    out={}
    for i in range(n):
        cnt=range(i*M,(i+1)*M)
        for a,b in combinations(cnt,2):
            hi=(1<<a)|(1<<b)
            if not s&hi:
                add(out,s|hi,q[i]/M)
            elif s&hi==hi:
                add(out,s^hi,q[i].star()/M)
    return out


def spin_passive(s,M,n,B):
    out={}
    for i,j in product(range(n),repeat=2):
        if i==j:
            add(out,s,B[i][j]*qp_weight(s,M,n)[i])
        else:
            for a in range(i*M,(i+1)*M):
                if not s>>a&1:
                    for b in range(j*M,(j+1)*M):
                        if s>>b&1:
                            add(out,s^(1<<a)^(1<<b),B[i][j]/M)
    return out


def verify_dicke():
    q=[G(F(1,2),F(3,5)),G(F(-3,7),F(1,4)),G(F(5,7))]
    B=[[G(F(i-1)) if i==j else G(F(i+j+1,3),F(i-j,5))
        for j in range(3)] for i in range(3)]
    cases=checks=normalized=0
    for n,M in ((1,2),(1,5),(2,2),(2,3),(2,4),(2,5),(3,2),(3,3),(3,4)):
        for k in product(range(M+1),repeat=n):
            l0=[0]
            for i,t in enumerate(k):
                l0=[x|y for x,y in product(l0,supports(t,M,i))]
            assert len(l0)==product_count(k,M)
            squeezed={}
            passive={}
            for s in l0:
                for t,u in spin_squeeze(s,M,n,q).items():
                    add(squeezed,t,u)
                for t,u in spin_passive(s,M,n,B).items():
                    add(passive,t,u)
            squeeze_HP={}
            passive_HP={}
            for i in range(n):
                if k[i]+2<=M:
                    kk=list(k)
                    kk[i]+=2
                    a=q[i]*F((k[i]+1)*(k[i]+2),2*M)
                    add(squeeze_HP,tuple(kk),a)
                    z=F(product_count(kk,M),product_count(k,M))
                    coefficient_square=z*F((k[i]+1)**2*(k[i]+2)**2,M*M)
                    exp2=F((k[i]+1)*(k[i]+2)*(M-k[i])*(M-k[i]-1),M*M)
                    assert coefficient_square==exp2
                    normalized+=1
                if k[i]>=2:
                    kk=list(k)
                    kk[i]-=2
                    a=q[i].star()*F((M-k[i]+1)*(M-k[i]+2),2*M)
                    add(squeeze_HP,tuple(kk),a)
                add(passive_HP,k,B[i][i]*k[i])
                for j in range(n):
                    if i!=j and k[i]<M and k[j]>0:
                        kk=list(k)
                        kk[i]+=1
                        kk[j]-=1
                        add(passive_HP,tuple(kk),B[i][j]*F((k[i]+1)*(M-k[j]+1),M))
                        z=F(product_count(kk,M),product_count(k,M))
                        coefficient_square=z*F((k[i]+1)**2*(M-k[j]+1)**2,M*M)
                        exp2=F((k[i]+1)*k[j]*(M-k[i])*(M-k[j]+1),M*M)
                        assert coefficient_square==exp2
                        normalized+=1
            for a,b in ((squeezed,squeeze_HP),(passive,passive_HP)):
                found={}
                for s,v in a.items():
                    t=qp_weight(s,M,n)
                    if t in found:
                        assert found[t]==v
                    found[t]=v
                    checks+=1
                # Verify every legal bit string has the predicted coefficient.
                assert found==b
                assert len(a)==sum(product_count(t,M) for t in b)
                cases+=1
    return cases,checks,normalized


def product_count(k,M):
    v=1
    for j in k:
        v*=comb(M,j)
    return v


def kprod(A,B):
    return [[A[x//2][y//2]*B[x%2][y%2] for y in range(4)] for x in range(4)]


def pmul(A,c):
    return [[a*c for a in row] for row in A]


def verify_pauli():
    X=[[ZERO,ONE],[ONE,ZERO]]
    Y=[[ZERO,ROOTS[3]],[ROOTS[1],ZERO]]
    S=[[ZERO,ZERO],[ONE,ZERO]]
    SM=transpose(S)
    directions=[kprod(A,B) for A,B in product((X,Y),repeat=2)]
    out=0
    for q in (G(F(1,2)),G(F(0),F(1)),G(F(3,5),F(-4,5))):
        for c,d in ((S,S),(S,SM)):
            one=kprod(c,d)
            rev=transpose(one)
            full=mplus(pmul(one,q),pmul(rev,q.star()))
            coeffs=[]
            for U in directions:
                item=mm(U,full)
                coeffs.append(sum((item[i][i] for i in range(4)),ZERO)/4)
            assert all(not c0.y for c0 in coeffs)
            rebuilt=[[sum((V[i][j]*a for a,V in zip(coeffs,directions)),ZERO)
                      for j in range(4)] for i in range(4)]
            assert rebuilt==full
            out+=1
    return out


def verify_cayley():
    I=eye(2)
    V0=[[G(F(3,5)),G(F(-4,5))],[G(F(4,5)),G(F(3,5))]]
    points=[ONE,-ONE,ROOTS[1],ROOTS[3],G(F(3,5),F(4,5)),
            G(F(-9999,10001),F(200,10001))]
    ok=bad=0
    for a,b in product(points,repeat=2):
        assert a*a.star()==ONE and b*b.star()==ONE
        u=mm(mm(V0,diag((a,b))),transpose(V0))
        n=0
        for z in ROOTS:
            v=pmul(u,z)
            d,inv=detinv(mplus(I,v))
            if not d:
                bad+=1
                continue
            C=pmul(mm(msub(I,v),inv),ROOTS[3])
            assert transpose([[a.star() for a in row] for row in C])==C
            den=mplus(I,pmul(C,ROOTS[1]))
            assert mm(den,v)==msub(I,pmul(C,ROOTS[1]))
            n+=1
            ok+=1
        assert n>=2
    return ok,bad


def verify_creation_bound():
    rng=Random(148)
    checked=0
    for n in (2,3,4):
        for k in range(7):
            occ=[x for x in product(range(k+1),repeat=n) if sum(x)==k]
            for _ in range(3):
                u={}
                w=F(0)
                for x in occ:
                    norme=1
                    for s in x:
                        norme*=factorial(s)
                    for i in range(n):
                        r=F(rng.randrange(-4,5),7)
                        w+=r*r*norme
                        y=list(x)
                        y[i]+=1
                        y=tuple(y)
                        u[y]=u.get(y,F(0))+r
                t=F(0)
                for x,r in u.items():
                    norme=1
                    for s in x:
                        norme*=factorial(s)
                    t+=r*r*norme
                assert t<=(k+1)*w
                checked+=1
    return checked


if __name__=="__main__":
    print("Dicke sectors, explicit populations, normalized HP checks:",*verify_dicke())
    print("Pauli blocks:",verify_pauli())
    print("Cayley cases, rejected cut:",*verify_cayley())
    print("exact creation-array bounds:",verify_creation_bound())
    print("PASS")

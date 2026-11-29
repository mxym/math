"""Exact signed ordered characteristic checks for FactorOrderedGaussianFluctuations.md."""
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



from math import factorial


def ms(A,c):
    return [[x*c for x in row] for row in A]


def mat(a):
    return [[G.get(v) for v in r] for r in a]


I=eye(2)
X=mat(((0,1),(1,0)))
Z=mat(((1,0),(0,-1)))
Y=mat(((0,ROOTS[3]),(ROOTS[1],0)))
E01=mat(((0,1),(0,0)))
E10=transpose(E01)
PROJ=ms(mplus(I,X),F(1,2))


def dag(A):
    return [[x.star() for x in r] for r in transpose(A)]


def tc(A):
    return sum((r[i] for i,r in enumerate(A)),ZERO)


def hsp(A,B):
    return sum((x.star()*y for a,b in zip(A,B) for x,y in zip(a,b)),ZERO)


def comm(A,B):
    return msub(mm(A,B),mm(B,A))


def mt(*A):
    if len(A)==1:
        return A[0]
    A0,*others=A
    rem=mt(*others)
    o=len(rem)
    return [[A0[i//o][j//o]*rem[i%o][j%o]
             for j in range(len(A0)*o)] for i in range(len(A0)*o)]


def extend(n,loc):
    return mt(*(loc.get(i,I) for i in range(n)))


def zero(n):
    return ms(eye(n),0)



from math import factorial


def ix(y):
    z=0
    for b in y:
        z=(z<<1)|b
    return z


def creator_extract(A,n):
    # Independent extraction directly from the global vacuum source, then
    # reapply each support creator tensored with identity on its complement.
    C=zero(1<<n)
    source=[r[0] for r in A]
    g=[F(0)]*n
    for y,a in enumerate(source):
        if not y or not a:
            continue
        for x in range(1<<n):
            if not x&y:
                C[x|y][x]+=a
        for i in range(n):
            if y&(1<<(n-i-1)):
                g[i]+=abs(a.x)+abs(a.y)
    return C,max(g,default=0)


def center(A):
    return msub(A,ms(eye(len(A)),A[0][0]))


def generate(n,p,rng):
    D=1<<n
    ans=[]
    for j in range(p):
        if j==0:
            h=extend(n,{0:Z}) # zero source but nontrivial residual
        elif j==1:
            h=mplus(extend(n,{0:X}),ms(extend(n,{0:Z,n-1:X}),F(3,5)))
        elif j==2:
            h=mplus(extend(n,{0:Y}),ms(extend(n,{0:Y,n-1:X}),F(2,7)))
        else:
            h=zero(D)
            for a in range(6):
                s=tuple(sorted(rng.sample(range(n),rng.randrange(1,n+1))))
                a=extend(n,{i:rng.choice((X,Y,Z)) for i in s})
                h=mplus(h,ms(a,F(rng.randrange(-5,6),rng.randrange(1,5))))
        ans.append(center(h))
    return ans


def reduced_colnorm2(A):
    return sum((a[0].star()*a[0]).x for a in A)


def exp_coeff(A,N,theta):
    x=[eye(len(A))]
    for d in range(1,N+1):
        x.append(ms(mm(x[-1],A),ROOTS[1]*theta/F(d)))
    return x


def series_prod(a,b,N):
    ans=[]
    for j in range(N+1):
        z=zero(len(a[0]))
        for i in range(j+1):
            term=mm(a[i],b[j-i])
            z=mplus(z,term)
        ans.append(z)
    return ans


def series_error(A,E,t,N):
    # Integral of i exp(i(st-v)A) E exp(i v A) dv. The beta
    # factors cancel the two series factorials to a single degree factorial.
    power=[eye(len(A))]
    for _ in range(N-1):
        power.append(mm(power[-1],A))
    out=[zero(len(A))]
    w=ONE
    for r in range(1,N+1):
        w=w*ROOTS[1]*t/r
        M=zero(len(A))
        for h in range(r):
            M=mplus(M,mm(mm(power[h],E),power[r-1-h]))
        out.append(ms(M,w))
    return out


def coefficients(A,t,degree=5):
    D=len(A[0])
    s=[eye(D)]+[zero(D)]*degree
    for H,x in zip(A,t):
        s=series_prod(s,exp_coeff(H,degree,x),degree)
    return [w[0][0] for w in s]


def fixture(A,t,n,N=4):
    p=len(t)
    D=1<<n
    arrays=[creator_extract(a,n) for a in A]
    C=[a for a,_ in arrays]
    g=[x for _,x in arrays]
    R=[msub(h,mplus(c,dag(c))) for h,c in zip(A,C)]
    assert all(not x[0] for a in R for x in a)
    f=[reduced_colnorm2(a) for a in A]
    E={}
    F0={}
    G0={}
    overs=0
    for j,l in product(range(p),repeat=2):
        assert comm(dag(C[j]),dag(C[l]))==zero(D)
        G0[j,l]=mm(A[j],A[l])[0][0]
        assert G0[j,l]==mm(A[l],A[j])[0][0].star()
        cross=msub(comm(dag(C[j]),C[l]),ms(eye(D),G0[j,l]))
        assert not cross[0][0]
        assert reduced_colnorm2(cross)<=g[l]*g[l]*f[j]
        overs+=bool(reduced_colnorm2(cross))
        E[j,l]=msub(comm(dag(C[j]),A[l]),ms(eye(D),G0[j,l]))
        F0[j,l]=comm(R[j],A[l])
        assert not E[j,l][0][0] and not F0[j,l][0][0]
    tot=sum((t[j]*t[j]*G0[j,j] for j in range(p)),ZERO)+sum(
                      (2*t[j]*t[l]*G0[j,l] for j in range(p) for l in range(j+1,p)),ZERO)
    real_check=zero(D)
    for j in range(p):
        real_check=mplus(real_check,ms(A[j],t[j]))
    assert tot.x==reduced_colnorm2(real_check)
    phi=coefficients(A,t,N+1)
    unis=[exp_coeff(h,N,x) for h,x in zip(A,t)]
    errs=[ZERO]*(N+1)
    for l in range(p):
        z=zero(D)
        for j in range(p):
            term=(mplus(E[j,l],F0[j,l]) if j<=l else dag(E[j,l]))
            z=mplus(z,ms(term,t[j]))
        u=series_error(A[l],z,t[l],N)
        w=[eye(D)]+[zero(D)]*N
        for j in range(p):
            w=series_prod(w,u if j==l else unis[j],N)
        for j,h in enumerate(w):
            errs[j]+=ROOTS[1]*h[0][0]
    for j in range(N+1):
        assert (j+1)*phi[j+1]+(tot*phi[j-1] if j else ZERO)==errs[j]
    return p*p,overs,N+1


if __name__=="__main__":
    rng=Random(154)
    stats=[0,0,0]
    for n in (2,3):
        for rep in range(5):
            p=3+(rep%3)
            A=generate(n,p,rng)
            t=[F((j+2)*(-1)**(rep+j),j+3) for j in range(p)]
            ans=fixture(A,t,n)
            stats=[a+b for a,b in zip(stats,ans)]
    w=coefficients([X,Y],[F(1),F(1)],3)
    v=coefficients([Y,X],[F(1),F(1)],3)
    assert w[2]==G(F(-1),F(-1)) and v[2]==w[2].star()
    print("complex commutators, nonzero mixed-order sources, signed radial coefficients:",*stats)
    print("PASS")

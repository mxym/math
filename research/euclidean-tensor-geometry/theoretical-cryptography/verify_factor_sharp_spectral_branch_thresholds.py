"""Exact covariance and smoothing identities for FactorSharpSpectralBranchThresholds.md."""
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



def center(A):
    return msub(A,ms(eye(len(A)),A[0][0]))


def cov(A,B):
    return mm(A,B)[0][0]


def q_word(W):
    ans=ZERO
    for i,(t,A) in enumerate(W):
        ans+=t*t*cov(A,A)
        for s,B in W[i+1:]:
            ans+=2*s*t*cov(A,B)
    return ans


def displaced_check():
    rng=Random(155)
    ct=nonzero=0
    cand=[X,Y,Z,center(mplus(X,Y)),
          center(mplus(X,ms(Z,F(3,4)))),center(mplus(Y,ms(Z,F(-1,11))))]
    for j in range(30):
        V=[(F((-1)**(j+i)*(i+2),j+i+3),rng.choice(cand)) for i in range(1+j%7)]
        A=rng.choice(cand)
        left=[(-t,B) for t,B in reversed(V)]
        assert not q_word(left+V)
        mean=2*sum(t*cov(B,A).y for t,B in V)
        for s in (F(-3,7),F(2,5),F(0),F(-1)):
            q=q_word(left+[(s,A)]+V)
            assert q==s*s*cov(A,A)-2*s*mean*ROOTS[1]
            ct+=1
            nonzero+=bool(q.y)
    assert nonzero>0
    # X pulse on the vacuum shifts the Y Gaussian in the positive direction.
    assert q_word([(F(-1,2),X),(F(1),Y),(F(1,2),X)])==ONE-2*ROOTS[1]
    return ct,nonzero


def wprod(a,n=2):
    p=eye(n)
    for s in a:
        p=mm(p,s)
    return p


def telescope_check():
    p0=[ms(mplus(I,A),F(1,2)) for A in (X,Y,Z)]
    q0=[mplus(ms(I,F(1,4)),ms(P,F(1,2))) for P in p0]
    rng=Random(156)
    carry=[X,Y,Z,diag((ONE,ROOTS[1])),I,ms(X,ROOTS[1])]
    tested=0
    for r in range(1,7):
        for _ in range(15):
            u=rng.choices(carry,k=r+1)
            labels=[rng.randrange(3) for _ in range(r)]
            p=[p0[l] for l in labels]
            q=[q0[l] for l in labels]
            # Forward block j is P_j U_j, terminal U_r. Arguments listed in
            # operator product order, so the earlier Q blocks sit to the right.
            fp=[mm(P,U) for P,U in zip(p,u)]
            fq=[mm(Q,U) for Q,U in zip(q,u)]
            W0=mm(u[-1],wprod(fp[::-1]))
            W1=mm(u[-1],wprod(fq[::-1]))
            D0=zero(2)
            for j in range(r):
                L=mm(u[-1],wprod(fp[:j:-1]))
                R=mm(u[j],wprod(fq[j-1::-1])) if j else u[j]
                D0=mplus(D0,mm(mm(L,msub(p[j],q[j])),R))
            assert msub(W0,W1)==D0
            assert (mm(dag(W0),W0)[0][0]).x>=0
            assert (mm(dag(W1),W1)[0][0]).x>=0
            tested+=1
    return tested


def fejer_fixture():
    # Exact four-point periodic grid (discrete structural fixture). For
    # N<4 the Fejer kernels have unit average; alias handling is explicit
    # in the Fourier computation, which uses all signed frequencies.
    count=0
    for N in (1,2,3):
        K=[]
        for z in range(4):
            G0=sum((ROOTS[(j*z)%4] for j in range(N+1)),ZERO)
            k=(G0*G0.star()).x/(N+1)
            assert k>=0
            K.append(k)
        assert sum(K)==4
        for seq in product((F(0),F(1,3),F(4,5),F(1)),repeat=4):
            for x in range(4):
                conv=sum(seq[i]*K[(x-i)%4] for i in range(4))/4
                assert 0<=conv<=1
                val=ZERO
                for j in range(-N,N+1):
                    coeff=sum((seq[i]*ROOTS[(-i*j)%4] for i in range(4)),ZERO)/4
                    assert (coeff*coeff.star()).x<=1
                    z=F(N+1-abs(j),N+1)
                    val+=z*coeff*ROOTS[(x*j)%4]
                assert val==G(conv)
                count+=1
    return count


if __name__=="__main__":
    print("displaced covariance fixtures, nontrivial phases:",*displaced_check())
    print("ordered telescope fixtures:",telescope_check())
    print("Fejer positive grid and Fourier fixture values:",fejer_fixture())
    print("PASS")

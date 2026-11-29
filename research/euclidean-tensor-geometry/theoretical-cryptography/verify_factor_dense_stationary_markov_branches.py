"""Exact stationary two-site Markov fixtures for FactorDenseStationaryMarkovBranches.md."""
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



def root(a,b):
    return diag((G(a),G(b)))


def basis_on(r):
    return [r,diag((-r[1][1],r[0][0])),E01,E10]


def disip(F0,O,backward=True):
    A=mm(dag(F0),F0)
    if backward:
        X0=mm(mm(dag(F0),O),F0)
    else:
        X0=mm(mm(F0,O),dag(F0))
    return msub(X0,ms(mplus(mm(A,O),mm(O,A)),F(1,2)))


def check_psd(A):
    t=len(A)
    assert dag(A)==A
    while t:
        assert all(A[i][i].x >= 0 for i in range(t))
        j=next((i for i in range(t) if A[i][i]),None)
        if j is None:
            assert all(not a for row in A for a in row)
            return
        D=A[j][j]
        I0=[i for i in range(t) if i!=j]
        A=[[A[i][k]-A[i][j]*A[j][k]/D for k in I0] for i in I0]
        t-=1


def check_pairs():
    cov=src=tilted=exact=0
    for a,b in ((F(3,5),F(4,5)),(F(7,25),F(24,25)),(F(12,13),F(5,13))):
        r=root(a,b)
        R=mt(r,r)
        RI=detinv(R,True)[1]
        T=mm(R,R)
        c=(b/a)**2
        l1,l2=extend(2,{0:E01}),extend(2,{1:E01})
        Z1=extend(2,{0:Z})
        exch=mplus(mm(dag(l1),l2),mm(dag(l2),l1))
        H=mplus(ms(exch,F(4,7)),ms(Z1,F(37,11)))
        assert comm(H,T)==zero(4)
        local=basis_on(r)
        B=[(int(i!=0)+int(j!=0),mt(local[i],local[j]))
           for i,j in product(range(4),repeat=2)]
        assert all(hsp(x,y)==G(F(i==j)) for i,(_,x) in enumerate(B) for j,(_,y) in enumerate(B))
        for sig in (-1,1):
            L=mplus(l1,ms(l2,sig))
            LL=dag(L)
            fwd=mplus(disip(L,T,False),ms(disip(LL,T,False),c))
            assert fwd==zero(4)
            assert mplus(disip(L,eye(4),False),ms(disip(LL,eye(4),False),c))!=zero(4)
            def only(o,l):
                return mplus(disip(l,o),ms(disip(dag(l),o),c))
            cross=msub(msub(only(Z1,L),only(Z1,l1)),only(Z1,l2))
            assert cross==ms(exch,sig*(1-c)) and cross!=zero(4)
            for m,x in B:
                assert m==2 or hsp(x,mm(cross,R))==ZERO
            src+=1
            for useh in (False,True):
                def G0(O):
                    a0=only(O,L)
                    return mplus(a0,ms(comm(H,O),ROOTS[1])) if useh else a0
                def G1(X):
                    return mm(G0(mm(X,RI)),R)
                S=[G1(x) for _,x in B]
                RR=[[hsp(x,v) for v in S] for _,x in B]
                assert all(not x for x in RR[0]) and all(not a0[0] for a0 in RR)
                for i,j in product(range(len(B)),repeat=2):
                    if abs(B[i][0]-B[j][0])>1:
                        assert not RR[i][j]
                assert any(RR[i][j] for i,j in product(range(len(B)),repeat=2)
                           if B[i][0]==2 and B[j][0]==1)
                Dr=ms(mplus(RR,dag(RR)),F(-1,2))
                check_psd(Dr)
                KP=ms(msub(RR,dag(RR)),ROOTS[3]/2)
                assert dag(KP)==KP and all(not KP[j][0] and not Dr[j][0]
                                          for j in range(len(B)))
                for e in (F(3,2),F(5,4)):
                    D0=diag([G(e**m) for m,_ in B])
                    DI=diag([G(e**(-m)) for m,_ in B])
                    delta=msub(mm(mm(D0,RR),DI),RR)
                    for i,j in product(range(len(B)),repeat=2):
                        rr=B[i][0]-B[j][0]
                        assert delta[i][j]==RR[i][j]*(e**rr-1)
                        tilted+=1
                x=extend(2,{0:PROJ})
                y=mm(x,R)
                for k in range(5):
                    assert y==mm(x,R)
                    x=ms(G0(x),F(1,k+1))
                    y=ms(G1(y),F(1,k+1))
                    exact+=1
                cov+=1
    return src,cov,tilted,exact


def check_transport():
    p0=(F(3,5),F(4,5))
    p1=(F(5,13),F(12,13))
    b=root(*p0)
    a=root(*p1)
    Ta,Tb=mm(a,a),mm(b,b)
    ai=detinv(a,True)[1]
    counted=0
    for t in (F(1,9),F(1,4),F(1,3)):
        reset=ms(msub(Ta,ms(Tb,t)),1/(1-t))
        assert tc(reset)==ONE and all(reset[i][i].x>0 for i in range(2))
        def forward(X):
            return mplus(ms(X,t),ms(reset,(1-t)*tc(X)))
        def dagger(O):
            return mplus(ms(O,t),ms(I,(1-t)*tc(mm(reset,O))))
        assert forward(Tb)==Ta and dagger(I)==I
        Y=[mm(dagger(mm(x,ai)),b) for x in basis_on(a)]
        T=[[hsp(u,x) for x in Y] for u in basis_on(b)]
        assert T[0][0]==ONE and all(not T[0][j] and not T[j][0] for j in range(1,4))
        check_psd(msub(eye(4),mm(dag(T),T)))
        counted+=1
    return counted


if __name__=="__main__":
    print("nonunital stationary pairs, contractive generators, tilted entries, Taylor identities:",
          *check_pairs())
    print("nonunitary product-reference transport:",check_transport())
    print("PASS")

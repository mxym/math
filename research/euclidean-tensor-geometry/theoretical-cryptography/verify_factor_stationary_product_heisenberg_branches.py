"""Exact operator-space fixtures for FactorStationaryProductHeisenbergBranches.md."""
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


def structure(roots,ver):
    n=len(roots)
    tau=[mm(r,r) for r in roots]
    h=[]
    pairs=[]
    dirs=[X,Y,Z]
    for i in range(n):
        h.append(ms(Z,F((-1)**i*(1+i+2*ver),7)))
        for j in range(i+1,n):
            # Individual XX and YY fail to commute with nontracial tau;
            # the paired coefficient cancels creation/destruction.
            if roots[i]==roots[j]:
                for a in (0,1):
                    pairs.append((i,j,a,a,F(2+i+j+ver,5)))
                pairs.extend([(i,j,0,1,F(ver-j,3)),
                              (i,j,1,0,F(j-ver,3))])
            pairs.append((i,j,2,2,F(3-i+ver*j,11)))
    hstar=[l for l in h]
    means=[[tc(mm(r,A)) for A in dirs] for r in tau]
    hs=zero(1<<n)
    cs=zero(1<<n)
    raw=zero(1<<n)
    for i,j,a,c,w in pairs:
        aj,ac=dirs[a],dirs[c]
        raw=mplus(raw,ms(extend(n,{i:aj,j:ac}),w))
        hstar[i]=mplus(hstar[i],ms(aj,w*means[j][c]))
        hstar[j]=mplus(hstar[j],ms(ac,w*means[i][a]))
        ai0=msub(aj,ms(I,means[i][a]))
        aj0=msub(ac,ms(I,means[j][c]))
        cs=mplus(cs,ms(extend(n,{i:ai0,j:aj0}),w))
    for i in range(n):
        raw=mplus(raw,extend(n,{i:h[i]}))
        hs=mplus(hs,extend(n,{i:hstar[i]}))
        assert all(not x for row in comm(hstar[i],tau[i]) for x in row)
    assert all(not x for row in comm(raw,mt(*tau)) for x in row)
    d0=msub(msub(raw,hs),cs)
    assert d0==ms(eye(1<<n),d0[0][0])
    return raw,hs,cs,pairs


def root(a,b):
    return diag((G(a),G(b)))


def basis_on(r):
    return [r,diag((-r[1][1],r[0][0])),E01,E10]


def liouville_identity():
    tested=zerovar=nonlocal_checks=0
    for roots in ([root(F(3,5),F(4,5))]*2,
                  [root(F(5,13),F(12,13))]*2,
                  [root(F(3,5),F(4,5)),root(F(4,5),F(3,5))]):
        n=len(roots)
        allbasis=[(sum(bool(j) for j in js),mt(*(basis_on(r)[j] for r,j in zip(roots,js))))
                  for js in product(range(4),repeat=n)]
        assert all(hsp(a,b)==G(F(i==j)) for i,(_,a) in enumerate(allbasis)
                   for j,(_,b) in enumerate(allbasis))
        for ver in (0,1,2):
            H,Hstar,C,terms=structure(roots,ver)
            ref=mt(*roots)
            assert comm(H,ref)==comm(Hstar,ref)==comm(C,ref)==zero(1<<n)
            zerovar+=1
            for m,u in allbasis:
                full=comm(H,u)
                loc=comm(Hstar,u)
                # Expand both centered L and R maps independently in the
                # doubled tensor space; scalar-in-H parts necessarily cancel.
                tau=[mm(r,r) for r in roots]
                dirs=[X,Y,Z]
                rem=zero(1<<n)
                for i,j,a,c,w in terms:
                    A=extend(n,{i:dirs[a]})
                    B=extend(n,{j:dirs[c]})
                    a0=tc(mm(tau[i],dirs[a]))
                    c0=tc(mm(tau[j],dirs[c]))
                    # (L_A-a0 I)(L_B-c0 I)−(R_A-a0 I)(R_B-c0 I)
                    z0=msub(mm(B,u),ms(u,c0))
                    z1=msub(mm(u,B),ms(u,c0))
                    v0=msub(mm(A,z0),ms(z0,a0))
                    v1=msub(mm(z1,A),ms(z1,a0))
                    rem=mplus(rem,ms(msub(v0,v1),w))
                assert rem==comm(C,u) and full==mplus(loc,rem)
                for j,v in allbasis:
                    if j!=m:
                        assert hsp(v,loc)==ZERO
                    if abs(j-m)>1:
                        # Under exact stationarity pair creation and
                        # destruction cancel, even beyond the required band.
                        assert hsp(v,full)==ZERO
                    nonlocal_checks+=1
                tested+=1
    return tested,zerovar,nonlocal_checks


def exp_series(H,k,s):
    v=[eye(len(H))]
    for i in range(1,k+1):
        v.append(ms(mm(H,v[-1]),s/F(i)))
    return v


def heis_direct(E,H,p):
    a=exp_series(H,p,ROOTS[1])
    b=exp_series(H,p,ROOTS[3])
    out=[]
    for i in range(p+1):
        v=zero(len(H))
        for j in range(i+1):
            v=mplus(v,mm(mm(a[j],E),b[i-j]))
        out.append(v)
    return out


def heis_liouville(X,H,k):
    a=[X]
    for i in range(1,k+1):
        a.append(ms(comm(H,a[-1]),ROOTS[1]/F(i)))
    return a


def verify_branch():
    # The local Kraus is a non-thermal projector; its right representative
    # differs from multiplying by the bare Kraus operator.
    roots=[root(F(3,5),F(4,5))]*2
    S=mt(*roots)
    SI=detinv(S,True)[1]
    H1,*_=structure(roots,0)
    H2,*_=structure(roots,1)
    assert comm(H1,H2)!=zero(4)
    m=extend(2,{0:PROJ})
    e=extend(2,{1:PROJ})
    u=mm(mm(SI,m),S)
    assert u!=m
    l0=heis_liouville(mm(e,S),H2,4)
    r0=heis_direct(e,H2,4)
    special=mt(PROJ,mm(roots[1],roots[1]))
    pweight=tc(mm(mm(special,special),mm(SI,SI)))
    product_res=ONE
    for x,v in zip((PROJ,mm(roots[1],roots[1])),roots):
        t=mm(v,v)
        ti=detinv(t,True)[1]
        b=msub(x,t)
        assert tc(mm(mm(x,x),ti))==ONE+tc(mm(mm(b,b),ti))
        product_res*=tc(mm(mm(x,x),ti))
    assert pweight==product_res
    p=mm(special,SI)
    total=0
    for a,b in zip(l0,r0):
        assert a==mm(b,S)
        a1=mm(mm(dag(m),a),u)
        b1=mm(mm(dag(m),b),m)
        assert a1==mm(b1,S)
        x=heis_liouville(a1,H1,4)
        y=heis_direct(b1,H1,4)
        for c,d in zip(x,y):
            assert c==mm(d,S)
            assert hsp(p,c)==tc(mm(special,d))
            total+=1
    v=extend(2,{0:X})
    R2=mm(mm(v,S),dag(v))
    assert R2!=S
    assert mm(mm(dag(v),mm(e,R2)),v)==mm(mm(mm(dag(v),e),v),S)
    return total


def verify_dense_example():
    count=0
    for r in range(1,6):
        n=1<<r
        W=[[(-1)**((x&y).bit_count()) for y in range(n)] for x in range(n)]
        C=mm(W,transpose(W))
        assert C==[[n*int(i==j) for j in range(n)] for i in range(n)]
        f=sum(F(W[i][j]**2,n) for i,j in product(range(n),repeat=2) if i!=j)
        assert f==n-1
        count+=1
    return count


def verify_stationary_dissipation():
    ct=0
    for a,b in ((F(3,5),F(4,5)),(F(5,13),F(12,13)),(F(8,17),F(15,17))):
        r=root(a,b)
        rinv=detinv(r,True)[1]
        bb=basis_on(r)
        for k in (F(0),F(5,7),F(1<<80)):
            rr=ONE+G(k)
            def dstar(o):
                out=zero(2)
                for J0,rate in ((E01,rr*a*a),(E10,rr*b*b),(Z,G(k))):
                    A=mm(dag(J0),J0)
                    o0=mm(mm(dag(J0),o),J0)
                    o1=ms(mplus(mm(A,o),mm(o,A)),F(1,2))
                    out=mplus(out,ms(msub(o0,o1),rate))
                return out
            # Validate exact vacuum, orthogonal complement, dissipativity
            # and action-free rates against explicit weighted adjoint maps.
            laws=[ZERO,-rr,-rr/2-G(2*k),-rr/2-G(2*k)]
            for i,u in enumerate(bb):
                y=mm(dstar(mm(u,rinv)),r)
                assert y==ms(u,laws[i])
                assert laws[i].x<=0 and not laws[i].y
                ct+=1
    return ct


if __name__=="__main__":
    print("centered Liouville identities, zero sources, support-band checks:",*liouville_identity())
    print("weighted noncommuting branch coefficients:",verify_branch())
    print("dense thermal coupling fixtures:",verify_dense_example())
    print("weighted stationary relaxation eigen-actions:",verify_stationary_dissipation())
    print("PASS")

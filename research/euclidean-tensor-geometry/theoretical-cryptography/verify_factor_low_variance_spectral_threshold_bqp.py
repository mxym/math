"""Exact clock and variance fixtures for FactorLowVarianceSpectralThresholdBQP.md."""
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



from math import comb


def rank(A):
    a=[list(r) for r in A]
    b=0
    for c in range(len(a[0])):
        nx=next((j for j in range(b,len(a)) if a[j][c]),None)
        if nx is None:
            continue
        a[b],a[nx]=a[nx],a[b]
        d=a[b][c]
        a[b]=[x/d for x in a[b]]
        for j in range(b+1,len(a)):
            v=a[j][c]
            if v:
                a[j]=[x-v*y for x,y in zip(a[j],a[b])]
        b+=1
        if b==len(a):
            break
    return b


def mv(A,x):
    return [sum((a*b for a,b in zip(r,x)),ZERO) for r in A]


def br(a,b):
    return sum((x.star()*y for x,y in zip(a,b)),ZERO)


def addblock(B,b,p,c,r=2):
    for i,j in product(range(r),repeat=2):
        B[r*p+i][r*c+j]+=b[i][j]


def reflection_gates(u):
    return [u,ms(Z,-1),dag(u)]


def check_legal():
    bits=checks=0
    for M in range(5,14):
        for theta in [(F(3,5),F(4,5)),(F(7,25),F(24,25)),(F(12,13),F(5,13))]:
            c,s=theta
            t=mat(((c,-s),(s,c)))
            gates=[I]*(M-4)+reflection_gates(t)+[I]
            hist=[I]
            for g in gates:
                hist.append(mm(g,hist[-1]))
            W=hist[-1]
            assert mm(W,W)==I and dag(W)==W
            P=ms(mplus(I,W),F(1,2))
            B=zero(2*M)
            Q=zero(2*M)
            C=zero(2*M)
            T=zero(2*M)
            for j in range(M):
                addblock(B,gates[j],(j+1)%M,j)
                addblock(Q,hist[j],j,j)
                addblock(T,I if j+1<M else W,(j+1)%M,j)
                for k in range(M):
                    addblock(C,ms(P,F(1,M)),j,k)
            assert mm(mm(dag(Q),B),Q)==T
            assert mm(dag(B),B)==eye(2*M)
            K=msub(ms(eye(2*M),2),mplus(B,dag(B)))
            proj=mm(mm(Q,C),dag(Q))
            assert dag(proj)==proj and mm(proj,proj)==proj and mm(K,proj)==zero(2*M)
            assert rank(K)==2*M-1
            weights=[F((i+2)*(M-i),M*M) if i<M-4 else F(0)
                     for i in range(M)]
            wave=[G(weights[i//2]) if i%2==0 else ZERO for i in range(2*M)]
            assert mv(dag(Q),wave)==wave
            actual=br(wave,mv(proj,wave)).x
            assert actual==sum(weights)**2*P[0][0].x/M
            checks+=1
            bits+=M
    return checks,bits


def weak_coeff(M):
    from math import isqrt
    k=isqrt(M)
    assert k*k==M
    t=F(1,2*k)
    return (1-t*t)/(1+t*t),2*t/(1+t*t)


def ramp(x):
    if x<=0:
        return F(0)
    if x>=1:
        return F(1)
    return 3*x*x-2*x*x*x


def rot(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)


def profile(M,s):
    from math import isqrt
    rt=isqrt(M)
    assert rt*rt==M
    r=M-s-1
    B=M//100
    z=[ramp(F(i,B))*ramp(F(r-1-i,B)) if i<r else F(0) for i in range(M)]
    assert 100*z.count(1)>=97*M
    return [rot(q/(2*rt)) for q in z]


def moments_from_edges(data):
    # Exact sine/cosine differences in adapted single-site coordinates.
    sn=[]
    cs=[]
    for i,(a,b) in enumerate(data):
        c,d=data[(i+1)%len(data)]
        sn.append(a*d-b*c)
        cs.append(a*c+b*d)
    r=[s*c for s,c in zip(sn,cs)]
    mean=sum(s*s for s in sn)
    var=sum((e-r[i-1])**2 for i,e in enumerate(r))+sum(s**4 for s in sn)
    return mean,var


def weak_fixture():
    cnt=0
    for M,s in ((400,3),(625,4),(900,6),(1024,7)):
        data=profile(M,s)
        v0=sum(b*b for a,b in data)
        assert F(97,100)*F(127,128)<=v0<=1
        w0=F(1)
        for a,b in data:
            assert a*a+b*b==1 and 0<=M*b*b<=1
            w0*=a*a
        c0=w0*sum(b/a for a,b in data)**2/M
        assert F(1,3)<w0<F(2,5) and F(97,100)**2/3 < c0<=1
        assert w0+F(99,100)*c0>F(3,5) and w0+F(1,100)*c0<F(9,20)
        mu,v=moments_from_edges(data)
        assert 0 < mu*M*M < 10**8
        assert 0 < v*M**4 < 10**10
        cnt+=1
    return cnt


def exact_source_cancellation():
    rng=Random(156)
    out=0
    for r in (2,3,4):
        M=r+4
        N=1<<M
        angles=[rot(F(rng.randrange(1,8),25)) for _ in range(r)]+[(F(1),F(0))]*4
        # The three work gates all lie strictly inside active clock sites.
        t=mat(((F(3,5),F(-4,5)),(F(4,5),F(3,5))))
        gates=[I]*r+reflection_gates(t)+[I]
        def amps(k):
            a=F(1)
            for i,ab in enumerate(angles):
                a*=ab[(k>>i)&1]
            return a
        wave=[G(amps(q)) if v==0 else ZERO for q in range(N) for v in (0,1)]
        assert br(wave,wave)==ONE
        source=[ZERO]*(2*N)
        for k in range(2*N):
            if not wave[k]:
                continue
            q,w=divmod(k,2)
            for i in range(M):
                j=(i+1)%M
                x,y=(q>>i)&1,(q>>j)&1
                if x==y:
                    continue
                if gates[i]!=I:
                    raise AssertionError("nonidle term acts on vacuum product")
                source[k]+=wave[k]
                source[2*(q^(1<<i)^(1<<j))+w]-=wave[k]
        mu=br(wave,source).x
        v=br(source,source).x-mu*mu
        assert (mu,v)==moments_from_edges(angles)
        out+=1
    return out


def check_local_blocks():
    M=4
    n=1<<M
    D=2*n
    t=mat(((F(3,5),F(-4,5)),(F(4,5),F(3,5))))
    gg=[I]+reflection_gates(t)
    K=zero(D)
    ad,bd=weak_coeff(M)
    wave=[G(ad**(M-q.bit_count())*bd**q.bit_count()) if w==0 else ZERO
          for q in range(n) for w in (0,1)]
    nonidle=[]
    for s,W in enumerate(gg):
        c=(s+1)%M
        H=zero(D)
        count=0
        for q in range(n):
            b0,b1=(q>>s)&1,(q>>c)&1
            if b0==b1:
                continue
            u=q^(1<<s)^(1<<c)
            addblock(H,I,q,q)
            addblock(H,ms(W if b0 else dag(W),-1),u,q)
            count+=1
        assert count==n//2
        assert mm(H,H)==ms(H,2) and dag(H)==H
        assert all(not z for i,r in enumerate(H) for j,z in enumerate(r)
                   if (i//2).bit_count()!=(j//2).bit_count())
        src=mv(H,wave)
        if W==I:
            assert not any(src)
        else:
            v=br(src,src).x-br(wave,src).x**2
            assert 0<=v<=F(8,M)
            nonidle.append(src)
        K=mplus(K,H)
    for i in range(D):
        K[i][i]+=F((i//2).bit_count(),M)
    assert not any(K[0]) and not any(K[1])
    for op in (0,2,3,4):
        ii=[i for i in range(D) if (i//2).bit_count()==op]
        assert all(K[i][i].x>=F(op,M) for i in ii)
    return M,D,len(nonidle)


def work_usage():
    used=0
    logical=4
    for r in (5,30,75,200):
        work=[0]*logical
        loc=list(range(logical))
        gate_support=[]
        for j in range(r):
            target=(j%logical,(j+1)%logical) if j%2 else (j%logical,)
            old=[loc[q] for q in target]
            gate_support.append(tuple(old))
            for q in target:
                at=len(work)
                work.append(0)
                gate_support.append((loc[q],at))
                loc[q]=at
        for row in gate_support:
            for q in row:
                work[q]+=1
        assert max(work)<=3
        W=[2*z+int(q==loc[-1]) for q,z in enumerate(work)]
        assert max(W)<=7
        used+=len(work)
    return used


if __name__=="__main__":
    print("cyclic exact gauge/kernel fixtures and clock levels:",*check_legal())
    print("tapered profile and exact probability bounds:",weak_fixture())
    print("full source versus adapted variance cancellation:",exact_source_cancellation())
    print("local PSD blocks, basis states, nonidle variance fixtures:",*check_local_blocks())
    print("wire-unrolled participation fixtures:",work_usage())
    print("PASS")

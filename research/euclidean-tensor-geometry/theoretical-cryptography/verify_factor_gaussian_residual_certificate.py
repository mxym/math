"""Exact mixed insertion and residual checks for FactorGaussianResidualCertificate.md."""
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



from math import factorial


def put(a,j,v):
    v=G.get(v)
    if v:
        w=a.get(j,ZERO)+v
        if w:
            a[j]=w
        else:
            a.pop(j,None)


def ps(*rows):
    out={}
    for a in rows:
        for j,v in a.items():
            put(out,j,v)
    return out


def pc(a,c):
    return {j:v*c for j,v in a.items() if v*c}


def pm(a,b,k=10):
    out={}
    for x,u in a.items():
        for y,v in b.items():
            z=tuple(i+j for i,j in zip(x,y))
            if sum(z)<=k:
                put(out,z,u*v)
    return out


def coord(j,n=4):
    return {tuple(int(i==j) for i in range(n)):ONE}


def pe(a,k=10):
    ni=len(next(iter(a))) if a else 4
    one={(0,)*ni:ONE}
    cur=one
    out=one
    for j in range(1,k+1):
        cur=pc(pm(cur,a,k),F(1,j))
        if not cur:
            break
        out=ps(out,cur)
    return out


def verify_insertion():
    got=0
    et=N=5
    z,w,x,y=map(coord,range(4))
    xx,yy=coord(0,2),coord(1,2)
    iq=ROOTS[1]
    plus=ps(pc(xx,iq),pc(yy,-1))
    minus=ps(pc(xx,iq),yy)
    for s in (F(1,7),F(1,3),F(1,2),F(4,5)):
        a=(1+s*s)/(2*(1-s*s))
        cross=s/(1-s*s)
        D=a+F(1,2)
        cond=a-cross*cross/D
        dq=ps(z,w)
        dp=pc(ps(z,pc(w,-1)),-iq)
        expo=ps(pm(z,w),pc(ps(pm(dq,dq),pm(dp,dp)),-F(1,4)/D),
                pc(ps(pm(x,dq),pc(pm(y,dp),-1)),iq*cross/D),
                pc(ps(pm(x,x),pm(y,y)),-cond))
        cov=pc(pe(expo,11),1/D)
        assert cond==F(1,2)
        # Independent two-mode squeezed state number expansion on A. In B
        # apply exp((ix-y)b†+(ix+y)b) in unnormalized number kets term by term.
        for bra in range(4):
            cur={bra:{(0,0):ONE}}
            exp={bra:{(0,0):ONE}}
            for j in range(1,N+1):
                nxt={}
                for l,p in cur.items():
                    nxt[l+1]=ps(nxt.get(l+1,{}),pc(pm(plus,p,N),F(1,j)))
                    if l:
                        nxt[l-1]=ps(nxt.get(l-1,{}),pc(pm(minus,p,N),F(l,j)))
                cur=nxt
                for l,p in cur.items():
                    exp[l]=ps(exp.get(l,{}),p)
            for ket in range(4):
                c=(1-s*s)*s**(bra+ket)/factorial(bra)
                pc0=exp.get(ket,{})
                for i,j in product(range(et+1),repeat=2):
                    if i+j<=et:
                        assert cov.get((ket,bra,i,j),ZERO)==c*pc0.get((i,j),ZERO)
                        got+=1
    assert got==1344
    return got


def factor_norm(x):
    v=1
    for k in x:
        v*=factorial(k)
    return v


def inner(a,b):
    return sum((v.star()*b.get(x,ZERO)*factor_norm(x) for x,v in a.items()),ZERO)


def gamma0(v,p,physical=False):
    # In each pair, apply bounded legal flips or full two-mode linear
    # quadrature product. Both are on the same unnormalized basis.
    w={}
    for x,a in v.items():
        for i in range(p):
            c,d=2*i,2*i+1
            if physical:
                if x[c]>1 or x[d]>1:
                    continue
                t=list(x)
                t[c]=1-t[c]
                t[d]=1-t[d]
                put(w,tuple(t),a)
            else:
                for l,r in product((1,-1),repeat=2):
                    t=list(x)
                    t[c]+=l
                    t[d]+=r
                    if min(t[c],t[d])>=0:
                        put(w,tuple(t),a*(x[c] if l<0 else 1)*(x[d] if r<0 else 1))
    return w


def residual(v,p):
    return ps(gamma0(v,p),pc(gamma0(v,p,True),-1))


def inner_series(a,b,k):
    return [sum((inner(a[j],b[i-j]) for j in range(i+1)),ZERO) for i in range(k+1)]


def mul_series(a,b,k):
    return [sum((a[j]*b[i-j] for j in range(i+1)),ZERO) for i in range(k+1)]


def exact_variance(p,k=6):
    g=[{(0,)*(2*p):ONE}]
    for j in range(1,k+1):
        g.append(pc(gamma0(g[-1],p),ROOTS[3]*F(1,j)))
    assert [ONE]+[ZERO]*k==inner_series(g,g,k)
    rg=[residual(v,p) for v in g]
    assert not rg[0]
    m1=inner_series(g,rg,k)
    m2=inner_series(rg,rg,k)
    var=[x-y for x,y in zip(m2,mul_series(m1,m1,k))]
    assert all(not x.y for x in var+m1+m2)
    return var


def verify_variance():
    omega={(0,0):ONE}
    first=gamma0(omega,1)
    second=gamma0(first,1)
    assert inner(first,first)==ONE and inner(second,second)==G(F(9))
    va=exact_variance(1)
    vb=exact_variance(2)
    assert va[:3]==[ZERO,ZERO,G(F(8))]
    assert vb==[2*x for x in va]
    return len(va)+len(vb)


def fast_avg(poly,l,r):
    # Each value is in Q(i) + pi Q(i) on multiples of pi/2.
    c=F(r-l,2)*poly.get(0,ZERO)
    d=ZERO
    for j,u in poly.items():
        if j:
            d+=u*(ROOTS[(j*r)%4]-ROOTS[(j*l)%4])/(ROOTS[1]*j)
    return c,d


def verify_fast():
    big=1<<129
    p={0:ONE}
    for j in (big,-big+1,big+2,-big-3):
        a={0:G(F(2,3)),j:G(F(3,7),F(-1,8)),-j:G(F(3,7),F(1,8))}
        nxt={}
        for v,c in p.items():
            for w,d in a.items():
                put(nxt,v+w,c*d)
        p=nxt
    assert len(p)>10 and max(p)>=big and 1 in p
    assert all(p[-j]==x.star() for j,x in p.items())
    deriv={k:x*ROOTS[1]*k for k,x in p.items() if k}
    n=0
    for l,m,r in ((-5,-1,2),(-3,2,8),(0,1,2),(0,2,4),(1,5,7)):
        whole=fast_avg(p,l,r)
        assert whole==tuple(x+y for x,y in zip(fast_avg(p,l,m),fast_avg(p,m,r)))
        c,d=fast_avg(deriv,l,r)
        assert c==ZERO
        assert d==sum((x*(ROOTS[j*r%4]-ROOTS[j*l%4]) for j,x in p.items()),ZERO)
        n+=1
    return len(p),n


if __name__=="__main__":
    print("independent Fock vs covariance mixed coefficients:",verify_insertion())
    print("exact phase-centered independent-pair series coefficients:",verify_variance())
    print("large-frequency terms, intervals:",*verify_fast())
    print("PASS")

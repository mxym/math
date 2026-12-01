#!/usr/bin/env python3
"""Exact finite tests for FactorScalarEcho.md, standard library only."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product

@dataclass(frozen=True)
class Q:
    """Real a+b sqrt(2), exact order and Galois conjugation."""
    a: F = F(0)
    b: F = F(0)

    @staticmethod
    def of(x):
        return x if isinstance(x, Q) else Q(F(x))

    def __add__(self, x):
        x = Q.of(x)
        return Q(self.a+x.a, self.b+x.b)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, x):
        return self + -Q.of(x)

    def __mul__(self, x):
        x = Q.of(x)
        return Q(self.a*x.a+2*self.b*x.b, self.a*x.b+self.b*x.a)

    __rmul__ = __mul__

    def __bool__(self):
        return bool(self.a or self.b)

    def sign(self):
        sa, sb = (self.a > 0)-(self.a < 0), (self.b > 0)-(self.b < 0)
        if not sa:
            return sb
        if not sb or sa == sb:
            return sa
        return sa if self.a*self.a > 2*self.b*self.b else sb

    def __abs__(self):
        return self if self.sign() >= 0 else -self

    def __lt__(self, x):
        return (self-x).sign() < 0

    def __le__(self, x):
        return (self-x).sign() <= 0

    def galois(self):
        return Q(self.a, -self.b)


O, U = Q(), Q(F(1))
RS, S = Q(F(0), F(1, 2)), Q(F(0), F(1))
PH = ((U,O), (O,U), (-U,O), (O,-U))
CZ, CO, CI = (O,O), PH[0], PH[1]
ZETA = (RS,RS)


def cp(a, b):
    return a[0]+b[0], a[1]+b[1]


def cm(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def cj(a):
    return a[0], -a[1]


def cscale(a, r):
    return a[0]*r, a[1]*r


def cpower(a, n):
    val = CO
    for _ in range(n):
        val = cm(val, a)
    return val


def qpower(a, n):
    val = U
    for _ in range(n):
        val *= a
    return val


def parity(w):
    return w.bit_count() & 1



def qabs2(a):
    return a[0]*a[0]+a[1]*a[1]


def inn(a,b):
    ans = CZ
    for x in a.keys() & b.keys():
        ans = cp(ans, cm(cj(a[x]),b[x]))
    return ans


def clean(a):
    return {x:z for x,z in a.items() if z!=CZ}


def mass(a):
    return sum((qabs2(z) for z in a.values()),O)


def accum(out,x,z):
    out[x] = cp(out.get(x,CZ),z)


def lin(A,mask):
    x = 0
    for i,a in enumerate(A):
        if (mask>>i)&1:
            x ^= a
    return x


def linspace(B):
    return [lin(B,mask) for mask in range(1<<len(B))]


def extend(B,seq):
    B = list(B)
    have = set(linspace(B))
    for x in seq:
        if x not in have:
            B.append(x)
            have |= {x^y for y in have}
    return B


def phases(r):
    pairs = [(i,j) for i in range(r) for j in range(i)]
    for a in product(range(4),repeat=r):
        for b in product(range(2),repeat=len(pairs)):
            yield [sum(a[i]*((x>>i)&1) for i in range(r))
                   +2*sum(k*((x>>i)&1)*((x>>j)&1)
                          for (i,j),k in zip(pairs,b))
                   for x in range(1<<r)]


def affine(o,B,q):
    norm = qpower(RS,len(B))
    return {o^lin(B,x):cscale(PH[q[x]%4],norm) for x in range(1<<len(B))}


def find_anchor(v,rmax,floor):
    support = sorted(v)
    best = (O,None)
    for k in range(1,min(len(support),rmax+1)+1):
        for subset in combinations(support,k):
            o = subset[0]
            B = extend([], (o^x for x in subset[1:]))
            if len(B)!=k-1:
                continue
            # Restrict the search to the spans actually meeting v's support.
            for q in phases(len(B)):
                cand = affine(o,B,q)
                score = qabs2(inn(cand,v))
                if (score-best[0]).sign()>0:
                    best = score,(o,B,q)
    assert (Q.of(floor)*floor) <= best[0]
    return best[1]


def sub(a,b):
    out = a.copy()
    for x,z in b.items():
        accum(out,x,cscale(z,-1))
    return clean(out)


def pauli(v, n, x, z):
    ph0 = (x&z).bit_count()
    return {u^x:cm(a,PH[(ph0+2*parity(z&u))%4]) for u,a in v.items()}


def dmass(v,n):
    ret = O
    for x,z in product(range(1<<n),repeat=2):
        a,b = inn(v,pauli(v,n,x,z))
        assert not b
        ret += abs(a)
    return ret*F(1,1<<n)


def apply_basis(C,v):
    ans = {}
    for z,a in v.items():
        for x,b in C[z].items():
            accum(ans,x,cm(a,b))
    return clean(ans)


def coord(C,v):
    return clean({j:inn(c,v) for j,c in enumerate(C)})


def new_basis(old,o,B,q,n):
    r = len(B)
    A = extend(B,(1<<i for i in range(n)))
    assert len(A)==n
    C = []
    for z in range(1<<n):
        off = o^lin(A,z&~((1<<r)-1))
        ph = [t+2*parity(z&u) for u,t in enumerate(q)]
        C.append(apply_basis(old,affine(off,B,ph)))
    for j,k in product(range(1<<n),repeat=2):
        assert inn(C[j],C[k]) == (CO if j==k else CZ)
    return C


def native(v,gate):
    name,a,*b = gate
    out = {}
    for x,z in v.items():
        if name=="H":
            accum(out, x & ~(1 << a), cscale(z,RS))
            accum(out, x | (1 << a), cscale(z,-RS if (x>>a)&1 else RS))
        elif name=="T":
            accum(out,x,cm(z,ZETA) if (x>>a)&1 else z)
        elif name=="S":
            accum(out,x,cm(z,CI) if (x>>a)&1 else z)
        elif name=="CX":
            accum(out,x^(((x>>a)&1)<<b[0]),z)
        else:
            raise AssertionError(name)
    return clean(out)


def parts_l1(v):
    return sum((abs(a)+abs(b) for a,b in v.values()),O)



def scale(v,t):
    return clean({x:cscale(z,t) for x,z in v.items()})


def add(v,w):
    v=v.copy()
    for x,z in w.items():
        accum(v,x,z)
    return clean(v)




def lin_add(v,w):
    return add(v,w)


def signal(v,x,h,psi,xi):
    a,b=inn(psi,v),inn(xi,v)
    p=cp(cscale(a,x-1),cscale(b,h))
    q=cp(cscale(a,h),cscale(b,-x-1))
    return add(v,add({k:cm(p,t) for k,t in psi.items()},
                     {k:cm(q,t) for k,t in xi.items()}))


def clean_reflection(v,keep):
    return {k:cscale(a,1 if keep(k) else -1) for k,a in v.items()}


def ramsey(v,j,j0,apply_Q):
    flag=1<<(j+j0)
    w=native(v,("H",j+j0))
    zero={x:a for x,a in w.items() if (x&flag)==0}
    sys=(1<<j0)-1
    groups={}
    for x,a in w.items():
        if x&flag:
            groups.setdefault(x&~sys,{})[x&sys]=a
    mid=dict(zero)
    for hi, group in groups.items():
        mid.update({hi|x:a for x,a in apply_Q(group).items()})
    return native(mid,("H",j+j0))


def read_flags(v,n,r):
    out=[O]*(1<<r)
    for k,a in v.items():
        out[k>>n]+=qabs2(a)
    return out


def pure_reflect(v,psi):
    a=inn(psi,v)
    return sub({k:cscale(cm(a,t),2) for k,t in psi.items()},v)


def test_shared_register():
    psi={0:CO}
    xi={1:CO}
    for sgn in (-1,1):
        x=F(sgn*5,13)
        h=F(12,13)
        def Qop(w):
            return pure_reflect(signal(w,x,h,psi,xi),psi)
        r=5
        y=psi
        for j in range(r):
            y=ramsey(y,j,1,Qop)
        dd=read_flags(y,1,r)
        assert mass(y)==U
        for k,p in enumerate(dd):
            w=k.bit_count()
            assert p==Q(((1+x)/2)**(r-w)*((1-x)/2)**w)
    print("five coherent repeated tests on one register give exact independent flag laws")


def inverse_magic(v,n):
    for i in reversed(range(n)):
        v={k:cm(a,cj(ZETA)) if k&(1<<i) else a for k,a in v.items()}
        v=native(v,("H",i))
    return v


def magic_word(v,n):
    for i in range(n):
        v=native(native(v,("H",i)),("T",i))
    return v


def test_native_cut():
    n=3
    psi={0:CO}
    w=magic_word(psi,n)
    flag=1<<n
    # Test the exact pullthrough of a flag X across a controlled
    # known-input reflection and the unconditional inverse word.
    for t in range(1<<(n+1)):
        flag0=t&flag
        d=t&~flag
        a=psi if d==0 else {d:CO}
        b=inverse_magic(a,n)
        if flag0:
            b=pure_reflect(b,psi)
        # The pulled middle X exchanges the flag sectors.
        flag1=flag^flag0
        if flag1:
            b=pure_reflect(b,psi)
        b=magic_word(b,n)
        g={k|flag1:z for k,z in b.items()}
        want={k|flag1:z for k,z in pure_reflect(a,w).items()}
        assert g==want
    m=O
    for x,z in product(range(1<<n),repeat=2):
        a,b=inn(w,pauli(w,n,x,z))
        assert not b
        c=2*a*F(1,1<<n)-(U if x==0 and z==0 else O)
        m+=abs(c)
    assert m==U+2*qpower((U+S)*F(1,2),n)-F(4,1<<n)
    print("actual pulled flag X exposes the full high-mass reflected state")


def mul16(x,y):
    z=0
    for _ in range(4):
        if y&1:
            z^=x
        y>>=1
        x<<=1
        if x&16:
            x^=19
    return z


def eval16(v,a,n):
    u=0
    for j in reversed(range(n)):
        u=mul16(u,a)^((v>>j)&1)
    return u


def test_hash_hybrid():
    n=5
    field=list(range(16))
    assert all(any(mul16(a,b)==1 for b in field) for a in field if a)
    for y in range(1,1<<n):
        assert sum(eval16(y,a,n)==0 for a in field)<=n-1
    psi={0:CO}
    xi={1<<j:cscale(CO,F(1,2)) for j in range(4)}
    assert mass(xi)==U and not (psi.keys() & xi.keys())
    assert mass(psi)==U
    x,h=F(5,13),F(12,13)
    ID=lambda y:pure_reflect(signal(y,x,h,psi,xi),psi)
    r=3
    exact=psi
    for j in range(r):
        exact=ramsey(exact,j,n,ID)
    p=O
    for a in field:
        keep=lambda z:eval16(z,a,n)==0
        leakage=sum((qabs2(c) for z,c in xi.items() if keep(z)),O)
        p+=leakage
        def weighted(y):
            return clean_reflection(signal(y,x,h,psi,xi),keep)
        mod=psi
        for j in range(r):
            mod=ramsey(mod,j,n,weighted)
        assert mass(mod)==U
        assert mass(sub(mod,exact))<=4*r*r*leakage
        inside, outside={},{}
        groups={}
        mask=(1<<n)-1
        for z,a0 in mod.items():
            groups.setdefault(z&~mask,{})[z&mask]=a0
        for a0, w in groups.items():
            p0,p1=inn(psi,w),inn(xi,w)
            vp=add({z:cm(p0,c) for z,c in psi.items()},
                   {z:cm(p1,c) for z,c in xi.items()})
            inside.update({a0|z:c for z,c in vp.items()})
            outside.update({a0|z:c for z,c in sub(w,vp).items()})
        assert mass(sub(inside,exact))<=qpower(2*r*r*leakage,2)
        assert mass(outside)<=4*r*r*leakage
        p0=read_flags(exact,n,r)
        p1=read_flags(mod,n,r)
        for decision in [0,1]:
            change=sum((v-w for j,(v,w) in enumerate(zip(p0,p1))
                        if (j.bit_count()>r//2)==bool(decision)),O)
            assert abs(change)<=8*r*r*leakage
    assert p*F(1,16)<=F(n-1,16)
    print("field parity checks and exact per-seed coherent hybrid bound")


if __name__=="__main__":
    test_shared_register()
    test_native_cut()
    test_hash_hybrid()

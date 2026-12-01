#!/usr/bin/env python3
"""Exact finite tests for FactorParityEchoBoundary.md; standard library only."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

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



def put_gate(v, sigma, m):
    b,t=m,m+1
    y=native(native(v,("H",0)),("H",b))
    for j in range(1,m):
        y=native(y,("CX",0,j))
    for j in range(m):
        y=native(y,("T",j))
    out={}
    for k,c in y.items():
        bi=(k>>b)&1
        flip=(bi and (k&1)) or (sigma<0 and not bi)
        out[k^(int(flip)<<t)]=c
    return out


def test_native_source():
    m=3
    n=m+2
    for sigma in (-1,1):
        for a in range(1<<n):
            u={a:CO}
            v={}
            for x,sgn in [(0,sigma),(1<<m,sigma),(1,1),((1<<m)|1,-1)]:
                v=add(v,scale(pauli(u,n,x,1<<(m+1)),F(sgn,2)))
            assert pauli(put_gate(u,sigma,m),n,0,1<<(m+1))==put_gate(v,sigma,m)
    print("native GHZ-source cone and sign observable checked on every small column")


def mutable_add(out, k, a):
    out[k]=out.get(k,O)+a


def pull_checks(basis, m, n):
    sp=linspace(basis)
    k=len(basis)
    msk=(1<<m)-1
    A={}
    for w in sp:
        z_ghz=(w&msk)&~1
        z_ghz|=parity(z_ghz)
        take=w&1
        xx=msk if take else 0
        xx|=w & ~msk  # choose the non-GHZ frame to be local H's
        zz=z_ghz
        ph=-1 if take and (z_ghz.bit_count()//2)%2 else 1
        assert (xx,zz) not in A
        A[xx,zz]=Q(F(ph,1<<k))
    for j in range(m):
        B={}
        q=1<<j
        for (x,z),v in A.items():
            if x&q:
                mutable_add(B,(x,z),RS*v)
                mutable_add(B,(x,z^q),RS*v*(1 if (z&q)==0 else -1))
            else:
                mutable_add(B,(x,z),v)
        A={key:v for key,v in B.items() if v}
    return A


def test_transport():
    rng=Random(20261201)
    hits=0
    for m in range(3,8):
        n=m+3
        msk=(1<<m)-1
        for k in range(1,5):
            for _ in range(5):
                B=extend([], (rng.randrange(1,1<<n) for _ in range(20)))[:k]
                assert len(B)==k
                A=pull_checks(B,m,n)
                G=[v for (x,z),v in A.items() if (x & msk)==msk]
                if any(w&1 for w in B):
                    hits+=1
                    assert G
                    assert sum((v*v for v in G),O)==Q(F(1,1<<(k+1)))
                    assert qpower(S,m)*F(1,1<<k)<=sum(map(abs,G),O)
                else:
                    assert not G
                assert sum((v*v for v in A.values()),O)==Q(F(1,1<<k))
    assert hits>40
    print("100 exact check transports, with no mass cancellation between the two GHZ sectors")


def test_balanced_future():
    for r in range(1,14,2):
        for i in range(1,r+1):
            f=r-i
            d=(i-1)%2
            a=[]
            for c in [1,-1]:
                score=sum((1 if sum(v)+c+d>0 else -1)
                          for v in product([-1,1],repeat=f))
                a.append(F(score,1<<f))
            c=(a[0]-a[1])/2
            center=sum(sum(v)+d==0 for v in product([-1,1],repeat=f))
            assert c==F(center,1<<f) and c>=F(1,r)
    print("balanced earlier flags and bypassed future flags isolate every round")


def projected_reflect(v,rows):
    return {i:cscale(c,-1 if any(parity(w&i) for w in rows) else 1)
            for i,c in v.items()}


def sector_signal(v, sigma, aligned):
    n=3
    b,c,z=1,2,4
    aa=0 if aligned else b
    out={}
    for x,s in [(aa,sigma),(aa|c,sigma),(z,1),(z|c,-1)]:
        out=add(out,scale(pauli(v,n,x,0),F(s,2)))
    return out


def simulate_rounds(code_list,sigma,aligned):
    n=3
    src={0:CO}
    for j,C in enumerate(code_list):
        src=ramsey(src,j,n,lambda v:projected_reflect(sector_signal(v,sigma,aligned),C))
    assert mass(src)==U
    return read_flags(src,n,len(code_list))


def test_physical_symmetry():
    rng=Random(57341)
    for sigma in [-1,1]:
        for r in [1,3,5,7]:
            for _ in range(3):
                code=[tuple(rng.sample(range(1,8),rng.randrange(0,4))) for i in range(r)]
                p=simulate_rounds(code,sigma,False)
                assert all(p[k]==p[(1<<r)-1-k] for k in range(1<<r))
                # Use a specified light code in both eigensectors.
                code2=[(1,2,4)]*r
                q=simulate_rounds(code2,sigma,True)
                x=F(sigma,2)
                for k in range(1<<r):
                    w=k.bit_count()
                    assert q[k]==Q(((1+x)/2)**(r-w)*((1-x)/2)**w)
    print("actual complement symmetry for varying nondetecting codes, and the sharp aligned case")


if __name__=="__main__":
    test_native_source()
    test_transport()
    test_balanced_future()
    test_physical_symmetry()

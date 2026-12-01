#!/usr/bin/env python3
"""Exact finite tests for FactorReadoutFilter.md; standard library only."""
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



def act(v,n,K):
    """Pauli expansion with coefficients (complex Q tuples)."""
    out={}
    for (x,z),c in K.items():
        out=add(out,{b:cm(c,a) for b,a in pauli(v,n,x,z).items()})
    return out


def fourth(v,n):
    ans=O
    for x,z in product(range(1<<n),repeat=2):
        a,b=inn(v,pauli(v,n,x,z))
        assert not b
        ans+=qpower(a,4)
    return ans*F(1,1<<n)


def mass_axis(K):
    out=O
    for a,b in K.values():
        assert not (a and b)
        out+=abs(a)+abs(b)
    return out


def pnorm(v):
    return mass(v)


def magic(n):
    out={0:CO}
    for i in range(n):
        out=native(native(out,("H",i)),("T",i))
    return out


def e_expect(v,E):
    return sum((qabs2(inn(s,v))*a for a,s in E),O)


def e_stats(E,n):
    cpow,hs=O,O
    for i,(w,ss) in enumerate(E):
        hs+=w*w
        assert inn(ss,ss)==CO
        assert all(inn(s,ss)==CZ for a,s in E[:i])
    for x,z in product(range(1<<n),repeat=2):
        val=O
        for a,s in E:
            h,k=inn(s,pauli(s,n,x,z))
            assert not k
            val+=a*h
        cpow+=abs(val)
    return cpow*F(1,1<<n),hs


def test_filters():
    n=3
    base=magic(n)
    seed=Random(41902)
    assert fourth(base,n)==Q(F(3,4)**n)
    q0={0:CO}
    q1={4:CO}
    Qproj=[(U,q0),(U,q1)]
    E=[(Q(F(1,2)),q0),(Q(F(2,3)),q1)]
    for j in range(28):
        idx=seed.sample(list(product(range(1<<n),repeat=2)),8)
        coeff={p:cscale(PH[seed.randint(0,3)],F(seed.randint(1,4),32)) for p in idx}
        t=act(base,n,coeff)
        A=mass_axis(coeff)
        assert A<=1 and pnorm(t)<=1
        assert fourth(t,n)<=qpower(A,8)*fourth(base,n)
        for Filt in (Qproj,E):
            L,hs=e_stats(Filt,n)
            assert qpower(e_expect(t,Filt),4)<=L*L*hs*qpower(A,8)*fourth(base,n)
    print("28 exact non-Hermitian Pauli filters and rank/effect fourth-moment bounds")


def test_postselection_and_mixture():
    n=3
    v=magic(n)
    K=[{(0,0):cscale(CO,F(1,2)),(0,1):cscale(CO,F(s,2))} for s in [1,-1]]
    ws=[act(v,n,k) for k in K]
    p=[pnorm(w) for w in ws]
    assert p==[Q(F(1,2)),Q(F(1,2))]
    assert all(fourth(w,n)==qpower(r,4)*Q(F(3,4)**(n-1)) for w,r in zip(ws,p))
    assert all(qpower(r,4)*fourth(v,n)<fourth(w,n) for w,r in zip(ws,p))
    # Effect weights absorb the radicals in (4); each is rank one and
    # its unique eigenstate is a stabilizer.
    weights=[F(1,4),F(1,3)]
    er=[[(Q(a),{i:CO})] for i,a in enumerate(weights)]
    total=sum((e_expect(w,e) for w,e in zip(ws,er)),O)
    burden=sum((mass_axis(k)*mass_axis(k)*a for k,a in zip(K,weights)),O)
    assert qpower(total,4)<=qpower(burden,4)*fourth(v,n)
    print("normalization increases a conditional fourth moment; weighted mixed bound holds")


def selector_state(bits):
    # Bits 0,1 are data, bit 2 address, bit 3 clean target.
    v={0:CO}
    for x,b in enumerate(bits):
        v=native(native(v,("H",x)),("T",x))
        if b:
            v=pauli(v,4,0,1<<x)
    return native(v,("H",2))


def test_actual_branches():
    n=4
    Sobs={(1,8):cscale(CO,F(1,2)),(1,12):cscale(CO,F(1,2)),
          (2,8):cscale(CO,F(1,2)),(2,12):cscale(CO,F(-1,2))}
    assert mass_axis(Sobs)==Q(F(2))
    for bits in product(range(2),repeat=2):
        v=selector_state(bits)
        assert fourth(v,n)==Q(F(9,16))
        obs=act(v,n,Sobs)
        assert act(obs,n,Sobs)==v
        beta,b=inn(v,obs)
        assert not b
        assert beta==Q(F(0),F(sum((-1)**i for i in bits),4))
        p_sum=O
        for s in [1,-1]:
            selector={(0,0):cscale(CO,F(1,2)),
                      **{p:cscale(c,F(s,2)) for p,c in Sobs.items()}}
            w=act(v,n,selector)
            p=pnorm(w)
            A=mass_axis(selector)
            assert p==(U+s*beta)*F(1,2)
            assert Q(F(1,8))<=p
            assert A==Q(F(3,2))
            assert fourth(w,n)<=qpower(A,8)*fourth(v,n)
            rank1=[(U,{0:CO})]
            L,hs=e_stats(rank1,n)
            assert L==U and hs==U
            assert qpower(e_expect(w,rank1),4)<=qpower(A,8)*fourth(v,n)
            p_sum += p
        assert p_sum==U
    print("both genuine coherent selector branches at opposite constant biases")


if __name__=="__main__":
    test_filters()
    test_postselection_and_mixture()
    test_actual_branches()

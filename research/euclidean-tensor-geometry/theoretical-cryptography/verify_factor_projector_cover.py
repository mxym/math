#!/usr/bin/env python3
"""Exact finite tests for FactorProjectorCover.md, standard library only."""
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


def choose(v,cases):
    return max(cases,key=lambda c:qabs2(inn(c,v)))


def dotc(coef,vs):
    out={}
    for a,v in zip(coef,vs):
        out=add(out,scale(v,a))
    return out


def gram(vs):
    mat = [[inn(a,b) for b in vs] for a in vs]
    assert all(not z[1] for row in mat for z in row)
    return tuple(tuple(z[0] for z in row) for row in mat)


def matadd(a,b,n=2):
    return tuple(tuple(a[i][j]+b[i][j] for j in range(n)) for i in range(n))


def matsub(a,b,n=2):
    return tuple(tuple(a[i][j]-b[i][j] for j in range(n)) for i in range(n))


def det2(A):
    return A[0][0]*A[1][1]-A[1][0]*A[0][1]


def quad(A,c):
    return sum((A[i][j]*c[i]*c[j] for i,j in product(range(2),repeat=2)),O)


def psd2(A):
    return all(A[k][k].sign()>=0 for k in range(2)) and det2(A).sign()>=0


def setup():
    # Two frames with definite, opposite flags and orthogonal anchors.
    n = 3
    E = [{x:CO} for x in range(1<<n)]
    f0 = E[0]
    F1 = new_basis(E,4,[1,2],[0]*4,n)
    f1 = F1[0]
    assert inn(f0,f1)==CZ
    return n,E,F1,f0,f1


def test_cover():
    n,E,Fr,f0,f1 = setup()
    v0 = add(add(f0,scale(f1,F(1,64))),scale(E[1],F(1,128)))
    v1 = add(f1,scale(f0,F(1,64)))
    vs = (v0,v1)
    G = gram(vs)
    assert G[0][1] and det2(G).sign()>0
    M = ((O,O),(O,O))
    count = 0
    while not psd2(matsub(M,G)):
        D=matsub(M,G)
        if D[0][0].sign()<0:
            c=(U,O)
        elif D[1][1].sign()<0:
            c=(O,U)
        elif D[0][0]:
            c=(-D[0][1],D[0][0])
        else:
            c=(-(D[1][1]+1)*D[0][1].sign(),abs(D[0][1]))
        assert quad(D,c).sign()<0
        y = dotc(c,vs)
        s = choose(y,[f0,f1])
        assert qabs2(inn(s,y)).sign()>0
        u = [inn(v,s)[0] for v in vs]
        inc = tuple(tuple(u[i]*u[j] for j in range(2)) for i in range(2))
        Mnext = matadd(M,inc)
        before,after = matadd(G,M),matadd(G,Mnext)
        q = quad(before,c)
        # Cross-multiplied matrix determinant lemma lower bound.
        assert det2(before)*(q+qabs2(inn(s,y))) <= det2(after)*q
        assert det2(before) < det2(after)
        count += 1
        M = Mnext
        assert count <= 8
    assert count>=2
    print("nonorthogonal short-column span, exact anchor determinant and stop test")


def leaves(B, v, n, tau):
    """Use explicit leaves only for this finite block-query checker."""
    coords=coord(B,v)
    level={0}
    for i in range(n+1):
        length=n-i
        level={k for k in level
               if Q(tau*tau)<sum((qabs2(z) for x,z in coords.items()
                                   if (x>>length)==k),O)}
        if i<n:
            level={2*x+b for x in level for b in [0,1]}
    assert level=={x for x,z in coords.items() if Q(tau*tau)<qabs2(z)}
    return {x:coords[x] for x in level}


def test_multiframe_anchor():
    n,E,F1,f0,f1=setup()
    # A short list described using two frames, with a dense reframe.
    y=dotc((F(1,3),F(1,2),F(1,192)),(f0,f1,E[6]))
    tau = F(1,12)
    short = leaves(F1,y,n,tau)
    assert len(short) < len(coord(F1,y))
    transported = apply_basis(F1,affine(*find_anchor(short,2,F(1,4))))
    assert qabs2(inn(transported,y)).sign()>0
    assert Q(F(1,16)) <= qabs2(inn(transported,y))
    print("multi-frame dense re-expression, retained positions, full-list anchor overlap")


def test_projection():
    n,E,F1,f0,f1=setup()
    frames=(E,F1)
    B=F(1,2)
    zstar=scale(add(f0,f1),B/2)
    y=scale(add(f0,f1),B/2+F(1,7))
    # f0/f1 have orthogonal definite flags; every atom has definite flag.
    for fr in frames:
        assert all(qabs2(inn(c,add(f0,f1)))<=1 for c in fr)
    optimum=mass(sub(zstar,y))*F(1,2)
    z={}
    tau=F(1,4096)
    used=set()
    for t in range(80):
        r=sub(y,z)
        cand=[(O,{},None)]
        for i,fr in enumerate(frames):
            h=leaves(fr,r,n,tau)
            for x,a in h.items():
                for ph in range(4):
                    score=cm(cj(PH[ph]),a)[0]
                    cand.append((score,{k:cm(PH[ph],c) for k,c in fr[x].items()},i))
        score,b,j=max(cand,key=lambda s:s[0])
        if j is not None:
            used.add(j)
        for fr in frames:
            for c in fr:
                a=inn(c,r)
                assert all(abs(u)<=score+tau for u in a)
        step=F(2,t+2)
        z=add(scale(z,1-step),scale(b,B*step))
        gap=mass(sub(z,y))*F(1,2)-optimum
        assert gap.sign()>=0 and gap<=B*tau+8*B*B/F(t+3)
        assert mass(sub(z,zstar))<=2*gap
    assert used=={0,1}
    assert mass(sub(z,zstar))<=F(1,128)
    print("both Clifford frames needed in the computed near-projection")


def fourth(v,n):
    s=O
    for x,z in product(range(1<<n),repeat=2):
        a,b=inn(v,pauli(v,n,x,z))
        assert not b
        s+=qpower(a,4)
    return s*F(1,1<<n)


def test_moments():
    n,E,F1,f0,f1=setup()
    p={k:cscale(v,RS) for k,v in add(f0,f1).items()}
    assert mass(p)==U and U<=dmass(p,n)
    q=O
    for x,z in product(range(1<<n),repeat=2):
        a=inn(f0,pauli(f0,n,x,z))[0]+inn(f1,pauli(f1,n,x,z))[0]
        q+=abs(a)
    L=q*F(1,1<<n)
    assert L<=2 and Q(F(1,2))<=L*L*fourth(p,n)
    magic={0:CO}
    for i in range(n):
        magic=native(native(magic,("H",i)),("T",i))
    assert fourth(magic,n)==Q(F(3,4)**n)
    assert Q(F(1,1<<n))<=fourth(magic,n)
    print("rank-two projector mass and exact product fourth-moment barrier")


def dirty_plan(ctrl,t,scratch):
    if len(ctrl)<=2:
        return [(tuple(ctrl),t)]
    p=(len(ctrl)+1)//2
    A,B=ctrl[:p],ctrl[p:]
    w=scratch[0]
    F=dirty_plan(A,w,scratch[1:])
    G=dirty_plan(B+[w],t,scratch[1:])
    return F+G+F+G


def play(word,x):
    for cc,t in word:
        if all((x>>c)&1 for c in cc):
            x^=1<<t
    return x


def test_dirty_selector():
    m,k=4,2
    addr=list(range(k))
    d=[k+i for i in range(m)]
    t=k+m
    s=[t+1,t+2]
    word=[]
    for i in range(m):
        wrap=[((),u) for u in addr if not ((i>>u)&1)]
        word+=wrap+dirty_plan(addr+[d[i]],t,s)+wrap
    for x in range(1 << (s[-1]+1)):
        j=x&((1 << k)-1)
        assert play(word,x)==x^(((x>>d[j])&1)<<t)
    print("address-controlled native permutation restores arbitrary dirty scratch")


if __name__=="__main__":
    test_cover()
    test_multiframe_anchor()
    test_projection()
    test_moments()
    test_dirty_selector()

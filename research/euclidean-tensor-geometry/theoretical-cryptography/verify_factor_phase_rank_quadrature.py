#!/usr/bin/env python3
"""Exact finite tests for FactorPhaseRankQuadrature.md, standard library only."""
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





def bits(n):
    while n:
        lo=n&-n
        yield lo.bit_length()-1
        n^=lo


def row_group(axes):
    A=[0]*len(axes)
    for i,(x,z) in enumerate(axes):
        for j in range(i+1,len(axes)):
            if parity(z&axes[j][0]):
                A[i]|=1<<j
                A[j]|=1<<i
    return A


def combine_tree(p):
    if len(p)==1:
        return p[0]
    h=len(p)//2
    return combine_tree(p[:h]),combine_tree(p[h:])


def fold(s):
    assert s%2==0
    return combine_tree(tuple((i,s-1-i) for i in range(s//2)))


def lb(x):
    return x&-x


def cut_rank(vec):
    hold={}
    for y in vec:
        while y:
            a=y.bit_length()
            if a not in hold:
                hold[a]=y
                break
            y^=hold[a]
    return len(hold)


def gather(tree,A,s):
    if isinstance(tree,int):
        return 1<<tree,0 if A[tree]==0 else 1
    L,a=gather(tree[0],A,s)
    R,b=gather(tree[1],A,s)
    P=L|R
    outside=((1<<s)-1)^P
    return P,max(a,b,cut_rank(A[i]&outside for i in bits(P)))


def syndrome(u,A):
    x=0
    for j in bits(u):
        x^=A[j]
    return x


def cut_eval(A,weights,tr):
    allmask=(1<<len(A))-1
    def rec(T):
        if isinstance(T,int):
            h=1<<T
            if A[T]:
                return h,{0:(weights[T][0],0),A[T]:(weights[T][1],h)}
            return h,{0:(cp(*weights[T]),0)}
        L,p=rec(T[0]);R,q=rec(T[1])
        P=L|R; outside=allmask^P
        out={}
        for h,(v,u) in p.items():
            for k,(b,a) in q.items():
                sa=(h^k)&outside
                v0=cm(v,b)
                if parity(h&a):
                    v0=cscale(v0,-1)
                if sa in out:
                    z,rep=out[sa]
                    out[sa]=cp(z,v0),rep
                else:
                    out[sa]=v0,u|a
        assert len(out)<=1<<cut_rank(A[i]&outside for i in bits(P))
        assert all(syndrome(a,A)&outside==h for h,(v,a) in out.items())
        return P,out
    whole, table = rec(tr)
    assert whole==allmask
    return table[0][0]


def col_by_product(axes,weights,P0):
    """Independent multiplication in the non-Hermitian X^x Z^z group section."""
    words={P0:CO}
    for (x,z),(a,b) in zip(axes,weights):
        nxt={}
        for (p,q),c in words.items():
            A=cm(c,a);B=cm(c,b)
            if parity(q&x):
                B=cscale(B,-1)
            accum(nxt,(p,q),A)
            accum(nxt,(p^x,q^z),B)
        words=nxt
    out={}
    for (x,z),a in words.items():
        accum(out,x,a)
    return clean(out)


def prob_eval(axes,coeff,P0,tree,v):
    x0,z0=P0
    A=row_group(axes)
    weights=[(a,cscale(b,-1 if parity((v^z0)&x) else 1))
              for (x,z),(a,b) in zip(axes,coeff)]
    return cscale(cut_eval(A,weights,tree),-1 if parity(v&x0) else 1)


def amplitudes(weights, n, mask):
    ans=CZ
    for x, val in weights.items():
        ans=cp(ans,cscale(val,-1 if parity(x&mask) else 1))
    return ans


def test_cuts():
    rng=Random(53391)
    for _ in range(36):
        n=4;s=8
        axes=[(rng.randrange(1<<n),rng.randrange(1<<n)) for j in range(s)]
        P0=(rng.randrange(1<<n),rng.randrange(1<<n))
        weights=[tuple(cscale(PH[rng.randrange(4)],F(rng.randrange(1,8),8))
                     for k in range(2)) for j in range(s)]
        exact=col_by_product(axes,weights,P0)
        T=fold(s)
        for v in rng.sample(range(1<<n),4):
            assert prob_eval(axes,weights,P0,T,v)==amplitudes(exact,n,v)
    print("144 exact folded phase contractions with interleaved cut syndromes")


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



def trace16(x):
    u=x
    for _ in range(3):
        u=mul16(u,u)^x
    # u=x^8+x^4+x^2+x; the recurrence expands in characteristic 2.
    assert u in [0,1]
    return u


def test_bias():
    n=3
    axes=[(3,5),(1,6),(2,3),(3,2),(7,4),(4,2)]
    weights=[(cscale(CO,F(3,4)),cscale(PH[j%4],F(j+1,8)))
                              for j in range(len(axes))]
    P0=(2,3)
    T=fold(len(axes))
    col=col_by_product(axes,weights,P0)
    via=CZ
    dt=[]
    for a,b in product(range(16),repeat=2):
        v=0
        t=1
        for j in range(n):
            v|=trace16(mul16(a,t))<<j
            t=mul16(b,t)
        dt.append(v)
        z=prob_eval(axes,weights,P0,T,v)
        assert z==amplitudes(col,n,v)
        via=cp(via,z)
    for x in range(1,1<<n):
        xx=sum(1 if not parity(v&x) else -1 for v in dt)
        assert abs(xx)<=16*(n-1)
    err=cp(cscale(via,F(1,256)),cscale(col.get(0,CZ),-1))
    L=parts_l1(col)
    assert abs(err[0])+abs(err[1])<=L*F(n-1,16)
    print("actual Fourier bias and its final-mass quadrature bound")


def rot(v,n,p,c,s,sign=1):
    x,z=p
    other=pauli(v,n,x,z)
    return add(scale(v,c),{k:cscale(cm(CI,a),s*sign) for k,a in other.items()})


def dense_case(m):
    n=m+1
    t=1<<m
    pu=F(1,4*m)
    c=(1-pu*pu)/(1+pu*pu)
    s=2*pu/(1+pu*pu)
    word=[]
    for j in range(m):
        word.append((1<<j,0))
        word.append((t,t|(1<<j)))
    v={0:CO}
    for P in word:
        v=rot(v,n,P,c,s)
    v=pauli(v,n,0,t)
    for P in word[::-1]:
        v=rot(v,n,P,c,s,-1)
    C=c*c-s*s;B=2*c*s
    for x in range(1<<m):
        if parity(x)==0:
            want=cpower((Q(C),Q(C*B)),m-x.bit_count())[0]*B**(2*x.bit_count())
            assert want.sign()>0 and v[x]==(want,O)
    ax=word+word[::-1]
    dat,row=gather(fold(len(ax)),row_group(ax),len(ax))
    assert dat==(1<<len(ax))-1 and row<=12


def test_dense():
    for m in range(2,7):
        dense_case(m)
    print("dense physical column and constant-width canonical fold tree")


if __name__=="__main__":
    test_cuts()
    test_bias()
    test_dense()

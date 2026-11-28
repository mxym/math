#!/usr/bin/env python3
"""Exact small sector/commutator/trellis checks for low Pauli rank."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, permutations
from random import Random
if not __debug__:
    raise RuntimeError("Run without -O")
R=Random(73111)

class E(tuple):
    """Q(zeta8), basis 1,z,z^2,z^3."""
    def __new__(cls,*x):
        if len(x)==1 and isinstance(x[0],(tuple,list)):
            x=tuple(x[0])
        return tuple.__new__(cls,tuple(F(t) for t in x)+(F(0),)*(4-len(x)))
    @staticmethod
    def c(x):return x if isinstance(x,E) else E(x)
    def __add__(a,b):return E([x+y for x,y in zip(a,E.c(b))])
    __radd__=__add__
    def __neg__(a):return E([-x for x in a])
    def __sub__(a,b):return a+-E.c(b)
    def __rsub__(a,b):return -a+b
    def __mul__(a,b):
        b=E.c(b);v=[F(0)]*4
        for i,x in enumerate(a):
            if not x:continue
            for j,y in enumerate(b):
                if y:v[(i+j)%4]+=x*y*(-1 if i+j>=4 else 1)
        return E(v)
    __rmul__=__mul__
    def by(a,n):return E([x/n for x in a])
    def __bool__(a):return any(a)
    def conj(a):return E(a[0],-a[3],-a[2],-a[1])

e=E(1);o=E(0);z=E(0,1);ii=E(0,0,1)
ip=[e,ii,-e,-ii]
def mul(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def dag(A):return tuple(tuple(x.conj() for x in col) for col in zip(*A))
def diag(x,y):return ((x,o),(o,y))
I=diag(e,e);Z=diag(ii,-ii);X=((o,ii),(ii,o))
Hc=(z+z.conj()).by(2)
H=((Hc,Hc),(Hc,-Hc))
TH=mul(diag(e,z),H)
def conj(U,A):return mul(mul(U,A),dag(U))
def comm(A,B):return mul(mul(mul(A,B),dag(A)),dag(B))
assert comm(conj(H,Z),conj(TH,Z))==Z

def parity(z):return (z.bit_count()&1)
def tree(d):
    if d<1 or R.randrange(4)==0:return (0,R.randrange(4))
    if R.randrange(4)==0:return (1,tree(d-1))
    return (2,tree(d-1),tree(d-1))
def eval_pred(f,x):
    if f[0]==0:
        b=(x>>f[1])&1
        A=diag(z,z.conj())
        assert (mul(A,dag(A)) if b==0 else mul(A,A))==(Z if b else I)
        return b, Z if b else I
    a,A=eval_pred(f[1],x)
    if f[0]==1:return 1-a,mul(Z,dag(A))
    b,B=eval_pred(f[2],x)
    return a&b,comm(conj(H,A),conj(TH,B))
nsat=0
for _ in range(12):
    f=tree(4);yes=0;score=F(0)
    for j in range(16):
        v,M=eval_pred(f,j)
        U=conj(H,M)
        assert U==(X if v else I)
        p=U[1][0]*U[1][0].conj()
        assert p==E(v)
        score+=p[0]
        yes+=v;nsat+=1
    assert score/16==F(yes,16)

def apply_pauli(v,x,z):
    c=ip[(x&z).bit_count()%4]
    return [v[j^x]*c*(-1 if parity((j^x)&z) else 1) for j in range(len(v))]
def rot(v,x,z,c,s):
    return [c*a+(ii*s)*b for a,b in zip(v,apply_pauli(v,x,z))]
def dot(a,b):return sum(x.conj()*y for x,y in zip(a,b))
def xor_span(xs):
    s={0}
    for x in xs:
        s|={a^x for a in s}
    return s

sectors=offdiag=missing=0
for _ in range(50):
    r=R.randint(1,2);N=1<<(r+2)
    T=1<<r
    A=xor_span(R.randrange(N) for i in range(R.randint(0,r+2)))
    f=R.randrange(N)
    A={j^f for j in A}
    # Affine support and quadratic/linear Clifford phase.
    Qs=[(R.randrange(N),R.randrange(N)) for j in range(3)]
    d=R.randrange(N)
    v=[ip[(parity(d&j)+2*sum(parity(a&j)*parity(b&j) for a,b in Qs))%4] if j in A else o
       for j in range(N)]
    prog=[(R.choice(((1,0),(0,1),(1,1))),R.randrange(T),*R.choice(
          [(F(3,5),F(4,5)),(F(8,17),F(-15,17)),(F(0),F(1))])) for l in range(5)]
    dense=v[:]
    for (x,z),h,c,s in prog:
        dense=rot(dense,x,z|(h<<2),c,s)
    x,z=R.randrange(N),R.randrange(N)
    exp=dot(dense,apply_pauli(dense,x,z)).by(len(A))
    S=sorted({j>>2 for j in A})
    fiber=len(A)//len(S)
    bank={}
    for u in S:
        small=v[4*u:4*u+4]
        assert sum(bool(a) for a in small)==fiber
        for (a,b),h,c,s in prog:
            small=rot(small,a,b,c,s*(-1 if parity(h&u) else 1))
        bank[u]=small
    tot=o
    for u in S:
        w=u^(x>>2)
        if w not in S:
            missing+=1
            continue
        C=ip[((x>>2)&(z>>2)).bit_count()%4]*(-1 if parity(u&(z>>2)) else 1)
        q=C*dot(bank[w],apply_pauli(bank[u],x&3,z&3))
        tot+=q.by(fiber)
        if u!=w and q:offdiag+=1
    assert tot.by(len(S))==exp
    sectors+=1
assert offdiag and missing

def rb(v,ax,c,s,bit):
    c2,s2=c*c-s*s,2*c*s*(-1 if bit else 1)
    b=(ax+1)%3;d=(ax+2)%3
    out=list(v)
    out[b]=c2*v[b]+s2*v[d]
    out[d]=c2*v[d]-s2*v[b]
    return out
def st(forms,z):return tuple(parity(a&z) for a in sorted(forms))
def plus(a,b):return [x+y for x,y in zip(a,b)]
v=[F(0),F(0),F(1)]
trees=prefixes=0
for _ in range(75):
    n=R.randint(1,6);N=1<<n
    seq=[(R.randrange(N),R.randrange(3),*R.choice([(F(3,5),F(4,5)),(F(8,17),F(-15,17)),(F(0),F(1))]))
         for j in range(R.randint(4,15))]
    A=[a for a,*_ in seq]
    Rj=[xor_span(A[:j])&xor_span(A[j:]) for j in range(len(A)+1)]
    current={st(Rj[0],0):v}
    for i,(a,ax,c,s) in enumerate(seq):
        cond=defaultdict(Counter);full=defaultdict(Counter)
        for x in range(N):
            u=st(Rj[i],x);p=parity(x&a);w=st(Rj[i+1],x)
            cond[u][(p,w)]+=1
            full[(u,st(xor_span(A[:i]),x))][(p,w)]+=1
        for (u,_),d in full.items():
            assert {j:F(x,sum(d.values())) for j,x in d.items()}=={j:F(x,sum(cond[u].values())) for j,x in cond[u].items()}
            prefixes+=1
        new={}
        for t,m in current.items():
            for (b,u),co in cond[t].items():
                q=F(co,sum(cond[t].values()))
                out=[q*x for x in rb(m,ax,c,s,b)]
                new[u]=plus(new.get(u,[F(0)]*3),out)
        current=new
    target=[F(0)]*3
    for x in range(N):
        state=v
        for a,ax,c,s in seq:
            state=rb(state,ax,c,s,parity(a&x))
        target=plus(target,[y/N for y in state])
    assert len(current)==1 and next(iter(current.values()))==target
    trees+=1

def pm(a,b):return tuple(a[x] for x in b)
def pinv(x):return tuple(x.index(i) for i in range(len(x)))
A5=[a for a in permutations(range(5)) if not sum(a[j]>a[k] for j in range(5) for k in range(j+1,5))%2]
g=(1,2,3,4,0)
cs={pm(pm(u,g),pinv(u)) for u in A5}
E5=tuple(range(5));V={E5};q=[E5]
while q:
    a=q.pop()
    for b in cs:
        c=pm(a,b)
        if c not in V:q.append(c);V.add(c)
assert len(A5)==len(V)==60 and (1,0,3,2,4) in V
print("PASS",nsat,"exact predicate assignments;",sectors,"coherent sectors",
      offdiag,"nonzero shifts,",missing,"missing shifts;",trees,"trellis programs,",
      prefixes,"prefix laws; A5 normal closure")

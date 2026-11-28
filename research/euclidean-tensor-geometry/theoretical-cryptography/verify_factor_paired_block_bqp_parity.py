#!/usr/bin/env python3
"""Exact finite checks of the Pauli-cover, hard embedding, and block-averaging identities."""
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Use ordinary Python, not -O.")
# Q(zeta_8), coefficients in consecutive powers, zeta_8^4=-1.
class K(tuple):
    def __new__(cls,*v):
        if len(v)==1 and isinstance(v[0],(tuple,list)):
            v=v[0]
        return tuple.__new__(cls,tuple(F(x) for x in v)+(F(0),)*(4-len(v)))
    def __add__(x,y):
        if not isinstance(y,K): y=K(y)
        return K([a+b for a,b in zip(x,y)])
    __radd__=__add__
    def __neg__(x): return K([-a for a in x])
    def __sub__(x,y): return x+(-y if isinstance(y,K) else -K(y))
    def __mul__(x,y):
        if not isinstance(y,K): y=K(y)
        z=[F(0)]*4
        for i,a in enumerate(x):
            if not a:continue
            for j,b in enumerate(y):
                if b:z[(i+j)%4]+=a*b*(1 if i+j<4 else -1)
        return K(z)
    __rmul__=__mul__
    def conjugate(x): return K(x[0],-x[3],-x[2],-x[1])
ZETA=K(0,1)
I=K(0,0,1)
ONE=K(1)
ZERO=K(0)
def mp(a,b):return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*b)) for r in a)
def ma(a,b):return tuple(tuple(x+y for x,y in zip(p,q)) for p,q in zip(a,b))
def ms(t,a):return tuple(tuple(t*x for x in p) for p in a)
def adj(a):return tuple(tuple(x.conjugate() for x in c) for c in zip(*a))
def kp(a,b):return tuple(tuple(x*y for x in p for y in q) for p in a for q in b)
def eye(n):return tuple(tuple(K(int(i==j)) for j in range(n)) for i in range(n))
def asmat(x):return tuple(tuple(K(y) for y in r) for r in x)
Id=eye(2)
X=asmat([[0,1],[1,0]])
Y=((ZERO,-I),(I,ZERO))
Z=asmat([[1,0],[0,-1]])
def Tp(p,s):
    z=ZETA if s==1 else ZETA.conjugate()
    return ma(ms((ONE+z)*F(1,2),eye(len(p))),ms((ONE-z)*F(1,2),p))
def prod(xs,n):
    t=eye(n)
    for x in xs: t=mp(t,x)
    return t
def anti(a,b):return mp(a,b)==ms(-1,mp(b,a))
rng=Random(62201120)
paulis=[kp(a,b) for a in [Id,X,Y,Z] for b in [Id,X,Y,Z]]
for _ in range(48):
    # Nonadjacent exceptions; commuting bulk labels are sampled with duplicates and signs.
    axes=[rng.choice([kp(a,b) for a in [Id,Z] for b in [Id,Z]]) for _ in range(5)]
    exc=[1,3]
    for j in exc:axes[j]=rng.choice(paulis)
    sg=[rng.choice([-1,1]) for _ in axes]
    ps=list(map(lambda t:ms(t[0],t[1]),zip(sg,axes)))
    U=prod((Tp(p,1) for p in ps),4)
    O=rng.choice(paulis)
    direct=mp(mp(adj(U),O),U)
    terms=[]
    for x in product(range(2),repeat=len(exc)):
        chosen={j for j,z in zip(exc,x) if z}
        c=ONE
        for j,z in zip(exc,x):c=c*((ONE+(-ZETA if z else ZETA))*F(1,2))
        bulk=[]
        for j,p in enumerate(ps):
            if j not in exc:
                s=(-1)**sum(anti(p,ps[k]) for k in chosen if k>j)
                bulk.append((p,s))
        terms.append((c,prod((ps[j] for j in exc if j in chosen),4),bulk))
    ans=ms(0,direct)
    for c,P,b in terms:
        for d,R,e in terms:
            M=mp(mp(adj(P),O),R)
            ds=[]
            for (p,u),(q,v) in zip(b,e):
                assert p==q
                eta=-1 if anti(p,M) else 1
                a=v-u*eta
                if a:
                    # If v=-eta*u, the rotation exp(-i*a*pi/8*P) is Clifford.
                    invsqrt=(ZETA+ZETA.conjugate())*F(1,2)
                    ds.append(ma(ms(invsqrt,eye(4)),ms(I*K(-a//2)*invsqrt,p)))
            ans=ma(ans,ms(c.conjugate()*d,mp(M,prod(ds,4))))
    assert ans==direct

V=mp(Tp(Y,1),Tp(X,1))
Q=mp(mp(adj(V),Z),V)
QQ=kp(Q,tuple(tuple(x.conjugate() for x in row) for row in Q))
assert tuple(tuple(QQ[i][j] for j in [0,3]) for i in [0,3])==((K(F(1,4)),K(F(3,4))),(K(F(3,4)),K(F(1,4))))
for n in range(1,8):
    for _ in range(12):
        C={0}
        for _ in range(n):
            v=rng.randrange(1<<n)
            if rng.randrange(2):C|={x^v for x in C}
        a=sum(3**((x^y).bit_count()) for x in C for y in C)
        assert F(a,len(C)*4**n)==F(sum(3**x.bit_count() for x in C),4**n)

def dot(x,y):return (x&y).bit_count()%2
def restr(x,js):return sum(((x>>p)&1)<<i for i,p in enumerate(js))
def parity(bits):return (-1)**sum(bits)
def coeffs_anf(truth):
    vv=list(truth)
    n=(len(vv)-1).bit_length()
    for i in range(n):
        for x in range(1<<n):
            if (x>>i)&1:vv[x]^=vv[x^(1<<i)]
    return vv
# Non-XOR-circulant kernels, including signed and purely imaginary entries.
# Independent direct affine-subspace sum
# versus Fourier membership with affine and dual seeds and block expectation.
for _ in range(28):
    blocks=[[0,3],[1,4],[2]]
    n=5
    hs=[rng.randrange(1,32),rng.randrange(1,32)]
    x0=rng.randrange(1<<n)
    C=[x for x in range(1<<n) if not any(dot(x^x0,h) for h in hs)]
    phase=[[rng.randrange(4) for _ in range(1<<len(js))] for js in blocks]
    kernels=[]
    for js in blocks:
        k=1<<len(js)
        M=[]
        for x in range(k):
            row=[rng.randrange(-3,5) for _ in range(k)]
            den=1+sum(map(abs,row))
            row=[K(F(v,den))*(I if rng.randrange(2) else ONE) for v in row]
            M.append(row)
        kernels.append(M)
    def phase_at(x):return sum(P[restr(x,js)] for P,js in zip(phase,blocks))%4
    roots=[ONE,I,-ONE,-I]
    direct=ZERO
    for x in C:
        for y in C:
            c=roots[(phase_at(y)-phase_at(x))%4]
            for M,js in zip(kernels,blocks):c=c*M[restr(x,js)][restr(y,js)]
            direct+=c
    direct=direct*F(1,len(C))
    dual=ZERO
    for x in C:
        for w in range(1<<len(hs)):
            v=0
            for j,h in enumerate(hs):
                if (w>>j)&1:v^=h
            row=ONE
            for M,P,js in zip(kernels,phase,blocks):
                u=restr(x,js)
                row=row*sum(M[u][y]*roots[(P[y]-P[u]+2*dot(restr(v,js),y^u))%4] for y in range(len(P)))
            dual+=row
    assert dual*F(1,len(C)*(1<<len(hs)))==direct
# Independently tabulate two-bit map + phase carry. Non-uniform table output
# phases are selected by an affine input seed of 3 bits; two further dual bits.
for _ in range(48):
    g=[rng.randrange(1<<3) for _ in range(4)]
    bias=[rng.randrange(2) for _ in g]
    outs=[[rng.randrange(4) for _ in range(4)] for _ in range(2)]
    phases=[[rng.randrange(4) for _ in range(4)] for _ in range(2)]
    ls=[];hs=[]
    for s in range(32):
        e=0
        for j in range(2):
            u=sum((dot(g[2*j+i],s&7)^bias[2*j+i])<<i for i in range(2))
            v=outs[j][u]
            e+=phases[j][v]-phases[j][u]+2*dot(s>>3,v^u)
        ls.append(e&1);hs.append((e>>1)&1)
    assert max(t.bit_count() for t,p in enumerate(coeffs_anf(ls)) if p or t==0)<=2
    assert max(t.bit_count() for t,p in enumerate(coeffs_anf(hs)) if p or t==0)<=4
# Binary fields using x^2+x+1, x^3+x+1, x^4+x+1.
for m,f in ((2,7),(3,11),(4,19)):
    q=1<<m
    def gf(a,b):
        out=0
        while b:
            if b&1:out^=a
            b>>=1
            a<<=1
            if a&q:a^=f
        return out
    def tr(x):
        s=0
        for _ in range(m):
            s^=x
            x=gf(x,x)
        assert s in [0,1]
        return s
    s=6
    values=[]
    for a in range(q):
        for b in range(q):
            u=0
            z=1
            for j in range(s):
                u|=tr(gf(a,z))<<j
                z=gf(z,b)
            values.append(u)
    for t in range(1,1<<s):
        assert abs(sum((-1)**dot(t,u) for u in values))<=(s-1)*q
print("PASS: 48 exact Pauli cover circuits, 84 code embeddings, 28 signed block identities, 48 phase-degree checks, 189 trace bias checks")

"""Exact mixed/stabilizer center tracking and scaled coherent precision tests."""
from collections import defaultdict
from fractions import Fraction as F
from math import lcm
from itertools import product
from math import isqrt
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

Z=(0,0)
def add(a,b): return a[0]+b[0],a[1]+b[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a): return a[0],-a[1]
def sc(a,n): return a[0]*n,a[1]*n
def par(a): return -1 if a.bit_count()%2 else 1
def phase(k): return ((1,0),(0,1),(-1,0),(0,-1))[k%4]
def gs(items):
    v=Z
    for u in items: v=add(v,u)
    return v
def ac(P,Q):
    x,z=P;u,v=Q
    return ((x&v)^(z&u)).bit_count()%2
def expect(dr,x,z):
    u=gs(sc(v,par(a&z)) for (a,b),v in dr.items() if a^b==x)
    re,im=mul(u,phase((x&z).bit_count()))
    assert im==0
    return re
def density(vecs):
    dr=defaultdict(lambda:Z)
    for V in vecs:
        for (a,u),(b,v) in product(V.items(),repeat=2):
            dr[a,b]=add(dr[a,b],mul(u,conj(v)))
    return {p:z for p,z in dr.items() if z!=Z}

def basis(xs):
    res=[]; piv={}
    for x in xs:
        y=x
        while y:
            j=y.bit_length()-1
            if j not in piv:
                piv[j]=y
                res.append(x)
                break
            y^=piv[j]
    return res
def span(xs):
    S={0}
    for x in xs: S|={y^x for y in S}
    return S


O=(1,0)
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def neg(a):return -a[0],-a[1]
def n2(a):return a[0]*a[0]+a[1]*a[1]
def gsum(xs):return gs(xs)

def nearest(dr,n):
    A={a:v[0] for (a,b),v in dr.items() if a==b and v[0]}
    tr=sum(A.values()); M=len(A); scales=200*M
    cand=[]
    for w in sorted({a^b for a in A for b in A}):
        S=sum(isqrt(scales*scales*p*A[a^w])
              for a,p in A.items() if a^w in A)
        if 3*S>=2*scales*tr:cand.append(w)
    B=basis(cand); h=len(B)
    assert 4**h<=M**5
    B=basis(B+[1<<j for j in range(n)])
    cb=[0]
    for b in B:cb+=[a^b for a in cb]
    inv={v:k for k,v in enumerate(cb)}; hi=1<<h
    diag=defaultdict(dict)
    for (a,b),z in dr.items():
        a=inv[a];b=inv[b]
        if a>>h==b>>h: diag[a>>h][a%hi,b%hi]=z
    H=set()
    for x,z in product(range(hi),repeat=2):
        E=sum(abs(expect(block,x,z)) for block in diag.values())
        if 2*E*E>tr*tr:H.add((x,z))
    assert all(not ac(S,T) for S,T in product(H,repeat=2))
    ext=span([u*hi+v for u,v in H])
    out=set()
    for x,z in product(range(1<<n),repeat=2):
        a=inv[x]
        if a>=hi:continue
        b=sum(((B[j]&z).bit_count()%2)<<j for j in range(h))
        if a*hi+b not in ext:continue
        E=expect(dr,x,z)
        assert 2*E*E>tr*tr
        out.add((x,z,1 if E>0 else -1))
    assert len(out)==1<<n
    return out

def action(bs,op):
    mode,i,j=op; b=1<<i;c=1<<j
    out=[]
    for v in bs:
        size=len(v)
        if mode=="h":
            out.append([sub(v[q^b],z) if q&b else add(z,v[q^b])
                        for q,z in enumerate(v)])
        elif mode=="s":
            out.append([mul((0,1),z) if q&b else z for q,z in enumerate(v)])
        elif mode=="x":
            out.append([v[q^b] for q in range(size)])
        elif mode=="cx":
            out.append([v[q^(c if q&b else 0)] for q in range(size)])
        elif mode=="r":
            C=j*j-1;S=2*j
            out.append([add(sc(z,C),sc(v[q^b],S if q&b else -S))
                        for q,z in enumerate(v)])
        elif mode=="d":
            out.append([sc(z,24 if q&b else 25) for q,z in enumerate(v)])
            out.append([Z if q&b else sc(v[q|b],7) for q in range(size)])
        else: raise ValueError(mode)
    return out

def dens(vs):return density([{q:z for q,z in enumerate(v) if z!=Z} for v in vs])
def trace(dr):return sum(v[0] for (a,b),v in dr.items() if a==b)

def do_trajectory(rng,n):
    K=1<<n
    center=[O]+[Z]*(K-1)
    actual=[center[:]]
    case=[("r",0,5000),("d",0,1)]
    for j in range(20):
        i,k=rng.sample(range(n),2)
        case.append((rng.choice(("h","s","x","cx","r")),i,k))
        if case[-1][0]=="r":case[-1]=("r",i,5000+j)
    phase_counts=0
    for op in case:
        scratch=action([center],op)
        actual=action(actual,op)
        if op[0] not in ("r","d"):center=action([center],op)[0]
        dr=dens(scratch)
        got=nearest(dr,n)
        expected=set()
        cr=dens([center]);tc=trace(cr)
        for x,z in product(range(K),repeat=2):
            E=expect(cr,x,z)
            if abs(E)==tc:expected.add((x,z,1 if E>0 else -1))
        assert got==expected
        actual_mass=sum(sum(map(n2,v)) for v in actual)
        F1=F(sum(n2(gs(mul(conj(c),z) for c,z in zip(center,v)))
                 for v in actual),actual_mass*tc)
        assert F1>=F(999,1000)
        phase_counts+=sum(x!=0 for x,z,s in got)
    return len(case),phase_counts

def rational_ambiguity():
    a,b=F(99,101),F(20,101)
    c,s=F(12,13),F(5,13)
    delta=F(1,5)
    assert b<delta
    c1,s1=c*a+s*b,s*a-c*b
    c2,s2=c*a-s*b,s*a+c*b
    assert s1*s1<delta*delta
    assert (c2+s2)**2/2>1-delta*delta
    assert (c1+s1)**2/2<1-delta*delta and s2*s2>delta*delta
    return 1

def eye(n):return [[O if i==j else Z for j in range(n)] for i in range(n)]
def dg(A):return [[conj(x) for x in r] for r in zip(*A)]
def mm(A,B):
    return [[gsum(mul(x,y) for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def mlin(*xs):
    A=xs[0][0]
    return [[gsum(mul(k,B[i][j]) for B,k in xs) for j in range(len(A[0]))]
            for i in range(len(A))]
def rot(A,c,s):
    return mlin((eye(len(A)),O),(mm(A,A),(c-1,0)),(A,(0,s)))
def scaled(A):
    den=lcm(*(x.denominator for r in A for z in r for x in z))
    return [[tuple(int(x*den) for x in z) for z in r] for r in A],den

def fine_probe(m,c,s,delta,plateau=None):
    cc=F(m*m-1,m*m+1); ss=F(2*m,m*m+1)
    p=s*s; z=2*p-1; w=2*c*s
    V=[[O,Z,Z],[Z,(0,z),(0,w)],[Z,(0,w),(0,-z)]]
    A=[[Z,O,Z],[O,Z,Z],[Z,Z,Z]]
    B=mm(V,mm(A,dg(V)))
    assert mm(V,dg(V))==eye(3)
    assert B==[[Z,(0,-z),(0,-w)],[(0,z),Z,Z],[(0,w),Z,Z]]
    bracket=mlin((mm(A,B),O),(mm(B,A),(-1,0)))
    assert [v[0] for v in bracket]==[(0,2*z),Z,Z]
    R,T=rot(A,cc,ss),rot(A,cc,-ss)
    assert mm(R,T)==eye(3)
    G=[dg(V),T,V,T,dg(V),R,V,R]
    seq=[scaled(g) for g in G]
    L=int(delta*m*m/32) if plateau is None else int(plateau*m*m/4)
    v=[O,Z,Z];d=1; count=0
    for _ in range(L):
        for C,M in seq:
            v=[gsum(mul(x,y) for x,y in zip(r,v)) for r in C]
            d*=M
            assert sum(map(n2,v))==d*d
            assert m*m*(n2(v[1])+n2(v[2]))<=64*d*d
            nn=n2(add((d,0),v[0])); dd=4*d*d
            assert (dd-nn)*delta.denominator**2<=dd*delta.numerator**2
            count+=1
    y=F(v[0][1],d)
    a=(1-y)/2
    target=delta/50 if plateau is None else F(1,6)
    if p>=F(2,3):
        assert a>=F(1,2)+target
    if p<=F(1,3):
        assert a<=F(1,2)-target
    return count,int(p>=F(2,3) or p<=F(1,3))


def main():
    rng=Random(39162)
    ct=nonzero=0
    for n in (2,3,4):
        for _ in range(5):
            a,b=do_trajectory(rng,n)
            ct+=a;nonzero+=b
    rot=hard=0
    for delta in (F(1,10),F(1,15),F(1,23)):
        m=(-F(17,2)/delta).__floor__()*-1
        for c,s in ((F(24,25),F(7,25)),(F(7,25),F(24,25))):
            a,b=fine_probe(m,c,s,delta)
            rot+=a;hard+=b
    extra=0
    for m in (67,85):
        for c,s in ((F(39999,40001),F(400,40001)),(F(400,40001),F(39999,40001))):
            a,b=fine_probe(m,c,s,F(19,100),F(37,200))
            assert b
            extra+=a
    r1,r2=F(169,1000),F(17,100)
    assert r1*r1*(1-r1*r1)<F(1,36)<r2*r2*(1-r2*r2)
    assert hard==6 and ct==330 and nonzero>0
    print("PASS",ct,"exact center resets;",nonzero,"non-diagonal labels;",
          rot,"small-precision exact prefixes;",hard,"small-gap outputs;",
          extra,"standard-gap above-threshold prefixes;",
          rational_ambiguity(),"rational ambiguity")
if __name__=="__main__":
    main()

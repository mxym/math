#!/usr/bin/env python3
"""Finite, exact checks of output-fibre differentiation, filtering, and rank gaps."""
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Use ordinary Python, not -O.")
rng=Random(51715225)
def dot(a,b): return (a&b).bit_count()&1
def fold(A):
    r=0
    for a in A:r^=a
    return r
def span(A):
    S={0}
    for a in A:S|={x^a for x in S}
    return S
def basis(A):
    vs={}
    for a in A:
        while a:
            j=a.bit_length()
            if j in vs:a^=vs[j]
            else:
                vs[j]=a
                break
    return list(vs.values())
def value(F,x): return sum((x&m)==m for m in F)&1
def pmul(A,B):
    out=set()
    for a in A:
        for b in B:out^={a|b}
    return out

def paths(n,gs,x0):
    wires=[{0} if x0>>j&1 else set() for j in range(n)]
    h=0
    F=set()
    for G,*ts in gs:
        if G=='H':
            j=ts[0]
            p={1<<h}
            h+=1
            F^=pmul(wires[j],p)
            wires[j]=p
        elif G=='X':wires[ts[0]]^={0}
        elif G=='CX':wires[ts[1]]^=wires[ts[0]]
        else:
            p={0}
            for j in ts:p=pmul(p,wires[j])
            F^=p
    return h,F,wires

def direct(n,gs,x0,obs):
    a=[int(j==x0) for j in range(1<<n)]
    h=0
    for G,*ts in gs:
        if G=='H':
            bit=1<<ts[0]
            h+=1
            for j in range(1<<n):
                if not j&bit:
                    a[j],a[j|bit]=a[j]+a[j|bit],a[j]-a[j|bit]
        elif G in ('X','CX'):
            bit=1<<ts[-1]
            for j in range(1<<n):
                if not j&bit and (G=='X' or (j>>ts[0])&1):
                    a[j],a[j|bit]=a[j|bit],a[j]
        else:
            mask=sum(1<<i for i in ts)
            for j in range(1<<n):
                if j&mask==mask:a[j]=-a[j]
    return sum((-1)**dot(obs,j)*z*z for j,z in enumerate(a)),h

def polar_eval(F,a,b,c):
    return fold(value(F,z) for z in (0,a,b,c,a^b,a^c,b^c,a^b^c))
def contr_quadratic_phase(F,h,a):
    # Quadratic part of D_a F as an alternating-matrix row list.
    return [sum(polar_eval(F,a,1<<i,1<<j)<<j for j in range(h)) for i in range(h)]

def eval_quadratic_by_elim(h, fs):
    F=set(fs)
    ans=1
    for j in range(h-1,-1,-1):
        b=1<<j
        lin={m^b for m in F if m&b}
        assert all(m.bit_count()<=1 for m in lin)
        F={m for m in F if not m&b}
        if len(lin-{0})==0:
            if lin:return 0
            ans*=2
            continue
        v=max(lin)
        lin.remove(v)
        R=set()
        for a in F:
            if a&v:R^=pmul({a^v},lin)
            else:R^={a}
        # v was fixed by the constraint, so do not count a new factor at its index.
        # Track fixed coordinates separately by deleting and compressing its bit.
        k=v.bit_length()-1
        R={(a&((1<<k)-1))|((a>>(k+1))<<k) for a in R}
        return 2*ans*eval_quadratic_by_elim(j-1,R)
    return ans*((-1)**(0 in F))
def anf(vals):
    a=list(vals)
    for i in range((len(a)-1).bit_length()):
        for k in range(len(a)):
            if k>>i&1:a[k]^=a[k^(1<<i)]
    return {k for k,p in enumerate(a) if p}

passes=0
obs_reduced=0
for it in range(96):
    n=3
    if it<8:
        # A three-Hadamard-layer circuit with both diagonal phases.
        gs=[('H',j) for j in range(3)]+[('CCZ',0,1,2)]
        gs += [('H',j) for j in range(3)]+[('CCZ',0,1,2)]+[('H',j) for j in range(3)]
    else:
        gs=[]
        extra=0
        for _ in range(15):
            gate=rng.choice(['H','H','H','X','Z','CX','CZ','CCZ'])
            if gate=='H':
                if extra>=8:gate='CCZ'
                else:extra+=1
            gs.append((gate,*rng.sample(range(n),{'CX':2,'CZ':2,'CCZ':3}.get(gate,1))))
    obs=(1+it%7) if it<8 else rng.randrange(1,8)
    x0=rng.randrange(8)
    h,F,W=paths(n,gs,x0)
    expected,h2=direct(n,gs,x0,obs)
    assert h==h2
    lam=set()
    for j in range(n):
        if obs>>j&1:lam^=W[j]
    Fv=[value(F,x) for x in range(1<<h)]
    Lv=[value(lam,x) for x in range(1<<h)]
    domain={d for d in range(1<<h) if all(value(w,d)==value(w,0) for w in W)}
    t={d:contr_quadratic_phase(F,h,d) for d in domain}
    natural=sum((-1)**(Fv[p]^Fv[p^d]^Lv[p]) for d in domain for p in range(1<<h))
    assert natural==expected  # both sides are numerators with denominator 2^h
    initial=len(domain)
    while domain:
        a=min(domain)
        U=basis(d^a for d in domain)
        assert {a^d for d in span(U)}==domain
        E=basis(e for e in range(1<<h) if all(not fold(t[d][j] for j in range(h) if e>>j&1) for d in [a]+[a^v for v in U]))
        next_domain={d for d in domain if all(Fv[e]^Fv[e^d]^Fv[0]^Fv[d]^Lv[e]^Lv[0]==0 for e in E)}
        for d in domain-next_domain:
            assert sum((-1)**(Fv[p]^Fv[p^d]^Lv[p]) for p in range(1<<h))==0
        if next_domain==domain:break
        domain=next_domain
    if len(domain)<initial:obs_reduced+=1
    groups={}
    for d in domain:groups.setdefault(tuple(t[d]),[]).append(d)
    actual=0
    for g in groups.values():
        d0=min(g)
        U=basis(d^d0 for d in g)
        shifts=[0]
        for b in U:shifts += [x^b for x in shifts]
        assert {d0^z for z in shifts}==set(g)
        ph=[Fv[p]^Fv[p^d0^d]^Lv[p] for d in shifts for p in range(1<<h)]
        q=anf(ph)
        assert all(a.bit_count()<=2 for a in q)
        actual+=eval_quadratic_by_elim(h+len(U),q)
    assert actual==natural
    passes+=1
assert obs_reduced>=15

# Over F_{2^m}, compare (a) the derivative quadratic from a field trace on actual
# bit values, (b) its independent finite-field block-matrix rank.
def test_field(m,poly):
    q=1<<m
    def MUL(a,b):
        v=0
        while b:
            if b&1:v^=a
            a<<=1
            if a&q:a^=poly
            b>>=1
        return v
    def TR(a):
        v=0
        for _ in range(m):
            v^=a
            a=MUL(a,a)
        assert v in (0,1)
        return v
    elems={1<<j for j in range(3*m)}
    def split(x):return tuple((x>>(j*m))&(q-1) for j in range(3))
    def qform(d,x):
        a,b,c=split(d)
        X,Y,Z=split(x)
        return TR(MUL(a,MUL(Y,Z))^MUL(b,MUL(X,Z))^MUL(c,MUL(X,Y)))
    for d in range(1,q**3):
        mat=[sum((qform(d,i)^qform(d,j)^qform(d,i^j))*j for j in elems) for i in elems]
        assert len(basis(mat))==2*m
    return q**3-1
assert sum(test_field(m,p) for m,p in ((1,3),(2,7),(3,11)))==581
print(f"PASS: {passes} physical circuits, {obs_reduced} successful direction shrinkages, 581 nonzero field-trace ranks")


def makeField(m,poly):
    q=1<<m
    def mul0(a,b):
        v=0
        while b:
            if b&1:v^=a
            b>>=1
            a<<=1
            if a&q:a^=poly
        return v
    M=[[mul0(a,b) for b in range(q)] for a in range(q)]
    def Tr(a):
        v=0
        for _ in range(m):
            v^=a
            a=M[a][a]
        assert v in (0,1)
        return v
    return q,M,[Tr(a) for a in range(q)]

def fq_direct(q,M,T,gs,n,start):
    S={tuple(start):1}
    k=0
    for gate in gs:
        typ,j,*rest=gate
        N={}
        if typ=='F':
            k+=1
            for p,w in S.items():
                for v in range(q):
                    t=list(p);t[j]=v;t=tuple(t)
                    N[t]=N.get(t,0)+w*((-1)**T[M[p[j]][v]])
        elif typ=='E': # phase uses a linear or cubic monomial on stated wires
            coef,*ws=rest
            for p,w in S.items():
                a=coef
                for i in ws:a=M[a][p[i]]
                N[p]=w*((-1)**T[a])
        else: # Reversible field shear on j, sourced on a different wire.
            coef,i=rest
            for p,w in S.items():
                t=list(p);t[j]^=M[coef][M[p[i]][p[i]]];t=tuple(t)
                N[t]=w
        S=N
    assert sum(w*w for w in S.values())==q**k
    return S,k

q,M,Tr=makeField(2,7)
for it in range(29):
    n=3
    k=it%4
    gs=[]
    for j in range(2*k+1):
        if j%2:gs.append(('F',rng.randrange(n)))
        if j%3:
            a,b=rng.sample(range(n),2)
            gs.append(('C',a,rng.randrange(q),b))
        gs.append(('E',0,rng.randrange(q),*rng.sample(range(n),1 if j%2 else 3)))
    x0=tuple(rng.randrange(q) for _ in range(n))
    weights,k2=fq_direct(q,M,Tr,gs,n,x0)
    assert k2==k
    data=[]
    for v in product(range(q),repeat=k):
        x=list(x0)
        P=0
        jF=0
        for typ,j,*ws in gs:
            if typ=='F':
                P^=M[x[j]][v[jF]];x[j]=v[jF];jF+=1
            elif typ=='C':
                a,b=ws
                x[j]^=M[a][M[x[b]][x[b]]]
            else:
                a,*J=ws
                for b in J:a=M[a][x[b]]
                P^=a
        data.append((tuple(x),P))
    u0=rng.randrange(q)
    eflags=[rng.randrange(q) for _ in range(n)]
    def inside(y):
        return (M[y[0]][y[1]]^y[2])==u0
    def shift(y):return fold(M[a][b] for a,b in zip(eflags,y))
    A0=A1=B0=B1=0
    yy=next(iter(weights))
    for y,p in data:
        if y==yy:
            A0+=1
            A1+=sum((M[z][z]^z)==p for z in range(q))
        for z,pp in data:
            if y==z and inside(y):
                B0+=1
                B1+=sum((M[v][v]^v)==(p^pp^shift(y)) for v in range(q))
    assert A1-A0==weights.get(yy,0)
    assert B1-B0==sum(w*w*(-1)**Tr[shift(y)] for y,w in weights.items() if inside(y))

parity_checks=0
axis_checks=0
for m,poly in ((1,3),(2,7),(3,11)):
    q,M,Tr=makeField(m,poly)
    n=3
    for alpha,beta in ((1,1),(q-1,1),(1,q-1)):
        C=list(('F',j) for j in range(n))+[('E',0,alpha,0,1,2)]
        C+=list(('F',j) for j in range(n))+[('E',0,beta,0,1,2)]
        C+=list(('F',j) for j in range(n))
        S,k=fq_direct(q,M,Tr,C,n,(0,0,0))
        E=[]
        for j in range(n):
            for a in range(1,q):E.append(tuple(a if z==j else 0 for z in range(n)))
        E+=list(product(range(q),repeat=n)) if m<3 else [tuple(rng.randrange(q) for _ in range(n)) for _ in range(24)]
        for ell in set(E)-{(0,0,0)}:
            res=sum(w*w*(-1)**Tr[fold(M[a][b] for a,b in zip(ell,y))] for y,w in S.items())
            assert abs(res)*q<5*q**k
            if sum(bool(a) for a in ell)==1:
                assert res==(q-1)*q**(k-2)
                axis_checks+=1
            parity_checks+=1
print(f"PASS: 29 exact Artin-Schreier translations, {parity_checks} field-parity bounds including {axis_checks} one-axis equalities")

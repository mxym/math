from itertools import product
import random


def arithmetic(mod):
    def add(x,y):
        if mod==4:
            return ((x%4+y%4)%4) + 4*((x//4+y//4)%4)
        return (x+y) % mod
    if mod!=4:
        raise ValueError(mod)
    def mul(x,y):
        a,b=x%4,x//4; c,d=y%4,y//4
        return ((a*c-b*d)%4) + 4*((a*d+b*c-b*d)%4)
    def neg(x):
        return (-x%4) + 4*(-(x//4)%4)
    return add,mul,neg


def mm(x,y,add,mul):
    return tuple(add(mul(x[2*i],y[j]),mul(x[2*i+1],y[2+j]))
                 for i in range(2) for j in range(2))


def normalizer():
    add,mul,neg=arithmetic(4)
    one=(1,0,0,1); n=(0,1,neg(1),0)
    Teich=(1,4,15)
    assert mul(4,4)==15 and mul(4,15)==1
    def mat(a,b):
        return mm(a,b,add,mul)
    def inv(x):
        a,b,c,d=x
        assert add(mul(a,d),neg(mul(b,c)))==1
        return d,neg(b),neg(c),a
    def torus(u):
        v=next(v for v in range(16) if mul(u,v)==1)
        return u,0,0,v
    def act(g,c):
        return (g[1],g[0],g[2]) if c else g
    def prod(x,y):
        g,c=x; h,d=y
        return tuple(mat(a,b) for a,b in zip(g,act(h,c))),c^d
    # Chosen component generator differs from the pinned swap by a genuinely
    # nontrivial Teichmuller torus element. Its square is not the identity.
    a=(torus(4),one,torus(15))
    a_inv=tuple(inv(x) for x in a)
    assert prod((a,1),(a,1))==((torus(4),)*3,0)
    keys=list(product(product(range(2),repeat=3),repeat=2))
    def encode(w,z,t,c):
        g=tuple(mat(torus(neg(u) if q else u),n if v else one) for u,q,v in zip(t,z,w))
        return (tuple(mat(x,y) for x,y in zip(g,a)) if c else g),c
    signed={neg(u) if z else u:z for u,z in product(Teich,range(2))}
    def phase(x):
        h,c=x
        g=tuple(mat(u,v) for u,v in zip(h,a_inv)) if c else h
        toral=[]
        for x in g:
            is_n=int(x[0]==0)
            amp=x[1] if is_n else x[0]
            toral.append(is_n+2*signed[amp])
        return (toral[0]+toral[1])%4
    def verify(w,z,t,c,v,r,s,d):
        x,y=encode(w,z,t,c),encode(v,r,s,d)
        assert phase(x)==(w[0]+w[1]+2*(z[0]+z[1]))%4
        assert phase(prod(x,y))==(phase(x)+phase(y))%4
    total=0
    for (w,z),(v,r),c,d in product(keys,keys,range(2),range(2)):
        verify(w,z,(1,1,1),c,v,r,(1,1,1),d)
        total+=1
    rng=random.Random(73)
    for j in range(2048):
        w,z=rng.choice(keys)
        v,r=rng.choice(keys)
        t=tuple(rng.choice(Teich) for _ in range(3))
        s=tuple(rng.choice(Teich) for _ in range(3))
        verify(w,z,t,j&1,v,r,s,(j>>1)&1)
    return total,2048


def first_order(det_mode):
    add4=lambda x,y:(x+y)%4
    mul4=lambda x,y:x*y%4
    add2=lambda x,y:x^y
    mul2=lambda x,y:x*y
    def m4(a,b): return mm(a,b,add4,mul4)
    def m2(a,b): return mm(a,b,add2,mul2)
    E=(1,0,0,1); C=(1,0,0,0); zero=(0,0,0,0)
    D=(3,0,0,1)
    def iv4(x):
        a,b,c,d=x
        q=pow((a*d-b*c)%4,-1,4)
        return tuple(q*z%4 for z in (d,-b,-c,a))
    def iv2(x):
        a,b,c,d=x
        return d,b,c,a
    def sum2(x,y):
        return tuple(a^b for a,b in zip(x,y))
    def ad(x,b):
        return m2(m2(x,b),iv2(x))
    E0=(E,0)
    def reduced(a):
        return tuple(z&1 for z in a)
    rs=[a for a in product(range(2),repeat=4) if m2(a,iv2(a))==E]
    elements=list(product(rs,range(2)))
    valid={}
    for a in product(range(4),repeat=4):
        d=(a[0]*a[3]-a[1]*a[2])%4
        if d&1 and (det_mode!='SL2' or d==1):
            valid.setdefault(reduced(a),a)
    valid[E]=E
    assert set(valid)==set(rs)
    def rx(x,y):
        g,c=x; h,d=y
        return m2(g,h),c^d
    def action(x,b):
        return ad(x[0],b)
    bs={}
    for x,y in product(elements,repeat=2):
        g,c=x;h,d=y
        G,H=valid[g],valid[h]
        rhoH=m4(m4(D,H),D) if c else H
        real=m4(G,rhoH)
        ref=m4(G,H)
        quotient=m4(real,iv4(ref))
        measured=tuple(z>>1 for z in quotient)
        # Lie adjoint-torus direction in ambient GL2 gives the difference
        # C - Ad(h) C, even if the direction C is unavailable in sl2.
        delta=sum2(C,ad(h,C)) if c else zero
        b=ad(g,delta)
        assert b==measured
        bs[x,y]=b
        if det_mode=='GL2':
            def c1(z):
                return ad(z[0],C) if z[1] else zero
            assert b==sum2(sum2(c1(x),action(x,c1(y))),c1(rx(x,y)))
        else:
            assert b[0]==b[3]
    for x,y,z in product(elements,repeat=3):
        assert sum2(bs[x,y],bs[rx(x,y),z])==sum2(action(x,bs[y,z]),bs[x,rx(y,z)])
    assert bs[E0,E0]==zero
    # In SL2, this pair has equal residue products but a nonsymmetric
    # detected multiplier, annihilating any possibility of a coboundary.
    s,n=(E,1),((0,1,1,0),0)
    assert rx(s,n)==rx(n,s)
    assert bs[s,n]==E and bs[n,s]==zero
    return len(bs), len(elements)**3


def central_component_equations():
    checks=0
    def pairs(F):
        return {(a,b):F[a]^F[b]^F[a^b] for a,b in product(range(4),repeat=2)}
    ps=list(product(range(4),repeat=2))
    slots=[(x,y) for x,y in ps if x*y]
    triples=list(product(range(4),repeat=3))
    states=[]
    for z in product(range(2),repeat=len(slots)):
        f={xy:0 for xy in ps}
        f.update(zip(slots,z))
        if all(f[x,y]^f[x^y,w]^f[y,w]^f[x,y^w]==0 for x,y,w in triples):
            states.append(f)
    # d=0 models a non-liftable adjoint congruence. Independently of A,
    # sign-free additive central cocycles have 16 possibilities here.
    assert len(states)==16
    kernel=[]
    for V in product(range(2),repeat=3):
        F=(0,)+V
        v=pairs(F)
        if all(x==0 for x in v.values()):
            kernel.append(F)
        for f in states:
            assert all((f[x,y]^v[x,y])^(f[x^y,w]^v[x^y,w])==
                       (f[y,w]^v[y,w])^(f[x,y^w]^v[x,y^w]) for x,y,w in triples)
            checks += 1
    rule={(x,y):((x&1)*(y>>1)) for x,y in ps}
    assert rule in states and rule[1,2]!=rule[2,1]
    assert all(rule!=pairs((0,)+v) for v in product(range(2),repeat=3))
    return len(states),len(kernel),checks


print("extended normalizer over W2(F4), exhaustive phase / nonconstant units:", normalizer())
print("actual additive component cocycles, SL2 / GL2:",first_order('SL2'),first_order('GL2'))
print("C2^2 central deformation states / nonliftable homomorphisms / gauge checks:",central_component_equations())

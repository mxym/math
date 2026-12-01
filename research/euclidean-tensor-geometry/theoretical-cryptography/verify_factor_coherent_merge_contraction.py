#!/usr/bin/env python3
"""Exact-arithmetic regression for FactorCoherentMergeContraction.md."""
from fractions import Fraction as F

ZERO=(F(0),F(0))
ONE=(F(1),F(0))
PH=(ONE,(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1)))


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def scale(a,z):
    return a[0]*z,a[1]*z


def powc(a,t):
    b=ONE
    for _ in range(t):
        b=mul(a,b)
    return b


def conj(a):
    return a[0],-a[1]


def parity(x):
    return x.bit_count()&1


def h(p):
    return (p[0]&p[1]).bit_count()


def prod(p,q):
    r=(p[0]^q[0],p[1]^q[1])
    return r,PH[(h(p)+h(q)+2*parity(p[1]&q[0])-h(r))%4]


def ad(G,O):
    # Full signed Pauli multiplication of the explicit small gate expansion.
    out={}
    for p,a in G.items():
        for q,b in G.items():
            ab=mul(conj(a),b)
            for t,u in O.items():
                r,s1=prod(p,t)
                z,s2=prod(r,q)
                c=scale(mul(mul(ab,s1),s2),u)
                out[z]=add(out.get(z,ZERO),c)
    assert all(b==0 for a,b in out.values())
    return {p:a for p,(a,b) in out.items() if a}


def linear(words):
    s={0}
    B=[]
    v={0:0}
    for w in words:
        if w not in s:
            for a in tuple(s):
                v[a^w]=v[a]^(1<<len(B))
            s|={a^w for a in s}
            B.append(w)
    assert len(s)==len(v)==(1<<len(B))
    return s,B,v


def restriction(p,space):
    _,B,v=space
    x,z=p
    if x not in v:
        return None
    r=v[x],sum(parity(z&f)<<j for j,f in enumerate(B))
    diff=h(p)-h(r)
    assert diff%2==0
    return r,1 if diff%4==0 else -1


def restrict(O,space):
    out,reps={},{}
    for p,a in O.items():
        kv=restriction(p,space)
        if kv is not None:
            lab,sgn=kv
            out[lab]=out.get(lab,F(0))+a*sgn
            reps[lab]=(p,sgn)
    return {p:v for p,v in out.items() if v},reps


def lift(v,reps):
    return {reps[p][0]:a*reps[p][1] for p,a in v.items()}


def pauli_rot(p,a,b):
    assert a*a+b*b==1 and p!=(0,0)
    return {(0,0):(a,F(0)),p:(F(0),b)}


def controlled_rot(c,t,a,b):
    return {(0,0): (F(1+a,2),F(0)),(0,1<<c):(F(1-a,2),F(0)),
            (1<<t,1<<t):(F(0),b/2),(1<<t,(1<<t)|(1<<c)):(F(0),-b/2)}


def sign(x):
    return (x > 0) - (x < 0)


def soft(x, lam):
    return sign(x) * max(F(0), abs(x)-lam)


def project(y, L):
    if sum(map(abs, y)) <= L:
        return y[:]
    magnitudes = sorted(map(abs, y), reverse=True)
    total = F(0)
    for k, a in enumerate(magnitudes, 1):
        total += a
        threshold = (total-L)/k
        if k==len(y) or magnitudes[k] <= threshold:
            out = [soft(b, threshold) for b in y]
            assert sum(map(abs, out)) == L
            return out
    raise AssertionError



def test_word(n, gates, R, L, epsilon=F(1,31)):
    T=len(gates)
    Fs=[linear(p[0] for G in gates[i:] for p in G) for i in range(T+1)]
    packed=set()
    cs=[]
    actual_merges=[]
    for i,G in enumerate(gates):
        labels=[x|(z<<n) for x,z in G]
        packed.update(a^b for a in labels for b in labels)
        space,_,_=linear(packed)
        old,new=Fs[i],Fs[i+1]

        def inter(Fs_):
            return sum((p&((1<<n)-1))==0
                       and all(parity((p>>n)&u)==0 for u in Fs_[1]) for p in space)
        ci=inter(new).bit_length()-inter(old).bit_length()
        assert ci>=0
        cs.append(ci)
        rows={}
        for u in space:
            p=R[0]^(u&((1<<n)-1)),R[1]^(u>>n)
            w=restriction(p,new)
            if w is not None:
                v=restriction(p,old)
                assert v is not None
                rows.setdefault(w[0],set()).add(v[0])
        assert all(len(v)==1<<ci for v in rows.values())
    assert sum(cs)<=n

    full={R:F(1)}
    truth,trep=restrict(full,Fs[0])
    est,erep=truth.copy(),trep.copy()
    err=F(0)
    sizes=[]
    before=0
    for i,G in enumerate(gates):
        full=ad(G,full)
        assert sum(map(abs,full.values()))<=L
        exact,trep_new=restrict(full,Fs[i+1])
        check,_=restrict(ad(G,lift(truth,trep)),Fs[i+1])
        assert check==exact
        oracle_old,_=restrict(full,Fs[i])
        if len(oracle_old)>len(exact):
            actual_merges.append((i+1,cs[i]))
        truth,trep=exact,trep_new
        candidate,rep=restrict(ad(G,lift(est,erep)),Fs[i+1])
        keys=tuple(candidate)
        z=project([candidate[p] for p in keys],L)
        lam=epsilon**2/(2*T*L*(1<<sum(cs[i+1:])))
        est={p:soft(v,lam) for p,v in zip(keys,z) if soft(v,lam)}
        erep=rep
        assert len(est)<=L/lam
        assert sum(map(abs,est.values()))<=L
        err=sum((est.get(p,0)-truth.get(p,0))**2 for p in est.keys() | truth.keys())
        assert err<=(1<<cs[i])*before+2*lam*L
        before=err
        sizes.append(len(truth))
    assert err<=epsilon**2
    beta=sum(c for p,c in full.items() if p[0]==0)
    assert beta==truth.get((0,0),0)
    return cs,sizes,actual_merges,full,beta


def wide_fixture(m):
    n=2*m+1
    a0=F(1,4*m)
    a,b=(1-a0*a0)/(1+a0*a0),2*a0/(1+a0*a0)
    c,s=a*a-b*b,2*a*b
    R=(0,1|sum(1<<(j+m+1) for j in range(m)))
    targs=[pauli_rot((1,1|(1<<j)),a,b) for j in range(1,m+1)]
    data=[pauli_rot((1<<j,0),a,b) for j in range(m+1,n)]
    C,sizes,chg,full,beta=test_word(n,targs+data+data,R,F(27))
    assert not any(C)
    assert sizes[2*m-1]==1<<m
    assert beta==powc((c,s),m)[0]*(c*c-s*s)**m
    assert full[R]==c**m*(c*c-s*s)**m
    if m>=2:
        assert full[R]>beta
        assert all(abs(x)<=s*s for p,x in full.items() if p[0]==0 and p!=R)


def real_merge():
    a,b=F(4,5),F(3,5)
    gates=[controlled_rot(1,0,a,b), pauli_rot((2,0),a,b)]
    C,sizes,chg,full,beta=test_word(2,gates,(0,1),F(4))
    assert C==[0,1]
    assert (2,1) in chg
    assert sizes==[2,1]


if __name__=="__main__":
    real_merge()
    for m in (1,2,3,4):
        wide_fixture(m)
    for m in (16,64,192):
        u=F(1,4*m)
        a,b=(1-u*u)/(1+u*u),2*u/(1+u*u)
        c,s=a*a-b*b,2*a*b
        scalar=powc((c,s),m)[0]*(c*c-s*s)**m
        head=c**m*(c*c-s*s)**m
        assert head-scalar>F(1,4)
    print("exact local controlled gates, nonzero merge charge, and normalized error recursion")
    print("zero-charge signed-tail families with true wide quotient and exact physical aggregate")

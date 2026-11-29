"""Exact finite regressions for separated stabilizer-trajectory recovery.

No external dependencies. Tests small cases by full-state oracle; the proof's
reduced algorithm need not build these physical vectors.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import reduce
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

I = (0, 0, 0)
def parity(n):
    return n.bit_count() & 1

def pauli(x,z,sign):
    return x,z,((x&z).bit_count()+2*sign)%4

def mul(a,b):
    x,z,e=a; X,Z,E=b
    return x^X,z^Z,(e+E+2*parity(z&X))%4

def norm(v):
    return sum(x*x for x in v)

def mass(bs):
    return sum(map(norm,bs))

def expect_one(u,p):
    x,z,e=p
    v=sum((-1 if parity(z & j) else 1)*u[j]*u[j^x]
          for j in range(len(u)))
    if e&1:
        assert v==0
        return F(0)
    return -v if e else v

def expect(bs,p):
    return sum(expect_one(v,p) for v in bs)

def step(bs,op):
    kind,i,j=op
    B=1<<i
    if kind=="d":
        outcome=[]
        for u in bs:
            outcome.append(tuple(F(24,25)*v if q&B else v
                                 for q,v in enumerate(u)))
            outcome.append(tuple(F(7,25)*u[q|B] if not q&B else F(0)
                                 for q in range(len(u))))
        return outcome
    out=[]
    for v in bs:
        if kind=="r":
            M=j
            c=F(M*M-1,M*M+1); s=F(2*M,M*M+1)
            u=tuple(c*v[q]+(s if q&B else -s)*v[q^B]
                    for q in range(len(v)))
        elif kind=="x":
            u=tuple(v[q^B] for q in range(len(v)))
        elif kind=="cx":
            u=tuple(v[q^((1<<j) if q&B else 0)] for q in range(len(v)))
        elif kind=="cz":
            u=tuple(-a if q&B and q&(1<<j) else a for q,a in enumerate(v))
        else:
            raise ValueError(kind)
        out.append(u)
    return out

def conj(p,op):
    x,z,e=p
    mode,i,j=op; b=1<<i; c=1<<j
    if mode=="x":
        e+=2*bool(z&b)
    elif mode=="cx":
        if x&b: x^=c
        if z&c: z^=b
    elif mode=="cz":
        if x&b:
            if x&c: e+=2
            z^=c
        if x&c: z^=b
    elif mode=="h":
        xb=bool(x&b); zb=bool(z&b)
        if xb and zb: e+=2
        if xb!=zb: x^=b; z^=b
    elif mode=="s":
        if x&b: e+=1;z^=b
    else:
        raise ValueError(mode)
    return x,z,e%4

def incode(q,G):
    return all(x==0 and (e+2*parity(q&z))%4==0 for x,z,e in G)

def project(bs,G):
    return [tuple(a if incode(q,G) else F(0)
                  for q,a in enumerate(v)) for v in bs]

def xor_basis(values):
    """Kernel basis of a binary map given as its columns."""
    pivots={}; rels=[]
    for j,v in enumerate(values):
        s=1<<j
        while v:
            i=v.bit_length()-1
            if i not in pivots:
                pivots[i]=v,s
                break
            old,track=pivots[i]; v^=old; s^=track
        else:
            rels.append(s)
    return rels

def trajectory(n,k,mixed,rng):
    a=F(1,8)
    M=3000*n
    paulis=tuple(pauli(x,z,s) for x,z,s in
                 product(range(1<<n),range(1<<n),range(2)))
    ideal=[tuple((F(12,13) if not x&1 else F(5,13)) if k and x<2
                 else F(x==0 and not k) for x in range(1<<n))]
    true=ideal[:]; approx=ideal[:]
    S={p for p in paulis if expect(ideal,p)==1}
    initial=S.copy()
    ops=[("r",i,M) for i in range(k,n)]
    if mixed:
        ops += [("d",k,0),("d",n-1,0)]
    for it in range(7):
        i,j=rng.sample(range(n),2)
        ops += [(rng.choice(("cx","cz","x")),i,j)]
    budget=F(0); gapchecks=0; cosets=0; widths=0
    for t,op in enumerate(ops):
        true=step(true,op); temp=step(approx,op)
        assert mass(true)==1
        if op[0] in ("r","d"):
            # Both channel spans lie in the Pauli span of that site.
            C={p for p in S if (p[0]|p[1])&(1<<op[1])==0}
        else:
            ideal=step(ideal,op)
            C={conj(p,op) for p in S}
        witness={p for p in paulis if expect(ideal,p)==1}
        assert len(witness)==1<<(n-k) and all(p[0]==0 for p in witness)
        hy=project(true,witness)
        dt=1-mass(hy); budget+=dt
        assert budget<=a*a/4
        assert min((1-expect(true,p))/2 for p in paulis if p not in witness)>=4*a*a
        gapchecks+=len(paulis)-len(witness)
        keep={q for q in range(1<<n) if incode(q,C)}
        assert len(keep) in (1<<k,1<<(k+1))
        widths+=1
        assert all(v[j]==0 for v in temp for j in range(1<<n) if j not in keep)
        # Evaluate only commuting quotient representatives, with a separately
        # indexed reduced vector. Compare with all physical threshold tests.
        comm=[p for p in paulis if all(not parity(p[0]&z) for _,z,_ in C)]
        seen=set(); recovered=set()
        idx=sorted(keep); pos={q:j for j,q in enumerate(idx)}
        small=[tuple(v[q] for q in idx) for v in temp]
        m=mass(small)
        for p in comm:
            if p in seen: continue
            orbit={mul(p,g) for g in C}; seen|=orbit
            cosets+=1
            x,z,e=p
            E=sum(sum((-1 if parity(z&q) else 1)*v[j]*v[pos[q^x]]
                      for j,q in enumerate(idx)) for v in small)
            if e&1: assert E==0
            if e==2: E=-E
            if (m-E)/2<a*a: recovered|=orbit
        assert cosets>0 and len(seen)==len(comm)
        assert recovered==witness=={p for p in paulis if
                                     (mass(temp)-expect(temp,p))/2<a*a}
        approx=project(temp,recovered)
        residual=[tuple(u-v for u,v in zip(r,s)) for r,s in zip(true,temp)]
        total=[tuple(u-v for u,v in zip(r,s)) for r,s in zip(true,approx)]
        assert mass(total)==dt+mass(project(residual,recovered))<=budget
        cross=sum(sum(u*v for u,v in zip(r,s)) for r,s in zip(true,approx))
        # Square of pure-state distance after a single normalization.
        assert 1-cross*cross/mass(approx)<=budget
        S=recovered
        if t==n-k-1:
            assert len([p for p in paulis if expect(true,p)==1])==1
    return widths,gapchecks,cosets,int(S!=initial)

def term(Ps,exps):
    return reduce(mul,(p for j,p in enumerate(Ps) if exps>>j&1),I)

def add(d,p,n):
    x,z,e=p; e=(e-(x&z).bit_count())%4
    assert e%2==0
    d[x,z]+=n if e==0 else -n

def readout(rng):
    n=rng.randint(2,6); f=rng.randint(0,n)
    mask=(1<<f)-1
    sites=rng.sample(range(n),rng.randint(0,n))
    Ps=[(0,1<<i,2*rng.randrange(2)) for i in sites]
    for _ in range(18):
        i,j=rng.sample(range(n),2)
        op=(rng.choice(("h","s","x","cx","cz")),i,j)
        Ps=[conj(p,op) for p in Ps]
    P=len(Ps)
    S=xor_basis([x&mask for x,z,e in Ps])
    left=defaultdict(F); right=defaultdict(F)
    for r in range(1<<P):
        x,z,e=term(Ps,r)
        if x&mask: continue
        add(left,(x>>f,z>>f,e),F(1,1<<P))
    Q=[]
    for r in S:
        x,z,e=term(Ps,r)
        assert x&mask==0
        Q.append((x>>f,z>>f,e))
    for r in range(1<<len(S)):
        add(right,term(Q,r),F(1,1<<P))
    assert left==right
    return P-len(S),sum(v!=0 for v in left.values()),int(not any(left.values()))

def sharpness():
    phi=(F(12,13),F(5,13))
    eta=(F(-5,13),F(12,13))
    assert norm(phi)==norm(eta)==1 and sum(a*b for a,b in zip(phi,eta))==0
    for M in (33,43,95,300):
        c=F(M*M-1,M*M+1); s=F(2*M,M*M+1)
        a=(c*phi[0],c*phi[1],s*eta[0],s*eta[1])
        b=(c*phi[0]+s*eta[0],c*phi[1]+s*eta[1],F(0),F(0))
        frozen=(0,2,0)
        assert norm(a)==norm(b)==1
        assert 1-mass(project([a],{frozen}))==s*s
        assert mass(project([b],{frozen}))==1
        assert 1-sum(phi[i]*b[i] for i in (0,1))**2==s*s
        for x,z,sign in product(range(4),range(4),range(2)):
            p=pauli(x,z,sign)
            if p not in (I,frozen):
                assert (1-expect([a],p))/2>=F(1,16)
                assert (1-expect([b],p))/2>=F(1,16)
    return 4

def main():
    rng=Random(19211)
    totals=[0,0,0,0]
    for n,k,rep in product((3,4),(0,1),range(4)):
        z=trajectory(n,k,rep%2,rng)
        totals=[a+b for a,b in zip(totals,z)]
    assert totals[0]==176 and totals[3]>=8
    out=list(zip(*(readout(rng) for _ in range(180))))
    sums=list(map(sum,out))
    assert all(sums)
    print("PASS",sharpness(),"sharp instances;",totals,"stage/gap/coset/frame-change",sums,
          "syndrome dimensions/nonzero readout terms/zero effects")
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Independent finite constants and exact small POVM replays; no external packages."""
from fractions import Fraction as F
from random import Random

if not __debug__:
    raise RuntimeError("Do not run with -O")

def add(u,v): return (u[0]+v[0], u[1]+v[1])
def neg(u): return (-u[0],-u[1])
def sub(u,v): return add(u,neg(v))
def mul(u,v): return (u[0]*v[0]+2*u[1]*v[1],u[0]*v[1]+u[1]*v[0])
def sc(t,u): return (t*u[0],t*u[1])
def sign(u):
    a,b=u
    if not a: return (b>0)-(b<0)
    if not b or (a>0)==(b>0): return (a>0)-(a<0)
    # Because sqrt(2) is irrational there is no mixed-sign exact tie.
    return ((a>0)-(a<0)) * ((a*a>2*b*b)-(a*a<2*b*b))

Z=(0,0); O=(1,0); R=(0,F(1,2))
def qsum(seq):
    s=Z
    for a in seq: s=add(s,a)
    return s

# Exact 45-degree Bloch rotations, and full computation of all 16 Walsh entries.
w=[O,Z,Z]
for j in (1,0,1,2,0,1,2):
    u,v=(j+1)%3,(j+2)%3
    w[u],w[v]=mul(R,add(w[u],w[v])),mul(R,sub(w[v],w[u]))
assert w == [(F(1,8),F(5,16)),(F(5,8),-F(1,16)),(F(5,8),0)]
assert qsum(mul(x,x) for x in w) == O
assert all(sign(x)>=0 and sign(sub((F(5,8),0),x))>=0 for x in w)
assert 2*F(5,8)**2 == F(25,32) < 1

def parity(x): return x.bit_count()&1
def poly(x):
    a,b,c,d=((x>>i)&1 for i in range(4))
    return a^c^(a*b*c)^(a*d)^(b*d)^(a*b*d)
f=[(-1)**poly(x) for x in range(16)]
W=[sum(f[x]*(-1)**parity(k&x) for x in range(16)) for k in range(16)]
assert W == [0,0,0,0,4,4,4,4,-4,4,4,-4,0,8,-8,0]
assert max(F(v*v,2**(4+k.bit_count())) for k,v in enumerate(W))==F(1,2)

# Explicit complex vectors over Q(i,sqrt(2)); only used to replay small raw Cliffords.
CZ=(Z,Z); CO=(O,Z); CI=(Z,O); CT=(R,R)
def cadd(u,v): return (add(u[0],v[0]),add(u[1],v[1]))
def csub(u,v): return (sub(u[0],v[0]),sub(u[1],v[1]))
def cmul(u,v): return (sub(mul(u[0],v[0]),mul(u[1],v[1])),
                      add(mul(u[0],v[1]),mul(u[1],v[0])))
def cscale(s,a): return (mul(s,a[0]),mul(s,a[1]))
def norm2(v): return add(mul(v[0],v[0]),mul(v[1],v[1]))

def evolve(v, gates):
    v=list(v)
    for tag,j,k in gates:
        a=1<<j
        if tag=="C":
            b=1<<k
            v=[v[i^(b if i&a else 0)] for i in range(len(v))]
        elif tag=="H":
            for i in range(len(v)):
                if not i&a:
                    p,q=v[i],v[i|a]
                    v[i],v[i|a]=cscale(R,cadd(p,q)),cscale(R,csub(p,q))
        elif tag in "ST":
            g=CI if tag=="S" else CT
            for i in range(len(v)):
                if i&a: v[i]=cmul(g,v[i])
        else: raise ValueError(tag)
    return v

def pauli_xmask(x,z,gates):
    for tag,j,k in gates:
        a=1<<j
        u,v=bool(x&a),bool(z&a)
        if tag=="H":
            if u!=v: x^=a; z^=a
        elif tag=="S":
            if u: z^=a
        elif tag=="C":
            b=1<<k
            if u: x^=b
            if z&b: z^=a
        else: raise ValueError(tag)
    return x

def random_clifford(n,length):
    out=[]
    for j in range(length):
        tag=rng.choice("HSC")
        a=rng.randrange(n)
        b=rng.randrange(n-1)
        out.append((tag,a,b+(b>=a)))
    return out

rng=Random(8403251)
counts=[0,0,0]
for j in range(5):
    n=6
    data=4
    start=[CO]+[CZ]*((1<<n)-1)
    # An entangled two-qubit nonstabilizer input, with signs not matched to the label.
    anc_prep=[("H",4,0),("T",4,0),("C",4,5),("H",5,0)]
    data_prep=[(t,i,0) for i in range(data) for t in "HT"]
    initial=evolve(start,anc_prep+data_prep)
    C=random_clifford(n,16+3*j)
    probs=[]
    for label in range(16):
        v=[v if not parity(label&i) else cscale((-1,0),v)
           for i,v in enumerate(initial)]
        probs.append(list(map(norm2,evolve(v,C))))
        assert qsum(probs[-1])==O
    spectrum=[sc(F(1,16),qsum(sc(f[x],probs[x][y]) for x in range(16)))
              for y in range(1<<n)]
    measure=[sc(F(1,16),qsum(probs[x][y] for x in range(16)))
              for y in range(1<<n)]
    # Covariance under every Z translate, which keeps this orthonormal basis invariant.
    for z in range(16):
        shift=pauli_xmask(0,z,C)
        for s in range(16):
            assert probs[s^z]==[probs[s][y^shift] for y in range(1<<n)]
            counts[0]+=1
    # Full Pauli covariance: verify arbitrary data Paulis, including those changing basis.
    for _ in range(12):
        x,z,s=(rng.randrange(16) for _ in range(3))
        v=[initial[i^x] if not parity((s^z)&(i^x))
           else cscale((-1,0),initial[i^x]) for i in range(1<<n)]
        shift=pauli_xmask(x,z,C)
        assert list(map(norm2,evolve(v,C)))==[probs[s][y^shift] for y in range(1<<n)]
        counts[1]+=1
    # Favorable sign after seeing the raw outcome; then retain selected outcomes.
    for k in range(13):
        take=[True if k==0 else bool(rng.getrandbits(1)) for _ in measure]
        beta=qsum(sc(sign(v),v) for v,e in zip(spectrum,take) if e)
        q=qsum(v for v,e in zip(measure,take) if e)
        assert sign(sub(sc(F(1,2),q),mul(beta,beta)))>=0
        counts[2]+=1

assert counts == [1280,60,65]
print("PASS exact seven rotations, full 16 Walsh values,", *counts,
      "label translations / Pauli covariance / postselection-bound replays")

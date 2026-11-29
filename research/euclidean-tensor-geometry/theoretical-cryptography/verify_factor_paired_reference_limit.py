#!/usr/bin/env python3
"""Fixed-mask real stabilization and finite conditional-tableau checks."""
from fractions import Fraction as F
from random import Random
import verify_factor_transparent_fault_frames as V
import verify_factor_paired_symbolic_support as W

if not __debug__: raise RuntimeError("Run without -O")

def stabilizer(A):
    assert A
    if len({abs(b) for b in A.values()})!=1:return False
    a0=min(A)
    B=V.basis([a^a0 for a in sorted(A)])
    if 1<<len(B)!=len(A):return False
    D=V.pivots(B)
    z=[0]*len(A)
    for a,c in A.items():
        v=V.coor(D,a^a0)
        assert v is not None
        z[v]=(c<0)
    return all(v.bit_count()<=2 for v in V.anf(z,len(B)))

def all_plain(n,C,x,o):
    H=1<<sum(g[0]=="H" for g in C)
    N=0
    for w in range(H):
        k=0
        A={x:1}
        for g in C:
            if g[0]=="H":
                A=V.had(A,g[1],w>>k&1);k+=1
            else:
                A={b:s*t for a,s in A.items() for b,t in [V.monomial(a,g)]}
            assert stabilizer(A)
            N+=1
    return N

def snapshots():
    rng=Random(210119)
    cnt=[0,0,0]
    for t in range(115):
        n=rng.randrange(2,5) if t<80 else 3
        C=[]
        if t>=80:
            if t%3==0:
                C=[("H",0),("H",1),("H",2),("D",0,1,2),("H",0)]
            elif t%3==1:
                C=[("H",0),("H",0),("C",0,1),("H",2),("D",0,1,2),("H",2)]
            else:
                C=[("H",0),("H",0),("H",1),("H",1),("H",2),("D",0,1,2),("H",2)]
        for j in range(rng.randrange(1,12) if t<80 else rng.randrange(0,3)):
            op=rng.choice(["H","H","D","D","C","X"])
            k={"H":1,"C":2,"X":1,"D":rng.randrange(1,min(n,3)+1)}[op]
            C.append((op,*rng.sample(range(n),k)))
        a=rng.randrange(1<<n);o=rng.randrange(n)
        h=sum(g[0]=="H" for g in C)
        if h>6:continue
        J=rng.randrange(1<<h)
        if W.symbolic(n,C,a,o,J)[2] is None:
            cnt[0]+=1
            cnt[1]+=all_plain(n,C,a,o)
        else:cnt[2]+=1
    C=[("H",0),("D",0),("H",0),("H",1),("D",1),("H",1),("H",2),
       ("D",2,0,1),("H",2)]
    assert W.pin(3,C,0,2,6) is None
    assert all_plain(3,C,0,2)==576
    return tuple(cnt)

def phase(x,n):
    return sum((x>>i&7)==7 for i in range(0,n,3))&1

def qphase(a,d,n):
    return phase(a,n)^phase(a^d,n)

def polar(d,n):
    return tuple(qphase(1<<i,d,n)^qphase(1<<j,d,n)^
                 qphase((1<<i)|(1<<j),d,n)^qphase(0,d,n)
                 for i in range(n) for j in range(i))

def orbits():
    rng=Random(210466)
    C=[]
    for n in (3,6,9,12):
        N=1<<n
        P=[polar(d,n) for d in range(N)]
        assert len(set(P))==N
        C.append(N)
        for _ in range(35):
            d,e=rng.sample(range(N),2)
            z=rng.randrange(N);x=rng.randrange(N)
            v=sum(V.sgn(qphase(a,d,n)^qphase(a^x,e,n)^((z&a).bit_count()&1))
                  for a in range(N))
            assert abs(v)*2<=N
    for k in range(17):
        u=F(k,16)
        for j in range(43):
            p=F(j,42)
            assert min(u,p)+(1-p)/2<=(1+u)/2
    return C

if __name__=="__main__":
    print("PASS accepted circuits/primal prefixes/rejected circuits:",snapshots(),
          "; orbit counts:",orbits(),"; fixed-mask/paired-test converse counterexample")

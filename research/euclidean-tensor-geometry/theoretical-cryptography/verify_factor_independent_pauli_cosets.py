#!/usr/bin/env python3
"""Exact channel-expansion checker for independent-axis coset classification."""
from itertools import product
from random import Random
from verify_factor_ordered_pauli_commuting_dilation import comm, mul, parity


def label(p,n):
    x,z,_=p
    return x | (z<<n)


def neg(p):
    return p[0],p[1],(p[2]+2)%4


def fix(p):
    x,z,k=p
    return x,z,k%4


def sign_clifford(p,q):
    # exp(-i*pi/4 P) Q exp(i*pi/4 P).
    if not comm(p,q):
        return q
    x,z,k=mul(p,q)
    return x,z,(k-1)%4


def extract(a,j):
    p=a[j]
    return [sign_clifford(p,q) for q in a[:j]]+[neg(p)]+a[j+1:]


def Heis(a,p):
    """Exact coefficients over Z[sqrt(2)], scale (sqrt(2))^len(a)."""
    start=(p[0],p[1],p[2]%4)
    cur={start:(1,0)}
    for r in a:
        nxt={}
        def add(q,b,c):
            x,z,k=q
            k0=parity(x&z)
            assert (k-k0)%4 in (0,2)
            s=1-((k-k0)%4)
            w=(x,z,k0)
            d,e=nxt.get(w,(0,0))
            nxt[w]=d+s*b,e+s*c
        for q,(b,c) in cur.items():
            if comm(r,q):
                add(q,b,c)
                x,z,k=mul(r,q)
                add((x,z,(k-1)%4),b,c)
            else:
                add(q,2*c,b)
        cur={q:t for q,t in nxt.items() if t!=(0,0)}
    return cur


def left_clifford(a,b,n):
    """Independent exact Pauli action test for U_b U_a^dagger."""
    p=b+[neg(q) for q in a[::-1]]
    for i,j in product(range(n),(0,1)):
        g=(1<<i,0,0) if j==0 else (0,1<<i,0)
        v=Heis(p,g)
        if len(v)!=1:
            return False
        r,s=next(iter(v.values()))
        if len(p)%2:
            if r or abs(s)!=(1<<(len(p)//2)):
                return False
        else:
            if s or abs(r)!=(1<<(len(p)//2)):
                return False
    return True


def seen(lst,n):
    out={0:0}
    for i,p in enumerate(lst):
        u=label(p,n)
        if u in out:
            return None
        out.update({v^u:w^(1<<i) for v,w in tuple(out.items())})
    return out


def info(a,base,n):
    coords=seen(a,n)
    if coords is None or set(base)!=set(coords):
        return None
    m=len(a)
    # All logical functionals on span, expressed in the shared base coordinates.
    fun=[None]*m
    for d in range(1<<m):
        c=sum(parity(d&base[label(p,n)])<<i for i,p in enumerate(a))
        if c and c&(c-1)==0:
            fun[c.bit_length()-1]=d
    out=[]
    for j,p in enumerate(a):
        z=fun[j]
        d=0
        for i,q in enumerate(a[:j]):
            if comm(p,q):
                d^=fun[i]
        y=z^d
        out.append((frozenset((z,y)),z,d))
    assert len(set(k for k,z,d in out))==m
    return out


def predicted(a,b,n):
    if len(a)!=len(b):
        return False
    m=len(a)
    base=seen(a,n)
    A,B=info(a,base,n),info(b,base,n)
    if B is None or {k for k,z,d in A}!={k for k,z,d in B}:
        return False
    bykey={k:(j,z,d) for j,(k,z,d) in enumerate(B)}
    changed=a[:]
    for i,(k,z,d) in enumerate(A):
        j,Z,D=bykey[k]
        assert D==d
        if z!=Z:
            changed=extract(changed,i)
    axes=[None]*m
    perm=[None]*m
    for i,(k,z,d) in enumerate(A):
        j,Z,D=bykey[k]
        axes[j]=changed[i]
        perm[i]=j
        assert axes[j][:2]==b[j][:2]
    for j,i in product(range(m),repeat=2):
        if i<j and perm[i]>perm[j]:
            assert not comm(changed[i],changed[j])
    return all(fix(p)==fix(q) or not any(comm(q,v) for v in b[:j])
               for j,(p,q) in enumerate(zip(axes,b)))


def independent(rng,n,m):
    cases=[(x,z,parity(x&z)+s)
           for x,z,s in product(range(1<<n),range(1<<n),(0,2)) if x or z]
    while True:
        a=rng.sample(cases,k=m)
        if seen(a,n) is not None:
            return a


def main():
    rng=Random(232)
    masks=pairs=yes=0
    for n,m in [(1,0),(1,1),(1,2),(2,2),(2,3),(2,4),(3,4)]:
        for it in range(11):
            a=independent(rng,n,m)
            for bits in range(1<<m):
                b=[neg(p) if bits>>j&1 else p for j,p in enumerate(a)]
                wish=all(not(bits>>j&1) or not any(comm(p,q) for q in a[:j])
                         for j,p in enumerate(a))
                assert left_clifford(a,b,n)==wish
                assert predicted(a,b,n)==wish
                masks+=1
            b=a[:]
            for _ in range(3*m):
                j=rng.randrange(m)
                if j+1<m and rng.randrange(2) and not comm(b[j],b[j+1]):
                    b[j],b[j+1]=b[j+1],b[j]
                else:
                    b=extract(b,j)
            maybe=independent(rng,n,m) if it%3==0 else [
                neg(p) if rng.randrange(2) else p for p in b]
            for candidate in (b,maybe):
                got=predicted(a,candidate,n)
                assert left_clifford(a,candidate,n)==got
                pairs += 1
                yes += got
    # Dependent labels: U = RX RZ RZ^-1 RX. Flipping both X terms is
    # terminal Clifford even though the fourth X (written) is not left-terminal.
    x,z=(1,0,0),(0,1,0)
    a=[x,z,neg(z),x]
    assert left_clifford(a,[neg(x),z,neg(z),neg(x)],1)
    print("PASS: %d exact same-axis masks, %d independent-list coset comparisons (%d yes), "
          "one dependent counterexample" %(masks,pairs,yes))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run in normal Python mode, without -O")
    main()

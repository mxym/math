"""Exact Walsh residues and adaptive affine quadratic-leaf certificates."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from collections import Counter
from fractions import Fraction as F
from random import Random
from verify_factor_terminal_cubic_blocks import (affine, average, ix, odd, out, rank, sample_poly)
from verify_factor_signed_gauss_census import census,residuals

def xor(B):
    z=0
    for x in B:z^=x
    return z

def apply(B,s):return xor(B[i] for i in ix(s))

def sign(v):return 1-2*v

def v2(x):
    return (x&-x).bit_length()-1 if x else 10**6

def int_anf(values,n):
    Y=list(values)
    assert len(Y)==1<<n
    for j in range(n):
        e=1<<j
        for u in range(1<<n):
            if u&e:Y[u]-=Y[u^e]
    return Y

def fwht(values,n):
    Y=list(values)
    assert len(Y)==1<<n
    for j in range(n):
        e=1<<j
        for u in range(0,1<<n,2*e):
            for i in range(u,u+e):
                a,b=Y[i],Y[i+e]
                Y[i],Y[i+e]=a+b,a-b
    return Y

def measure(values,n):
    C=fwht(values,n)
    z=min(v2(a) for a in C)
    G=n-z
    rem=[(a>>z)&1 for a in C]
    chi=max((i.bit_count() for i,v in enumerate(int_anf(rem,n)) if v&1),default=0)
    return G,chi

def valuations():
    rng=Random(3921)
    kinds=Counter()
    for _ in range(240):
        n=rng.randrange(1,9)
        d=rng.randrange(n+1)
        R=sample_poly(n,rng)
        rows=[]
        while len(rows)<d:
            u=rng.getrandbits(n)
            if rank(rows+[u])>len(rows):rows.append(u)
        bs=[rng.getrandbits(1) for _ in rows]
        values=[sign(out(R,y))*int(all(odd(y&b)==v for b,v in zip(rows,bs)))
                 for y in range(1<<n)]
        for u,e in enumerate(int_anf(values,n)):
            need=max(0,(u.bit_count()-d+1)//2)
            assert e % (1<<need)==0
        kinds[d]+=1
    return 240,sorted(kinds.items())

def adaptive_partitions():
    rng=Random(392)
    kinds=Counter()
    for _ in range(160):
        n=rng.randrange(1,9)
        depth=rng.randrange(n+1)
        v=[None]*(1<<n)
        sizes=[]
        def go(x,B,k):
            l=len(B)
            if l==0 or k==0 or rng.randrange(4)==0:
                R=sample_poly(l,rng)
                for y in range(1<<l):
                    z=x^apply(B,y)
                    assert v[z] is None
                    v[z]=sign(out(R,y))
                sizes.append(n-l)
                return
            a=rng.randrange(1,1<<l)
            for b in (0,1):
                c,W=affine(((a,b),),l)
                go(x^apply(B,c),[apply(B,w) for w in W],k-1)
        go(0,[1<<i for i in range(n)],depth)
        assert None not in v and all(y in (-1,1) for y in v)
        g,d=measure(v,n)
        assert max(sizes)>=2*g-n+d
        kinds[d]+=1
    assert max(kinds)>1
    return 160,sorted(kinds.items())

def sharp():
    stats=[]
    for D,R in [(3,1),(3,3),(3,4),(4,2),(4,3),(5,2),(5,3),(6,2)]:
        n=D*R
        phase={((1<<D)-1)<<(D*i) for i in range(R)}
        vv=[sign(out(phase,y)) for y in range(1<<n)]
        g,d=measure(vv,n)
        assert g==R*(D-1) and d==0 and 2*g-n==R*(D-2)
        assert F(sum(vv),1<<n)==(1-F(1,1<<(D-1)))**R
        ww=[1]*(1<<n)+vv
        g,d=measure(ww,n+1)
        assert g==R*(D-1)+1 and d==0 and 2*g-n-1==R*(D-2)+1
        assert F(sum(ww),1<<(n+1))==(1+(1-F(1,1<<(D-1)))**R)/2>F(1,2)
        stats.append((D,R,g,2*g-n-1))
    return stats

def signed_actual(quick):
    output=[]
    for w,f,a,d,physical in residuals():
        if quick and w==12:continue
        D,zero,_=census(f,a,d,0)
        if w==9:
            assert a==21 and d==26 and physical==19
            # Even count of full-rank flags gives the exact global upper on granularity.
            assert D[13][0]+D[13][1]==152 and not D[13][2]
            assert zero==F(3309,1<<32)
            test=[1<<7,1<<8,(1<<7)|(1<<8)]
            coeffs=[census(f^{1<<(a+i) for i in ix(z)},a,d,0)[1] for z in test]
            assert coeffs==[F(-185,1<<31),F(-185,1<<31),F(901,1<<33)]
            G=33
            assert all(int(x*(1<<G))==x*(1<<G) for x in [zero]+coeffs)
            assert odd(xor(int(x*(1<<G))&1 for x in [zero]+coeffs))
            delta=2
        else:
            assert a==27 and d==33 and physical==24 and zero==F(34425,1<<41)
            G=a+d//2
            c=census(f^{1<<(a+9)},a,d,0)[1]
            assert c==F(37717,1<<43) and int(c*(1<<G))&1 and not int(zero*(1<<G))&1
            coeffs=[c];delta=1
        low=2*G-(a+d)+delta
        assert low==a and all((mon>>a).bit_count()<=2 for mon in f)
        output.append((w,G,delta,low,zero,coeffs))
    return output

if __name__=="__main__":
    import sys
    assert all(a=="--quick" for a in sys.argv[1:])
    print("integer lift valuation witnesses:",valuations(),flush=True)
    print("adaptive quadratic partitions:",adaptive_partitions(),flush=True)
    print("exact sharp physical gated families:",sharp(),flush=True)
    print("exact affine-partition minima on echo ANFs:",signed_actual("--quick" in sys.argv),flush=True)
    print("Gauss leaf Walsh parity degree: exact PASS")

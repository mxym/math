"""Exact temporal-Krylov and coloured-wire-symmetry tests on frozen circuits."""
from fractions import Fraction as F
from math import gcd
from time import perf_counter
from itertools import permutations, product
from random import Random
import sys
import numpy as np
from verify_factor_nonflat_matching_gram import matchings, phase
from verify_factor_paired_suffix_sectors import solve
from verify_factor_packed_readout import fwht_inplace
if not __debug__:raise RuntimeError("Use ordinary Python mode.")

def coprimes(bound):
    mods=[];m=1
    for x in range((1<<22)-1,1,-2):
        if gcd(x,m)==1:
            m*=x;mods.append(x)
            if m>bound:return mods,m
    raise ValueError('need larger coprime moduli')

def residues(n,k,diag,p):
    N=1<<n;left=[np.ones(N,dtype=np.int64)];right=left[:]
    for _ in range(k//2):
        v=left[-1].copy()
        for s in reversed(diag):
            fwht_inplace(v,n);v*=s;v%=p
        left.append(v)
    for _ in range((k+1)//2):
        v=right[-1].copy()
        for s in diag:
            v*=s;fwht_inplace(v,n);v%=p
        right.append(v)
    # Each residue lies in [0,p), so the dot is below 2^62.
    inv=pow(N,-1,p)
    return [(int(left[j//2]@right[(j+1)//2])%p)*inv%p for j in range(k+1)]

def moments(n,k,M):
    assert 0<n<=18 and k>=1
    mods,modulus=coprimes(1<<((3*n*k+1)//2+1));N=1<<n
    ix=np.arange(N,dtype=np.int32)
    diag=[phase(ix,g).astype(np.int8) for g in M]
    z=[0]*(k+1)
    for p in mods:
        m=modulus//p;h=(m*pow(m,-1,p))%modulus
        for j,t in enumerate(residues(n,k,diag,p)):z[j]=(z[j]+h*t)%modulus
    z=[v if 2*v<modulus else v-modulus for v in z]
    assert z[0]==1 and all(v*v<=1<<(3*n*j) for j,v in enumerate(z))
    return mods,z

def projection(n,z,p):
    # Re-scale odd orbit columns by sqrt(2), if needed.
    k=len(z)-1
    def parity(j):return (3*n*j)&1
    def gram(i,j):
        v=abs(i-j);h=(parity(i)+parity(j)-parity(v))//2
        assert h in (0,1)
        return F(z[v]<<h,1<<((3*n*v-parity(v))//2))
    G=[[gram(i,j) for j in range(p)] for i in range(p)]
    y=[gram(i,k) for i in range(p)]
    co=solve(G,[[q] for q in y])
    return 1-sum(v*x[0] for v,x in zip(y,co))/gram(k,k)

def automorphisms(n,M):
    # A colour records the bank, not just the uncoloured list of triples.
    tri=[[next(tuple(sorted(g)) for g in m if x in g) for x in range(n)] for m in M]
    def extend(p,U):
        if len(p)==n:return [tuple(p[i] for i in range(n))]
        def possible(x):
            may=U.copy()
            for g in tri:
                for z in g[x]:
                    if z in p:may.intersection_update(g[p[z]])
            return may
        ys,x=min(( (possible(x),x) for x in range(n) if x not in p ),key=lambda a:len(a[0]))
        out=[]
        for y in sorted(ys):
            p[x]=y;out.extend(extend(p,U-{y}));del p[x]
        return out
    return extend({},set(range(n)))

def show(n,d):
    k=d//3;ts=perf_counter();M=matchings(n);tstart=perf_counter()
    mods,z=moments(n,k,M);tr=perf_counter()-tstart
    e=projection(n,z,k);lower={15:F(9129,10**4),18:F(9931,10**4)}[n]
    assert e>=lower
    tm=perf_counter();au=automorphisms(n,M);ta=perf_counter()-tm
    assert au==[tuple(range(n))]
    print(n,d,'moduli',mods,'exact moment numerators',z,
          'best squared distances for successive orbit spans',[float(projection(n,z,p)) for p in range(1,k+1)],
          'all coloured wire permutations / target-fixing',len(au),sum(a[n//2]==n//2 for a in au),
          'moment/symmetry/total seconds',tr,ta,perf_counter()-ts,flush=True)

def self_test():
    # All two-bit relabelings are affine (AGL(2,2) has order 24).
    H=np.array([[(-1)**((i&j).bit_count()&1) for j in range(4)] for i in range(4)])
    mono=0
    for perm in permutations(range(4)):
        assert perm[0]^perm[1]^perm[2]^perm[3]==0
        for phaseidx in product(range(4),repeat=4):
            U=np.zeros((4,4),dtype=np.complex128)
            U[perm,np.arange(4)]=[1j**j for j in phaseidx]
            V=H@U@H
            ismono=all(np.count_nonzero(V[:,j])==1 for j in range(4))
            a,b,c,d=[(j-phaseidx[0])%4 for j in phaseidx]
            linear=(b in (0,2) and c in (0,2) and d==(b+c)%4)
            assert ismono==linear
            mono+=ismono
    assert mono==384
    rng=Random(861891)
    for n in (3,6):
        for _ in range(4):
            M=[]
            for __ in range(3):
                xs=rng.sample(range(n),n)
                M.append([tuple(xs[i:i+3]) for i in range(0,n,3)])
            B=[tuple(sorted(tuple(sorted(g)) for g in bank)) for bank in M]
            G=[p for p in permutations(range(n))
               if all(tuple(sorted(tuple(sorted(p[q] for q in b)) for b in bank))==bank for bank in B)]
            assert set(G)==set(automorphisms(n,M))
            k=3;_,z=moments(n,k,M)
            N=1<<n;V=[1]*N;ix=list(range(N))
            for j in range(1,k+1):
                for bank in M:
                    f=[(-1)**sum(all(x>>c&1 for c in g) for g in bank) for x in ix]
                    V=[sum(V[x]*f[x]*(-1)**((x&y).bit_count()&1) for x in ix) for y in ix]
                assert sum(V)%N==0 and z[j]==sum(V)//N

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--test'])
    if sys.argv[1:]:self_test()
    for n,d in ((15,16),(18,10)):show(n,d)

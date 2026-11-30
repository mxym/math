"""Exact fiber activity and coordinate-partition obstruction for alternating frames."""
from math import gcd
from fractions import Fraction as F
from time import perf_counter
from random import Random
import numpy as np
import sys
from verify_factor_nonflat_matching_gram import matchings, phase
if not __debug__:raise RuntimeError("Use ordinary Python mode.")

def grp(T,n,g):
    X=T.reshape((2,)*n);V=[]
    for i in range(8):
        a=[slice(None)]*n
        for j,w in enumerate(g):a[n-1-w]=(i>>j)&1
        V.append(X[tuple(a)])
    return V

def coprime(bound):
    p=[];m=1
    for q in range((1<<31)-1,1,-2):
        if gcd(m,q)==1:
            m*=q;p.append(q)
            if m>bound:return p
    raise ValueError('moduli exhausted')

def modular(n,M,d,p):
    X=np.arange(1<<n,dtype=np.int32)
    phases=[phase(X,b).astype(np.int8) for b in M];i4=pow(4,-1,p)
    T=np.ones(len(X),dtype=np.int64);r=[];bad=[]
    for j in range(d-1):
        if j%2==0:
            T*=phases[j%len(M)];T%=p
        else:
            for g in M[j%len(M)]:
                V=grp(T,n,g);z=V[0].copy()
                for i,u in enumerate(V[1:],1):
                    if i.bit_count()&1:z-=u
                    else:z+=u
                z%=p
                r.append(z.ravel(order='C')!=0)
                s=(z*i4)%p
                for i,u in enumerate(V):
                    if i.bit_count()&1:u+=s
                    else:u-=s
                    u%=p
            bad.append((int(np.count_nonzero(T==0)),
                        int(np.count_nonzero((T==1)|(T==p-1)))))
    return r,bad

def census(n,M,d):
    k=sum(len(M[j%len(M)]) for j in range(1,d-1,2))
    # For a signed sum after fewer than k reflections, all numerators
    # over 4^k have absolute value at most 4^k sqrt(8*2^n).
    mods=coprime(1<<(2*k+((n+4)//2)+1))
    allr=None;zeros1=None
    for q in mods:
        seen,zeros=modular(n,M,d,q)
        if allr is None:allr=seen;zeros1=zeros
        else:
            for i,x in enumerate(seen):allr[i]|=x
    assert len(allr)==k
    return mods,np.array([int(np.count_nonzero(r)) for r in allr]).reshape(-1,n//3),zeros1

def report(n,d):
    t=perf_counter();p,C,ZS=census(n,matchings(n),d);m=1<<(n-3)
    assert all(not a and not b for a,b in ZS) # certified just by modulus one
    assert (100*C[1:]>97*m).all()
    print(n,d,'exact active update counts by odd bank out of',m,C.tolist(),
          'state residue zero/unit candidates per odd bank',ZS,
          'moduli',p,'seconds',perf_counter()-t,flush=True)

def self_test():
    R=Random(98634);n=6;N=1<<n
    for _ in range(10):
        M=[]
        for j in range(3):
            z=R.sample(range(n),n);M.append([tuple(z[i:i+3]) for i in range(0,n,3)])
        A=[F(1) for i in range(N)];zs=[];d=8
        for j in range(d-1):
            if j%2==0:
                for x in range(N):
                    A[x]*=(-1)**sum(all(x>>w&1 for w in g) for g in M[j%3])
            else:
                for g in M[j%3]:
                    s=sum(1<<w for w in g);c=0
                    for x in range(N):
                        if x&s:continue
                        I=[x|sum(1<<w for i,w in enumerate(g) if y>>i&1) for y in range(8)]
                        z=sum(A[i]*(-1)**(k.bit_count()&1) for k,i in enumerate(I));c+=bool(z)
                        for k,i in enumerate(I):A[i]-=(-1)**(k.bit_count()&1)*z/4
                    zs.append(c)
        assert census(n,M,d)[1].ravel().tolist()==zs

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--test'])
    if sys.argv[1:]:self_test()
    for n,d in ((15,16),(18,10)):report(n,d)

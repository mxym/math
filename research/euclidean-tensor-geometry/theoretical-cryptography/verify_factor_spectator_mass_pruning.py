"""Adaptive, directed sector pruning before the last forward Hadamards."""
import sys
from random import Random
from fractions import Fraction as F
from statistics import median
from time import perf_counter
import numpy as np
from verify_factor_nonflat_matching_gram import matchings, phase
from verify_factor_paired_suffix_sectors import refexact
from verify_factor_packed_readout import fwht_inplace
from verify_factor_two_bank_readout_cone import gamma, bit_walsh, plan_cut, local as two_bank
from verify_factor_three_bank_readout_cone import geometry, folded_on_layout, folded_error, three_bank
if not __debug__:raise RuntimeError("Use ordinary Python mode.")

def prepared(n,M,d):
    G=geometry(n,M,d);order=G[5];s=len(G[3])
    z={x:n-1-j for j,x in enumerate(order)}
    # The plus vector and full Fourier are invariant under this wire
    # relabeling, so the reordered arrangement is used from the beginning.
    X=np.arange(1<<n,dtype=np.int32)
    bank=[phase(X,[tuple(z[x] for x in row) for row in m]) for m in M]
    A=np.ones(len(X))
    for i in range(d-4):
        A*=bank[i%len(M)]
        if i<d-5:fwht_inplace(A,n)
    return A.reshape(-1,1<<s),bank[(d-4)%len(M)].reshape(-1,1<<s),G

def eps_mass(n,d,sp):
    g=gamma((d-5)*n+sp)
    N=1<<n
    # Uniform over every chosen union of sectors, including adaptive ones.
    return g*(2+g)+gamma(2*N+2*(1<<sp)+2)*(1+g)**2

def mass_prune(A,n,d,sp,s,eps_local):
    for j in range(s,n):bit_walsh(A.reshape(-1),j)
    if sp==0:return np.arange(len(A)),0,F(0),F(1)
    mass=np.sum(A*A,axis=1)*2.0**(-n*(d-4)-sp)
    I=np.argsort(mass,kind='stable')
    sm=np.cumsum(mass[I])
    err=eps_mass(n,d,sp)
    # The numeric table may choose proposals; the actual acceptance bound
    # is exact rational arithmetic on the computed binary64 mass.
    k=int(np.searchsorted(sm,float(F(1,20)-eps_local-err),side='right'))
    while k and F(float(sm[k-1]))+err+eps_local>F(1,20):k-=1
    # For a given cardinality the sorted approximate sum is minimal,
    # and the same uniform error covers every exact sector subset.
    next_lower=F(float(sm[k]))-err if k<len(sm) else F(1)
    if k==0:return np.arange(len(A)),0,F(0),next_lower
    return np.sort(I[k:]),k,F(float(sm[k-1]))+err,next_lower

def estimate(n,M,d,omit=True):
    assert d>=5
    A,phase_at_cut,G=prepared(n,M,d)
    s=len(G[3]);sp=n-s
    C={G[-1][x] for x in (*G[1][1:],*G[2][1:])}
    nf=sum(len(set(g)&C)>=2 for g in G[6])
    eps=folded_error(n,(d-4)*n+s-4+32*nf+4)
    if omit:
        I,k,loss,next_lower=mass_prune(A,n,d,sp,s,eps)
        A=A[I]
        fwht_inplace(A,s)
        A*=phase_at_cut[I]
    else:
        fwht_inplace(A,n)
        A*=phase_at_cut
        k=0;loss=F(0);next_lower=F(1)
    beta,e=folded_on_layout(A,n,d,G)
    assert e==eps and loss+e<=F(1,20)
    return beta,loss+e,k,1<<sp,loss,next_lower

def self_test():
    rng=Random(390314);n=12;tot=0;trim=0
    for _ in range(150):
        M=[]
        for j in range(3):
            O=rng.sample(range(9),9)
            M.append([tuple(O[i:i+3]) for i in range(0,9,3)]+[(9,10,11)])
        d=rng.randrange(5,11)
        try:plan_cut(n,M,d)
        except AssertionError:continue
        a,e,k,*_=estimate(n,M,d);b,r,*_=estimate(n,M,d,False)
        c,g=three_bank(n,M,d)
        assert abs(F(b)-F(c))<=r+g
        assert abs(F(a)-F(b))<=e+r
        tot+=1;trim+=k>0
        if tot==40:break
    assert tot==40 and trim>=5
    return tot,trim

def show(x):
    a,e,k,N,w,next_lower=x
    print('loss',float(w),'drop/total',k,N,'next size loss at least',float(next_lower),'estimate',a,
          'certified bias error up',F((e*10**10).__ceil__(),10**10),flush=True)

def bench(n,d):
    Ts=[[],[],[],[]]
    for i in range(19):
        for j in [(i+k)%4 for k in range(4)]:
            t=perf_counter();M=matchings(n)
            if j==0:a,e,*z=estimate(n,M,d)
            if j==1:a,e,*z=estimate(n,M,d,False)
            if j==2:a,e=three_bank(n,M,d)
            if j==3:a,e=two_bank(n,M,d,True)
            Ts[j].append(perf_counter()-t)
            assert abs(F(a)-refexact(n))<=e
    p=estimate(n,matchings(n),d)
    assert p[2]=={15:1,18:16}[n] and p[-1]>F(1,20)
    show(p)
    print(n,d,'observed error',float(abs(F(p[0])-refexact(n))),
          'pruned compiler/rebased exact/third-old/two-bank medians ms',[1000*median(a) for a in Ts],
          'prune paired median/wins against rebased',
          1000*median(b-a for a,b in zip(Ts[0],Ts[1])),
          sum(a<b for a,b in zip(Ts[0],Ts[1])),
          'middle 11 ranges',[(round(sorted(x)[4]*1000,3),round(sorted(x)[-5]*1000,3)) for x in Ts],flush=True)

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--benchmark'])
    if sys.argv[1:]:print('small tests and strict pruning examples',self_test())
    for n,d in ((15,16),(18,10)):
        if sys.argv[1:]:bench(n,d)
        else:
            print(n,d,end=' ');show(estimate(n,matchings(n),d))

"""Mixed-X/Z computational chart for the exact three-bank readout."""
import numpy as np
from time import perf_counter
from statistics import median
from fractions import Fraction as F
from random import Random
import sys
from verify_factor_nonflat_matching_gram import matchings, phase
from verify_factor_paired_suffix_sectors import refexact
from verify_factor_packed_readout import fwht_inplace
from verify_factor_two_bank_readout_cone import plan_cut, gamma, local as two_bank
from verify_factor_three_bank_readout_cone import folded_error, three_bank
from verify_factor_spectator_mass_pruning import estimate as spectator
if not __debug__:raise RuntimeError("Use ordinary Python mode.")

AUX=5
def gates_and_placement(n,M,d):
    t,q,r=plan_cut(n,M,d);flips=[t,*q[1:],*r[1:]]
    fixed={q[0],r[0],*flips};prev=M[(d-4)%len(M)]
    rest=[q[0],r[0]]+[i for g in prev for i in g if i not in fixed]
    order=rest+flips
    z={x:n-1-j for j,x in enumerate(order)}
    mapbank=lambda B:[tuple(z[x] for x in b) for b in B]
    b=[b for b in M[(d-3)%len(M)] if set(b)&set(flips)]
    return [mapbank(B) for B in M],mapbank(b),[z[w] for w in q],[z[w] for w in r]

def reflect_wires(A,n,g,rotation=None):
    # Conjugated earlier bank: use |-> on all high axes, |1> on
    # the low five active axes. All slices for a reflection are disjoint.
    if rotation is None:rotation=lambda w:w>=AUX
    high=[w for w in g if rotation(w)]
    pins=[w for w in g if not rotation(w)]
    Z=A.reshape((2,)*n)
    V=[]
    for i in range(1<<len(high)):
        a=[slice(None)]*n
        for w in pins:a[n-1-w]=1
        for j,w in enumerate(high):a[n-1-w]=(i>>j)&1
        V.append(Z[tuple(a)])
    return reflect_views(V,len(high))

def reflect_views(V,k):
    if k==0:
        V[0]*=-1;return 0
    if k==1:
        t=V[0].copy();V[0][:]=V[1];V[1][:]=t;return 0
    r=V[0].copy()
    for j,Vj in enumerate(V[1:],1):
        if j.bit_count()&1:r-=Vj
        else:r+=Vj
    r*=2.0**(1-k)
    for j,Vj in enumerate(V):
        if j.bit_count()&1:Vj+=r
        else:Vj-=r
    return 1

def reflection_on_rows(A,L,lim,g):
    # Readout bank in the mixed layout. Its high bits are fixed sectors.
    high=sum(1<<(w-lim) for w in g if w>=lim)
    subset=[w for w in g if w<lim-1]  # four control axes rotated inside the low block
    low=sum(1<<w for w in g if w==lim-1)
    choose=np.flatnonzero((L&high)==high)
    if not len(choose):return 0
    grid=np.arange(1<<lim,dtype=np.int32)
    P=grid[(grid&(low|sum(1<<w for w in subset)))==low]
    I=[np.ix_(choose,P^sum(1<<w for j,w in enumerate(subset) if x>>j&1))
       for x in range(1<<len(subset))]
    V=[A[z] for z in I]
    nf=reflect_views(V,len(subset))
    for z,y in zip(I,V):A[z]=y
    return nf

def sq(A):
    w=A.ravel(order='K')
    return float(w@w)

def base(A,labels,g):
    t=AUX-1
    assert t in g
    high=sum(1<<(j-AUX) for j in g if j>=AUX)
    low=[j for j in g if j<t]
    sub=A[(labels&high)==high]
    raw=sq(A[:,:16])-sq(A[:,16:])
    if not len(sub):return raw
    yz=np.arange(16,dtype=np.int32)
    yz=yz[(yz&sum(1<<j for j in low))==0]
    def comp(off):
        V=sub[:,yz+off].copy()
        for i in range(1,1<<len(low)):
            a=sub[:,(yz^sum(1<<v for j,v in enumerate(low) if i>>j&1))+off]
            if i.bit_count()&1:V-=a
            else:V+=a
        return sq(V)
    return raw-2.0**(1-len(low))*(comp(0)-comp(16))

def correction(A,labels,B,q,r,n,prune):
    view=A.reshape(-1,2,16);b=view[:,0,:].copy();c=view[:,1,:]
    np.add(b,c,out=view[:,0,:]);np.subtract(b,c,out=c)
    if prune:nf=sum(reflection_on_rows(A,labels,AUX,g) for g in B)
    else:nf=sum(reflect_wires(A,n,g,lambda w:w<AUX-1) for g in B)
    C=np.arange(16,dtype=np.int32);a=0.0
    b=lambda w:((C>>w)&1)
    assert q[0]==n-1 and r[0]==n-2
    step=1<<(n-AUX-2);cuts=np.searchsorted(labels,step*np.arange(5))
    for i in (0,1):
        for j in (0,1):
            L=slice(cuts[2*i+j],cuts[2*i+j+1])
            D=C[((1^(b(q[1])&b(q[2])))==i)&((1^(b(r[1])&b(r[2])))==j)]
            p=A[L][:,D].ravel(order='K');r0=A[L][:,D+16].ravel(order='K')
            a+=2*float(p@r0)
    return a,nf

def merror(n,h):
    g=gamma(h);N=1<<n
    return g*(2+g)+gamma(4*N+12)*(1+g)**2

def run(n,M,d,prune=False):
    Ms,B,q,r=gates_and_placement(n,M,d);assert len(Ms)==3
    X=np.arange(1<<n,dtype=np.int32)
    phases=[phase(X,g) for g in Ms]
    A=np.ones(len(X))
    for j in range(d-4):
        A*=phases[j%3]
        if j<d-5:fwht_inplace(A,n)
    fwht_inplace(A,AUX)
    nf=sum(reflect_wires(A,n,g) for g in Ms[(d-4)%3])
    qpow=(d-4)*n+AUX
    A=A.reshape(-1,32);L=np.arange(len(A),dtype=np.int32)
    h=(d-5)*n+AUX+32*nf+5
    e0=folded_error(n,h+32*len(B)+16)
    # The tail correction splits the dot into four disjoint groups;
    # its shape-independent sum is covered by this added roundoff guard.
    e0+=gamma(16)*(5+5*e0)
    drop=0;loss=F(0)
    if prune:
        mass=np.sum(A*A,axis=1)*2.0**(-qpow)
        s=np.argsort(mass,kind='stable');m=np.cumsum(mass[s])
        ab=merror(n,h)
        drop=int(np.searchsorted(m,float(F(1,20)-e0-ab),side='right'))
        while drop and F(float(m[drop-1]))+e0+ab>F(1,20):drop-=1
        if drop:loss=F(float(m[drop-1]))+ab
        L=np.sort(s[drop:]);A=A[L]
    b=base(A,L,next(g for g in B if AUX-1 in g))
    c,ng=correction(A,L,B,q,r,n,prune)
    ans=(b-c)*2.0**(-qpow)
    assert e0+loss<=F(1,20)
    return ans,e0+loss,drop,1<<(n-AUX),nf,ng

def self_test():
    rng=Random(510875);n=9;ct=0
    for _ in range(300):
        M=[]
        for j in range(3):
            Z=rng.sample(range(n),n)
            M.append([tuple(Z[i:i+3]) for i in range(0,n,3)])
        d=rng.randrange(5,11)
        try:plan_cut(n,M,d)
        except AssertionError:continue
        a,e,*_=run(n,M,d);b,r,*_=run(n,M,d,True);c,g=three_bank(n,M,d)
        assert abs(F(a)-F(c))<=e+g and abs(F(b)-F(c))<=r+g
        ct+=1
        if ct==100:break
    assert ct==100

def bench(n,d):
    Ts=[[],[],[],[],[]]
    for i in range(15):
        for j in [(i+k)%5 for k in range(5)]:
            t=perf_counter();M=matchings(n)
            if j<=1:b,e,*_=run(n,M,d,j==1)
            if j==2:b,e=three_bank(n,M,d)
            if j==3:b,e,*_=spectator(n,M,d)
            if j==4:b,e=two_bank(n,M,d,True)
            Ts[j].append(perf_counter()-t)
            assert abs(F(b)-refexact(n))<=e
    M=matchings(n)
    print(n,d,'exact/pruned results',[[float(v) for v in run(n,M,d,p)] for p in (False,True)],
          'mixed exact mixed prune third old spectator old two-bank ms',
          [round(1000*median(x),3) for x in Ts],
          'timing ranges',[(round(sorted(x)[3]*1000,3),round(sorted(x)[-4]*1000,3)) for x in Ts],
          flush=True)
if __name__=='__main__':
    assert sys.argv[1:] in ([],['--benchmark'])
    if sys.argv[1:]:self_test()
    for n,d in ((15,16),(18,10)):
        if sys.argv[1:]:bench(n,d)
        else:
            a,e,*v=run(n,matchings(n),d)
            print(n,d,'bias',a,'guarantee',F((e*10**15).__ceil__(),10**15),v,flush=True)

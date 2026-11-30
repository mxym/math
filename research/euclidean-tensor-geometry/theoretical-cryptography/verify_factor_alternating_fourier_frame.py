"""Exact physical evolution with no global H in an alternating Fourier frame."""
from fractions import Fraction as F
from time import perf_counter
from statistics import median
from random import Random
import sys
import numpy as np
from verify_factor_nonflat_matching_gram import matchings, phase
from verify_factor_paired_suffix_sectors import refexact
from verify_factor_two_bank_readout_cone import baseline, gamma
from verify_factor_mixed_readout_chart import reflect_wires, run as mixed_chart
if not __debug__:raise RuntimeError("Use ordinary Python mode.")

def sq(X):
    y=X.ravel(order='K')
    return float(y@y)

def terminal(T,X,n,d,t,a,b):
    if (d-1)&1:
        # Final bias conjugated by the global Fourier frame is
        # Z_t(I-2 |- -><- -|_{ab}). Compute one Walsh coordinate.
        g=T.reshape(-1,2,1<<t)
        z=sq(g[:,0,:])-sq(g[:,1,:])
        it,ia,ib=1<<t,1<<a,1<<b
        I=X[(X&(it|ia|ib))==0]
        def h(I):return (T[I]-T[I^ia])-(T[I^ib]-T[I^ia^ib])
        z-=0.5*(sq(h(I))-sq(h(I^it)))
        return z*2.0**(-n)
    I=X[(X&(1<<t))==0]
    guard=((1<<a)|(1<<b))
    sign=np.where((I&guard)==guard,-1.,1.)
    return 2*float((T[I]*sign)@T[I^(1<<t)])*2.0**(-n)

def certificate(n,nref):
    # A reflection touches eight values, giving an L2 error bounded
    # by 32u times its input norm, as in the mixed-chart proof.
    g=gamma(32*nref+4)
    u=g*(2+g)+gamma(2*(1<<n)+2)*(1+g)**2
    return 3*u+gamma(8)*(3+3*u)

def run(n,M,d,move=False):
    assert 3<=n<=18 and 2<=d<=20 and n%3==0
    t=n//2;a,b=[j for j in next(g for g in M[(d-1)%len(M)] if t in g) if j!=t]
    X=np.arange(1<<n,dtype=np.int32);T=np.ones(len(X))
    order=list(range(n-1,-1,-1));memory={};change=0;count=0
    for j in range(d-1):
        G=M[j%len(M)]
        if j&1:
            if move:
                dest=[w for g in G for w in g]
                if dest!=order:
                    T=np.ascontiguousarray(T.reshape((2,)*n).transpose([order.index(w) for w in dest]).reshape(-1))
                    order=dest;change+=1
            z={w:n-1-k for k,w in enumerate(order)}
            for g in G:
                if n==3:
                    v=np.array([1-2*(i.bit_count()&1) for i in range(8)],dtype=np.float64)
                    T-=0.25*float(T@v)*v;count+=1
                else:count+=reflect_wires(T,n,tuple(z[w] for w in g),lambda x:True)
        else:
            key=(tuple(order),j%len(M))
            if key not in memory:
                z={w:n-1-k for k,w in enumerate(order)}
                memory[key]=phase(X,[tuple(z[w] for w in g) for g in G])
            T*=memory[key]
    z={w:n-1-k for k,w in enumerate(order)}
    assert count==((d-1)//2)*(n//3)
    return terminal(T,X,n,d,z[t],z[a],z[b]),certificate(n,count),count,change

def self_test():
    R=Random(916722)
    for sizes in (3,6,9):
        for _ in range(40):
            M=[]
            for a in range(3):
                z=R.sample(range(sizes),sizes)
                M.append([tuple(z[i:i+3]) for i in range(0,sizes,3)])
            d=R.randrange(2,20);b=baseline(sizes,M,d)
            u,e,*_=run(sizes,M,d);v,f,*_=run(sizes,M,d,True)
            assert abs(F(u)-F(v))<=e+f and abs(F(u)-F(b))<=2*e,(sizes,d,u,v,b,float(e),float(f),M)
    return 120

def bench(n,d):
    st=[[] for i in range(4)]
    for i in range(19):
        for j in [(i+k)%4 for k in range(4)]:
            t=perf_counter();M=matchings(n)
            if j<2:a,b,*_=run(n,M,d,bool(j))
            elif j==2:a,b,*_=mixed_chart(n,M,d)
            else:a=baseline(n,M,d);b=F(1,10**10)
            st[j].append(perf_counter()-t)
            assert abs(F(a)-refexact(n))<=b
    a,e,k,m=run(n,matchings(n),d,True)
    print(n,d,'bias',a,'certificate',float(e),'conjugated gates/layout changes',k,m,
          'strided/changed/mixed exact/direct median ms',[round(1000*median(s),3) for s in st],
          'middle 11 ranges',[(round(sorted(s)[4]*1000,3),round(sorted(s)[-5]*1000,3)) for s in st],flush=True)

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--benchmark'])
    if sys.argv[1:]: print('completed independent tests',self_test())
    for n,d in ((15,16),(18,10)):
        if sys.argv[1:]:bench(n,d)
        else:
            v,e,k,m=run(n,matchings(n),d,True)
            print(n,d,'bias',v,'error at most',F((e*10**15).__ceil__(),10**15),'reflections',k,flush=True)

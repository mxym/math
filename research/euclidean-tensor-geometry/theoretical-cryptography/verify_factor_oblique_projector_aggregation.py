"""Implicit signed CCZ reflection aggregation in a common product basis."""
import numpy as np
from time import perf_counter, process_time
from statistics import median
from fractions import Fraction as F
from random import Random
import sys
from verify_factor_nonflat_matching_gram import matchings,phase
from verify_factor_alternating_fourier_frame import run as fast
from verify_factor_two_bank_readout_cone import gamma
from verify_factor_paired_suffix_sectors import refexact

if not __debug__:raise RuntimeError('ordinary Python mode required')

def output_bound(n,delta):
    return delta*(2+delta)+20*gamma(2*(1<<n)+20)*(1+delta)**2

def certificate(n,G):
    cond=F(8,3)**n
    step=6*gamma(16)*cond
    w=(G+n)*step
    assert w<F(1,10000)
    return output_bound(n,w/(1-w))

def evolve(n,M,d,out=False):
    assert n%3==0 and 3<=n<=18 and 2<=d<=20 and d%2==0
    G0=M[0];order=[w for g in G0 for w in g]
    Q=np.array([6,-4,-4,2,-4,2,2,-1],dtype=np.float64)
    T=np.ones(1)
    for g in G0:T=(T[:,None]*Q[None,:]).ravel()
    for j in range(1,d-1):
        G=M[j%len(M)];dest=[w for g in G for w in g]
        if dest!=order:
            T=np.ascontiguousarray(T.reshape((2,)*n).transpose([order.index(w) for w in dest]).reshape(-1))
            order=dest
        for k in range(len(G)):
            A=T.reshape(-1,8,1<<(n-3-3*k))
            update([A[:,i,:] for i in range(8)],j&1)
    # Recover amplitudes, up to a fixed (ZX)^n frame absorbed in readout.
    for w in range(n):
        A=T.reshape(-1,2,1<<w)
        A[:,0,:]+=A[:,1,:]
    if out:return T,order
    zi={w:n-1-i for i,w in enumerate(order)}
    t=n//2;u,v=[w for w in next(g for g in M[(d-1)%len(M)] if t in g) if w!=t]
    return read_view(T,n,zi[t],zi[u],zi[v]),certificate(n,(d-2)*(n//3))

def read_view(T,n,t,u,v,oblique=True):
    group=[n-1-w for w in (t,u,v)]
    R=T.reshape((2,)*n).transpose(group+[i for i in range(n) if i not in group])
    def inner(a):
        idx=list(range(a.ndim));return float(np.einsum(a,idx,a,idx,[],optimize=False))
    b=inner(R[0])-inner(R[1])
    if oblique:
        def h(X):return (X[0,0]+X[0,1])+(X[1,0]+X[1,1])
    else:
        def h(X):return (X[0,0]-X[0,1])-(X[1,0]-X[1,1])
    v=(b-0.5*(inner(h(R[0]))-inner(h(R[1]))))/len(T)
    return -v if oblique else v

def update(A,odd):
    if odd:
        S=A[6]+A[5];S+=A[3]
        V=A[4]+A[2];V+=A[1];V*=.5;S+=V
        S+=.25*A[0]
        A[7]*=-1;A[7]-=S
    else:
        S=A[1]+A[2]
        for i in range(3,8):S+=A[i]
        S*=2
        A[0]*=-1;A[0]-=S

def tuned_orth(n,M,d):
    # Same exact product initialization, bank-contiguous odd reflector
    # kernel, and terminal view optimization as the candidate where applicable.
    order=[w for g in M[0] for w in g]
    T=np.ones(1)
    Q=np.array([1,1,1,1,1,1,1,-1],dtype=np.float64)
    for g in M[0]:T=(T[:,None]*Q[None,:]).ravel()
    X=np.arange(1<<n,dtype=np.int32);cache={};count=0
    for j in range(1,d-1):
        G=M[j%len(M)]
        if j&1:
            dest=[w for g in G for w in g]
            if dest!=order:
                T=np.ascontiguousarray(T.reshape((2,)*n).transpose([order.index(w) for w in dest]).reshape(-1))
                order=dest
            for k in range(len(G)):
                A=T.reshape(-1,8,1<<(n-3-3*k))
                V=[A[:,i,:] for i in range(8)]
                R=V[0].copy()
                for i,B in enumerate(V[1:],1):
                    if i.bit_count()&1:R-=B
                    else:R+=B
                R*=.25
                for i,B in enumerate(V):
                    if i.bit_count()&1:B+=R
                    else:B-=R
                count+=1
        else:
            key=(tuple(order),j%len(M))
            if key not in cache:
                zi={w:n-1-i for i,w in enumerate(order)}
                cache[key]=phase(X,[tuple(zi[w] for w in g) for g in G])
            T*=cache[key]
    zi={w:n-1-i for i,w in enumerate(order)}
    t=n//2;u,v=[w for w in next(g for g in M[(d-1)%len(M)] if t in g) if w!=t]
    return read_view(T,n,zi[t],zi[u],zi[v],False),output_bound(n,gamma(32*count+4))


def local_integer_test():
    B=np.array([[0,-1],[1,1]],dtype=np.int64)
    B3=np.kron(np.kron(B,B),B);I=np.eye(8,dtype=np.int64)
    D=I.copy();D[7,7]=-1
    V=I.copy();V[0]=[-1,-2,-2,-2,-2,-2,-2,-2]
    assert np.array_equal(D@B3,B3@V)
    a=np.array([(-1)**i.bit_count() for i in range(8)],dtype=np.int64)
    R=4*I-a[:,None]*a[None,:]
    W=4*I;W[7]=[-1,-2,-2,-4,-2,-4,-4,-4]
    assert np.array_equal(R@B3,B3@W)
    assert np.array_equal(B3@np.array([6,-4,-4,2,-4,2,2,-1]),D@np.ones(8,dtype=np.int64))

def integer_direct(n,M,d):
    # Independent direct evaluation in the original circuit frame. The
    # norm of the unnormalized vector is below 2^46 in these tests; exact
    # dot products use Python integers, not machine-word products.
    assert n<=9 and d<=10
    X=np.arange(1<<n,dtype=np.int32)
    A=np.ones(len(X),dtype=np.int64)
    for j in range(d):
        A*=phase(X,M[j%len(M)]).astype(np.int64)
        if j<d-1:
            for w in range(n):
                G=A.reshape(-1,2,1<<w)
                a,b=G[:,0,:].copy(),G[:,1,:].copy()
                G[:,0,:]=a+b;G[:,1,:]=a-b
    return F(sum(int(a)*int(b) for a,b in zip(A,A[X^(1<<(n//2))])),1<<(n*d))

def small():
    local_integer_test()
    R=Random(76291);s=0
    for n in (3,6,9):
        for j in range(20):
            M=[]
            for it in range(3):
                a=R.sample(range(n),n);M.append([tuple(a[i:i+3]) for i in range(0,n,3)])
            d=R.choice((2,4,6,8,10))
            a,u=evolve(n,M,d)
            b,v=tuned_orth(n,M,d)
            c=integer_direct(n,M,d)
            assert abs(F(a)-c)<=u,(n,d,a,c)
            assert abs(F(b)-c)<=v,(n,d,b,c)
            s+=1
    return s

def bench(n,d):
    wall=[[] for _ in range(3)];cpu=[[] for _ in range(3)]
    truth=refexact(n)
    for j in range(9):
        for k in [(j+i)%3 for i in range(3)]:
            w=perf_counter();c=process_time();M=matchings(n)
            a,u,*_=(fast(n,M,d,True) if k==0 else (tuned_orth(n,M,d) if k==1 else evolve(n,M,d)))
            cpu[k].append(process_time()-c);wall[k].append(perf_counter()-w)
            assert abs(F(a)-truth)<=u,(n,d,k,a,float(u))
    a,u=evolve(n,matchings(n),d)
    print(n,d,'bias',a,'cert',float(u),'order: historical orth, matched orth, oblique',flush=True)
    for name,st in [('wall',wall),('CPU',cpu)]:
        print(name,'median ms',[1000*median(s) for s in st],
              'middle 5 ranges',[(1000*sorted(s)[2],1000*sorted(s)[-3]) for s in st],
              'paired oblique / matched orth median',median(v/w for v,w in zip(st[2],st[1])),flush=True)

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--test'])
    if sys.argv[1:]:print('local integer rule and exact independent small circuits',small(),flush=True)
    for n,d in ((15,16),(18,10)):bench(n,d)


"""Optimal four quantum axes for the complete three-bank measured observable."""
from fractions import Fraction as F
from random import Random
from statistics import median
from time import perf_counter
import sys

import numpy as np
from verify_factor_nonflat_matching_gram import matchings,phase
from verify_factor_two_bank_readout_cone import plan_cut,gamma
from verify_factor_two_inverse_flag_decoder import prefix,update


def plan(n,M,d):
    t,g,h=plan_cut(n,M,d)
    Z={t,*g[1:],*h[1:]}
    relevant=[G for G in M[(d-3)%len(M)] if Z.intersection(G)]
    assert sorted(map(lambda G:len(Z.intersection(G)),relevant))==[1,2,2]
    weak=next(G for G in relevant if len(Z.intersection(G))==1)
    q,=Z.intersection(weak)
    p,r=sorted(set(weak)-{q})
    strong=[G for G in relevant if G!=weak]
    lows=tuple(w for G in strong for w in G if w in Z)
    high={t,*g,*h}.union(*relevant)-set(lows)
    H=(q,)+tuple(sorted(high-{q}))
    active=H+lows
    order=active+tuple(w for w in range(n-1,-1,-1) if w not in active)
    x=np.arange(1<<len(active),dtype=np.int32)
    b={w:(x>>(len(active)-1-i))&1 for i,w in enumerate(active)}
    b[q]=b[q]^(b[p]&b[r])
    out=b[t]^((b[g[0]]^(b[g[1]]&b[g[2]])) & (b[h[0]]^(b[h[1]]&b[h[2]])))
    ray=[]
    for G in strong:
        j,=set(G)-Z
        v,w=[a for a in G if a in Z]
        ray.append((order.index(j),order.index(v),order.index(w)))
    return order,H,active,np.where(out==0,1.,-1.),ray


def apply_chart(T,order,H,ray):
    n=len(order)
    V=T.reshape((2,)*n)
    for i in range(1,len(H)):
        z=[slice(None)]*n
        z[i]=0;a=V[tuple(z)]
        z[i]=1;b=V[tuple(z)]
        x,y=a.copy(),b.copy()
        a[:]=x+y;b[:]=x-y
    for j,u,v in ray:
        slots=[]
        for a,b in ((0,0),(0,1),(1,0),(1,1)):
            idx=[slice(None)]*n
            idx[j],idx[u],idx[v]=1,a,b
            slots.append(V[tuple(idx)])
        z=slots[0].copy()
        z-=slots[1];z-=slots[2];z+=slots[3]
        z*=.5
        slots[0][:]-=z;slots[1][:]+=z;slots[2][:]+=z;slots[3][:]-=z
    return T


def exact(n,M,d):
    order,H,active,sg,ray=plan(n,M,d)
    T,O=prefix(n,M,d)
    T=np.ascontiguousarray(T.reshape((2,)*n).transpose([O.index(w) for w in order]).reshape(-1))
    apply_chart(T,order,H,ray)
    X=T.reshape((len(sg),-1))
    b=float(sg@np.einsum('ij,ij->i',X,X))*2.0**(-n-len(H)+1)
    g=gamma(32*(((d-3)//2)*(n//3)+2)+8*len(H)+8)
    e=g*(2+g)+gamma(4*(1<<n)+32)*(1+g)**2
    return b,e,len(H),len(active)


def basis(A):
    B={}
    for v in map(int,A):
        while v:
            b=v.bit_length()-1
            if b in B:v^=B[b]
            else:B[b]=v;break
    return list(B.values())


def support_rank(n,M,d):
    t,g,h=plan_cut(n,M,d);Z=1<<(t+n)
    def C(g):
        u,v,w=g;i,j=1<<v,1<<w
        return [((1<<u)|(b<<n),c) for b,c in ((0,1),(i,1),(j,1),(i|j,-1))]
    A,B=C(g),C(h)
    R,S=np.array([(Z,4)]+[(Z^v,2*s) for v,s in A+B]+[(Z^u^v,-s*t) for u,s in A for v,t in B],
                 dtype=np.int64).T
    T=list((r,s) for r,s in zip(map(int,R),map(int,S)))
    assert len(T)==len(dict(T))==25
    for G in M[(d-3)%len(M)]:R,S=update(R,S,n,d-3,G)
    U=basis(R);mask=(1<<n)-1
    def pairing(v,w):
        return ((((v>>n)&w&mask)^((w>>n)&v&mask)).bit_count()&1)
    r=len(basis(sum(pairing(v,w)<<j for j,w in enumerate(U)) for v in U))
    assert (len(U),r)==(15,8)
    return len(T),len(R),len(U),r,len(U)-r


def controls(n,d):
    M=matchings(n);order,H,W,sg,ray=plan(n,M,d)
    N=1<<len(W);n0=len(W);X=np.arange(N,dtype=np.int64);p=65521
    bit={w:n0-1-i for i,w in enumerate(W)}
    D=[]
    for j in range(d-3,d):
        active_gates=[g for g in M[j%len(M)] if set(g).issubset(bit)]
        D.append(phase(X,[tuple(bit[w] for w in g) for g in active_gates]).astype(np.int64))
    def fw(x):
        V=x.copy()
        for k in range(n0):
            Y=V.reshape(-1,2,1<<k);a,b=Y[:,0,:].copy(),Y[:,1,:].copy()
            Y[:,0,:]=(a+b)%p;Y[:,1,:]=(a-b)%p
        return V
    sg2=np.where(X&(1<<bit[n//2]),-1,1)
    R=Random(421873+n)
    for _ in range(12):
        x=np.array([R.randint(-47,47) for y in X],dtype=np.int64)
        K=x.copy()
        for j,L in enumerate(D):
            if j%2:K=K*L%p
            else:K=fw(fw(K)*L%p)*pow(N,-1,p)%p
        direct=int((K*sg2)@K)%p
        V=apply_chart(x.astype(np.float64),W,H,ray)*4
        assert np.array_equal(V,V.astype(np.int64))
        Y=V.astype(np.int64)%p
        candidate=int(Y@(Y*sg.astype(np.int64)))%p
        assert candidate*pow(1<<(len(H)-1+4),-1,p)%p==direct
    return 12


def bench(n,d,rep=9):
    from verify_factor_alternating_fourier_frame import run as full
    from verify_factor_two_inverse_flag_decoder import run as two
    W=[[],[],[]]
    for j in range(rep):
        ans=[]
        for r in ((j+k)%3 for k in range(3)):
            s=perf_counter();M=matchings(n)
            a,e,*_=(full(n,M,d,True) if r==0 else two(n,M,d) if r==1 else exact(n,M,d))
            assert abs(a)<=1 and 0<e<F(1,10**7)
            W[r].append(1e3*(perf_counter()-s))
            ans.append((F(a), e))
        for b,f in ans:
            assert abs(b-ans[0][0])<=f+ans[0][1]
    return [round(median(s),3) for s in W]


if __name__=='__main__':
    if not __debug__ or sys.argv[1:] not in ([],['--test'],['--benchmark']):raise RuntimeError('Invalid flags.')
    for n,d in ((15,16),(18,10)):
        M=matchings(n);v,e,h,w=exact(n,M,d)
        print(n,d,'(last two support, last three support, hull dim, symplectic rank, radical dim)',
              support_rank(n,M,d),'pure',4,'central',h,'support',w,'bias',v,'error',float(e),flush=True)
        if sys.argv[1:]==['--test']:print('Independent modular suffix checks:',controls(n,d))
        if sys.argv[1:]==['--benchmark']:print('Median full/two-inverse/four-axis ms:',bench(n,d),flush=True)

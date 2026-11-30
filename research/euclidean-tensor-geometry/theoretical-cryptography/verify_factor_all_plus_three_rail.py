
"""Three-rail all-plus programmable real-H cubic compiler."""
from itertools import product
from random import Random
import sys

import numpy as np

P=65521


def rails(b):return (3*b,3*b+1,3*b+2)


def lz(a):return [(1,rails(a))]


def lcz(a,b):return [(1,(3*a,3*a+1,3*b))]


def lccz(a,b,c):return [(1,(3*a,3*b,3*c))]


def lcczx(a,b,c):
    return [(0,(u,v,w)) for u,v,w in product(rails(a),rails(b),rails(c))]


def lczx(a,b,k):
    r=lcczx(a,b,k);z=lz(k)
    return r+z+r+z


def lx(a,s,k):
    r=lczx(a,s,k);z=lz(s)
    return r+z+r+z


def lh(a,s,k):
    return lcz(a,s)+lczx(a,s,k)+lcz(a,s)


def compile_sparse(q,which,commands,t):
    loc=list(range(q));s=q;k=q+1
    h=0
    events=[]
    for l in range(q):
        if which>>l&1:events.extend(lx(l,s,k))
    for name,*v in commands:
        if name=='H':
            a,=v
            events.extend(lh(loc[a],s,k))
            s,loc[a]=loc[a],s
            h+=1
        else:
            assert name=='D' and len(set(v))==len(v)==3
            events.extend(lccz(*(loc[a] for a in v)))
    banks=[]
    j=-2
    for odd,g in events:
        j+=2
        j+=(j%2!=odd)
        while len(banks)<j:banks.append(())
        assert len(banks)==j
        banks.append((g,))
    if len(banks)%2==0:banks.append(())
    assert len(banks)%2==1
    assert len(banks)<=max(1,3*len(events)+1)
    assert all(not (a and b) for a,b in zip(banks,banks[1:]))
    return banks,loc,s,k,h%2,3*loc[t]


def had(a,w,inv):
    b=a.reshape(-1,2,1<<w)
    x,y=b[:,0,:].copy(),b[:,1,:].copy()
    b[:,0,:]=(x+y)*inv%P
    b[:,1,:]=(x-y)*inv%P


def cc(a,g,x):
    mask=sum(1<<w for w in g)
    ids=(x&mask)==mask
    a[ids]=-a[ids]%P


def rxc(a,g,x,inv):
    for w in g:had(a,w,inv)
    cc(a,g,x)
    for w in g:had(a,w,inv)


def odd_phase_checks(inv):
    # Independent use of the code in the simultaneous physical-X basis.
    q=3;n=3*q;X=np.arange(1<<n,dtype=np.int64)
    R=Random(6184)
    payload=np.array([R.randrange(P) for _ in range(1<<q)],dtype=np.int64)
    packed=[sum(7<<(3*k) for k in range(q) if (b>>k)&1) for b in range(1<<q)]
    counts=0
    rhs=[(lz(1),lambda b:bool(b&2)),
         (lcz(1,2),lambda b:b&6==6),
         (lccz(0,1,2),lambda b:b==7)]
    for gate,pred in rhs:
        T=np.zeros(len(X),dtype=np.int64);T[packed]=payload
        # X-basis words are directly diagonal in this control.
        for j,g in gate:
            assert j==1
            cc(T,g,X)
        E=np.zeros_like(T)
        E[packed]=[v*(-1 if pred(k) else 1)%P for k,v in enumerate(payload)]
        assert np.array_equal(T,E)
        counts+=1
    # Even cube macro and spectator-free CZ_X on actual physical
    # computational labels; expected phase is by independent parity.
    for events,yes in ((lcczx(0,1,2),lambda p:p==7),
                       (lczx(0,1,2),lambda p:p&3==3)):
        a=np.zeros(len(X),dtype=np.int64);a[packed]=payload
        for w in range(n):had(a,w,inv)
        B=a.copy()
        for j,g in events:
            if j:rxc(a,g,X,inv)
            else:cc(a,g,X)
        signs=np.array([(-1)**yes(sum(((int(b)>> (3*l)&7).bit_count()&1)<<l
                                    for l in range(q))) for b in X], dtype=np.int64)
        assert np.array_equal(a, B*signs%P)
        counts+=1
    return counts


def physical_check(inv,rounds=12):
    R=Random(11012233);maxactive=0;maxbanks=0
    for sample in range(rounds):
        q=2+int(sample%2==0);t=R.randrange(q)
        which=R.randrange(1<<q) if sample%3==0 else 0
        ops=[('H',R.randrange(q))]
        if q==3:ops.append(('D',*R.sample(range(q),3)))
        if sample%3==1:ops.extend([('H',R.randrange(q)),('H',R.randrange(q))])
        banks,order,s,k,odd,out=compile_sparse(q,which,ops,t)
        n=3*(q+2);N=1<<n
        Y=np.full(N,pow(inv,n,P),dtype=np.int64);X=np.arange(N,dtype=np.int64)
        maxactive=max(maxactive,sum(bool(b) for b in banks))
        maxbanks=max(maxbanks,len(banks))
        for j,G in enumerate(banks):
            for g in G:
                if j%2:rxc(Y,g,X,inv)
                else:cc(Y,g,X)
        # Actual physical X measurement after the moving-frame circuit.
        K=Y.copy();had(K,out,inv)
        bias_prob=int(K[(X>>out)&1==1]@K[(X>>out)&1==1])%P
        for w in range(n):had(Y,w,inv)
        A=np.zeros(1<<q,dtype=np.int64);A[which]=1;C=np.arange(len(A))
        for g,*w in ops:
            if g=='H':had(A,w[0],inv)
            else:cc(A,w,C)
        ref=int(A[(C>>t)&1==1]@A[(C>>t)&1==1])%P
        assert ref==bias_prob
        # Independent full state condition even when data were in
        # superposition and entangled; the spectator flag is reset.
        expect=np.zeros_like(Y)
        for b,a in enumerate(A):
            x=sum(7<<(3*w) for i,w in enumerate(order) if b>>i&1)
            if odd:
                expect[x]=a*inv%P
                expect[x|(7<<(3*s))]=a*inv%P
            else:expect[x]=a
        assert np.array_equal(Y,expect)
    return rounds,maxactive,maxbanks


if __name__=="__main__":
    if not __debug__ or sys.argv[1:]:raise RuntimeError('Run without flags.')
    inv=next(v for v in range(1,P) if 2*v*v%P==1)
    assert (2*inv*inv)%P==1
    print('Native logical gates and pure-Z and mixed-axis phase macros:',odd_phase_checks(inv),flush=True)
    print('Full physical modular-state and probability checks (count,max active,max banks):',
          physical_check(inv),flush=True)

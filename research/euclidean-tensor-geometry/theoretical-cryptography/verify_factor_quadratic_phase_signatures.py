
"""Exact fixed-input Pauli readout with a quadratic phase signature basis."""
from fractions import Fraction as F
from random import Random
import sys

import numpy as np


def flip(P,mask):
    if mask in P:P.remove(mask)
    else:P.add(mask)


def trans(P,delta):
    T=set()
    for a in P:
        g=a&delta;v=g
        while True:
            flip(T,a^v)
            if not v:break
            v=(v-1)&g
    return T


def bits(x):
    while x:
        a=x&-x;yield a.bit_length()-1;x^=a


def gauss(P,s):
    P=set(P);z=0
    assert all(a.bit_count()<=2 for a in P)
    while True:
        c=next((a for a in P if a.bit_count()==2),None)
        if c is None:break
        a=c&-c;b=c^a
        U=[];V=[];W=set()
        for q in P:
            if q==c:continue
            if q&a:U.append(q^a)
            elif q&b:V.append(q^b)
            else:W.add(q)
        for u in U:
            for v in V:flip(W,u|v)
        P=W;z+=1
    if any(P):return 0
    return (-1 if 0 in P else 1)*(1<<(s-z))


def compile_phases(St,k):
    # Exact GF(2) rank of all nonconstant conditional exterior polynomials.
    N=1<<k
    S=[{g for g in P if g& (N-1)} for P in St]
    labels=sorted({q>>k for P in S for q in P if q>>k})
    ij={q:i for i,q in enumerate(labels)}
    assert all(a.bit_count()<=2 for a in labels)
    B={};basis=[];C=set();control=[]
    for P,M in zip(St,S):
        C^={g>>k for g in P if not g&(N-1)}
        Q=[]
        for a in range(N):
            x=0;s=0
            for g in M:
                b=g&(N-1)
                if a&b!=b:continue
                if g>>k:x^=1<<ij[g>>k]
                else:s^=1
            key=0
            while x:
                j=x.bit_length()-1
                if j not in B:
                    i=len(basis);B[j]=(x,i)
                    basis.append({labels[v] for v in bits(x)})
                    key^=1<<i
                    break
                q,i=B[j];x^=q;key^=1<<i
            Q.append((s,key))
        control.append(Q)
    return basis,control,C


def R4(k=3):
    w=np.array([(-1)**x.bit_count() for x in range(1<<k)],dtype=object)
    return 4*np.eye(len(w),dtype=object)-w[:,None]*w[None,:]


def compiled(St,s,aa,az,ba,bz):
    k=3;N=1<<k
    assert not ((aa&ba).bit_count()+(az&bz).bit_count())&1
    Q,controls,C=compile_phases(St,k);r=len(Q)
    R=R4(k);X=np.arange(1<<r,dtype=np.int64)
    A=np.zeros((N,1<<r),dtype=object);A[:,0]=1
    for J in controls:
        for a,(c,t) in enumerate(J):
            A[a]=(-1)**c*A[a,X^t]
        A=R@A
    delta=C^trans(C,az)
    delta^={1<<i for i in bits(bz)}
    assert all(x.bit_count()<=2 for x in delta)
    D=[set()]
    for p in Q:D.extend([z^p for z in D])
    W=[trans(v,az) for v in D]
    B=0;terms=0
    for i in range(1<<r):
        for j in range(1<<r):
            con=sum((-1)**(ba&a).bit_count()*A[a,i]*A[a^aa,j] for a in range(N))
            if con:
                B+=con*gauss(delta^D[i]^W[j],s);terms+=1
    return F(B,1<<(s+k+4*len(St))),r,terms


def independent(St,s,aa,az,ba,bz):
    k=3;N=1<<(s+k);X=np.arange(N,dtype=np.int64)
    A=np.ones(N,dtype=object);U=R4(k)
    order=np.array([(a|(z<<k))for a in range(1<<k)for z in range(1<<s)],dtype=np.int64)
    for P in St:
        for g in P:A[(X&g)==g]*=-1
        A[order]=(U@A[order].reshape(1<<k,-1)).reshape(-1)
    b=ba|(bz<<k);a=aa|(az<<k)
    sg=np.array([(-1)**(b&int(x)).bit_count() for x in X],dtype=np.int64)
    return F(int((sg*A)@A[X^a]),1<<(s+k+4*len(St)))


def sample(s,d,R):
    # Recurrent, genuinely quadratic static forms; a z0-dependent form
    # makes the static-X output see coherent transformations.
    P=[{3},{5},{6}]
    for Q in P:
        while len(Q)<min(26,s*(s-1)//12+1):
            i,j=R.sample(range(1,s),2);Q.add((1<<i)|(1<<j))
    St=[]
    for j in range(d):
        S={(7<<(3))} if j==d-1 else set()
        for i in range(12):
            g=sum(1<<w for w in R.sample(range(1,s),3));flip(S,g<<3)
        for t,Q in enumerate(P):
            w=(t+j)%3
            S^={(1<<w)|(v<<3) for v in Q}
        if j%2:S^={7}
        St.append(S)
    return St


def verify():
    R=Random(901183)
    for _ in range(30):
        s=4+R.randrange(5)
        St=sample(s,2+R.randrange(4),R)
        aa=R.randrange(8);az=R.randrange(1<<s)
        ba=R.randrange(8);bz=R.randrange(1<<s)
        if ((aa&ba).bit_count()+(az&bz).bit_count())&1:ba=bz=0
        a,r,c=compiled(St,s,aa,az,ba,bz)
        assert r==3 and a==independent(St,s,aa,az,ba,bz)
    s=96;d=18;St=sample(s,d,R)
    v,r,t=compiled(St,s,0,1,0,0)
    assert r==3 and abs(v)<=1
    return (30,3+s,d,sum(len(q) for q in St),r,t,v)


if __name__=="__main__":
    if not __debug__ or sys.argv[1:]:raise RuntimeError("No flags.")
    print('Exact small controls; large n/banks/cubics/r/live Gauss/bias:',verify())

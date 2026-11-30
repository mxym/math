"""Broadcast signed/support buckets and same-machine exact-structure references."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

from verify_factor_support_normalized_buckets import estimate
from verify_factor_constrained_signed_scaling import family,iso_coordinate
from verify_factor_regular_echo_stress import path_echo,exact_radical
from verify_factor_signed_role_contraction import make_system
from random import Random
from time import monotonic
from itertools import combinations

def choose_factors(n,U,t,trials=24):
    N,H,P=path_echo(n,U+[('P',t)]+list(reversed(U)))
    k,Q,e,rad=exact_radical(N,P)
    exp=e+N-H//2
    g=Random(15300+n);seen=set();candidates=[]
    for j in range(trials):
        v=list(range(k));g.shuffle(v)
        S=iso_coordinate(Q,k,v)
        if tuple(S) in seen:continue
        seen.add(tuple(S))
        X,C,R=make_system(k,Q,S)
        w,work,p=estimate(X,C,R)
        candidates.append(((w,work,tuple(S)),X,C,R,p))
    z,X,C,R,p=min(candidates,key=lambda x:x[0])
    return (N,H,len(P),k,exp,len(z[2]),z[0],z[1],len(X),max(map(len,C),default=0)),X,C,R,p,exp

def lightcone(U,t):
    live={t};kept=[]
    for g in reversed(U):
        L=set(g[1:])
        if L&live:
            kept.append(g)
            live.update(L)
    return list(reversed(kept)),live

def pauli_cone(U,t):
    x=0;z=1<<t;kept=[]
    for g in reversed(U):
        mask=sum(1<<i for i in g[1:])
        if g[0]=='H':
            if (x|z)&mask:
                y=(x^z)&mask
                x^=y;z^=y
                kept.append(g)
        elif g[0]=='T':
            hit=x&mask
            if hit:
                z |= mask^hit if hit.bit_count()==1 else mask
                kept.append(g)
        else:
            assert g[0]=='P'
            if x&mask:kept.append(g)
    return list(reversed(kept)),x|z

import numpy as np
import math
from fractions import Fraction as F
from verify_factor_constrained_signed_scaling import family
from verify_factor_regular_echo_stress import exact_circuit
from time import monotonic

def scalar_norm(h):
    a=1.0 if h%2==0 else float.fromhex('0x1.6a09e667f3bcdp-1')
    return math.ldexp(a,-(h//2))

def reference_float(n,U,t):
    assert U[-1]==('H',t)
    U=U[:-1]
    lead=0
    while lead<len(U) and U[lead][0]=='H':lead+=1
    if lead==n and len({i for h,i in U[:lead]})==n:
        V=np.full(1<<n,scalar_norm(n),dtype=np.float64);now=lead
    else:
        V=np.zeros(1<<n,dtype=np.float64);V[0]=1;now=0
    tensor=V.reshape((2,)*n)
    for k in range(now,len(U)):
        gate=U[k]
        if gate[0]=='H':
            p=gate[1];s=1<<p
            a=V.reshape((-1,2,s))
            l=a[:,0,:].copy()
            np.add(l,a[:,1,:],out=a[:,0,:])
            np.subtract(l,a[:,1,:],out=a[:,1,:])
            if k+1==len(U) or U[k+1][0]!='H':
                count=1
                j=k-1
                while j>=now and U[j][0]=='H':j-=1;count+=1
                V*=scalar_norm(count)
        else:
            ix=[slice(None)]*n
            for p in gate[1:]:ix[n-1-p]=1
            B=tensor[tuple(ix)]
            np.negative(B,out=B)
    s=1<<t;A=V.reshape((-1,2,s))
    z=2*float(np.sum(A[:,0,:]*A[:,1,:],dtype=np.float64))
    err=F((1<<n)+8*len(U)+32,1<<45)
    assert z==z and abs(z)<=1+float(err)
    return F.from_float(z),err

import numpy as np
from fractions import Fraction as F
from math import prod
from verify_factor_fixed_affine_guard_search import ix,out

def initial_factor(scope,fn):
    shape=(2,)*len(scope)
    a=np.empty(shape,dtype=np.int64)
    for b in np.ndindex(shape):
        u=sum(c<<i for c,i in zip(b,scope))
        a[b]=fn(u)
    return a

def plan_scopes(V,P,C,seq):
    S=[];A=[];live=[]
    for q in sorted(P):
        F0=tuple(ix(q))
        S.append((F0,(),None));A.append((1-2*initial_factor(F0,lambda x,q=q:int(x&q==q)),True))
        live.append(len(S)-1)
    for row in C:
        F0=tuple(sorted(set(i for x in row for i in ix(x))))
        S.append((F0,(),None));A.append((initial_factor(F0,lambda x,row=row:1-out(row,x)),False))
        live.append(len(S)-1)
    n0=len(S)
    for v in seq:
        J=[j for j in live if v in S[j][0]]
        U=tuple(sorted(set(i for j in J for i in S[j][0])-{v}))
        live=[k for k in live if k not in J]+[len(S)]
        S.append((U,tuple(J),v))
    assert all(not S[i][0] for i in live)
    return S,A,n0,live

def layer_view(arr,C,v,S,b):
    i=C.index(v)
    raw=arr[tuple(b if x==i else slice(None) for x in range(len(C)))]
    shape=tuple(2 if x in C else 1 for x in S)
    return np.asarray(raw).reshape(shape)

def support_products(U,sc,j,r,dtype):
    S,J,b=sc[j]
    t=np.ones((2,)*len(S),dtype=dtype)
    for i in J:
        a=layer_view(U[i],sc[i][0],b,S,r)
        np.multiply(t,a,out=t)
    return t

def vector_round(V,C,P,seq,e,eps,limit=40):
    if len(V)>512:raise ValueError('binary64 count exponent budget exceeded')
    S,A,n0,live=plan_scopes(V,P,C,seq)
    assert all(len(J)<=1<<20 for R,J,v in S)
    U=[np.ones(a.shape,dtype=np.int64) if isphase else a for a,isphase in A]
    cap=[int(u.max()) for u in U];widen=0;wide=0;work=0;un=0;sn=0
    for j,(R,J,v) in enumerate(S[n0:],n0):
        dtype=np.int64 if 2*prod(max(1,cap[i]) for i in J)<1<<63 and all(U[i].dtype==np.int64 for i in J) else object
        widen+=dtype is object
        a=support_products(U,S,j,0,dtype);b=support_products(U,S,j,1,dtype)
        np.add(a,b,out=a)
        U.append(a);cap.append(int(a.max()))
        wide=max(wide,len(R));work+=int(a.size);un+=int(np.count_nonzero(a))
    cnt=prod(int(U[j].item()) for j in live)
    if cnt==0:return F(0),F(0),(0,0,0,wide,work,widen,un,sn)
    vol=F(2)**(e-len(V))*cnt
    # Coarse uniform deterministic bound includes local float64 evaluation.
    numeric=[F(len(J)+8,1<<48) for R,J,v in S[n0:]]
    b=0;eta=vol*sum(numeric)
    if eta>=eps:raise RuntimeError("conservative roundoff budget exceeds target")
    while vol*F(2)**(-b-1)*len(seq)+eta>eps:b+=1
    if b>limit:raise RuntimeError("dyadic grid exceeds exact integer-float code budget")
    ratio=[np.asarray(a,dtype=np.float64) for a,_ in A]
    for j,(R,J,v) in enumerate(S[n0:],n0):
        dtype=np.int64 if 2*prod(max(1,cap[i]) for i in J)<1<<63 and all(U[i].dtype==np.int64 for i in J) else object
        z=U[j];den=np.asarray(z,dtype=np.float64)
        z0=np.zeros(z.shape,dtype=np.float64)
        for val in (0,1):
            ar=support_products(U,S,j,val,dtype)
            n0f=np.asarray(ar,dtype=np.float64)
            norm=np.zeros(z.shape,dtype=np.float64)
            np.divide(n0f,den,where=den>0,out=norm)
            for i in J:
                x=layer_view(ratio[i],S[i][0],v,R,val)
                np.multiply(norm,x,out=norm)
            np.add(z0,norm,out=z0)
        np.clip(z0,-1.0,1.0,out=z0)
        np.ldexp(z0,b,out=z0)
        np.rint(z0,out=z0)
        np.ldexp(z0,-b,out=z0)
        ratio.append(z0);sn+=int(np.count_nonzero(z0))
        for i in J:
            ratio[i]=None;U[i]=None
    val=vol*prod(F.from_float(float(ratio[j].item())) for j in live)
    err=vol*F(2)**(-b-1)*len(seq)+eta
    assert err<=eps
    return val,err,(b,vol,cnt,wide,work,widen,un,sn)

def vector_tests():
    rng=Random(417);u=0
    for rep in range(108):
        n=1+rep%9;V=list(range(n))
        P={a for a in range(1<<n) if a.bit_count()<=3 and rng.randrange(17)==0}
        C=[{a for a in range(1<<n) if a.bit_count()<=2 and rng.randrange(16)==0}
           for _ in range(rep%4)]
        order=V.copy();rng.shuffle(order)
        e=rep%5
        B,E,T=vector_round(V,C,P,order,e,F(1,20))
        exact=F(2)**(e-n)*sum((1-2*out(P,a)) for a in range(1<<n) if not any(out(q,a) for q in C))
        assert abs(B-exact)<=E<=F(1,20)
        u+=bool(B!=exact)
    return u

from math import isqrt

def prime_iterator():
    p=32767
    while p>20000:
        if all(p%j for j in range(3,isqrt(p)+1,2)):
            yield p
        p-=2

def tensor_residue(S,A,n0,live,p):
    V=[a%p for a,_ in A]
    for j,(R,C,v) in enumerate(S[n0:],n0):
        ans=np.zeros((2,)*len(R),dtype=np.int64)
        for k in (0,1):
            g=np.ones(ans.shape,dtype=np.int64)
            for i in C:
                a=layer_view(V[i],S[i][0],v,R,k)
                np.multiply(g,a,out=g)
                np.remainder(g,p,out=g)
            np.add(ans,g,out=ans)
        np.remainder(ans,p,out=ans)
        V.append(ans)
        for i in C:V[i]=None
    return prod(int(V[i].item()) for i in live)%p

def tensor_baseline(n,G,t,maxwidth=24,maxlane=20000000):
    U=G+[('P',t)]+list(reversed(G))
    N,H,P=path_echo(n,U)
    assert H%2==0
    w,slots,seq=estimate(list(range(N)),[],P)
    if w>maxwidth or slots>maxlane:return None,(N,H//2,w,slots,0)
    S,A,n0,live=plan_scopes(list(range(N)),P,[],seq)
    value=0;mod=1;count=0
    for p in prime_iterator():
        a=tensor_residue(S,A,n0,live,p)
        value+=((a-value)*pow(mod,-1,p)%p)*mod
        mod*=p;count+=1
        if mod>(1<<(H//2+1)):break
    assert mod>1<<(H//2+1)
    if 2*value>mod:value-=mod
    assert abs(value)<=1<<(H//2)
    return F(value,1<<(H//2)),(N,H//2,w,slots,count)

EXPECTED={
 18:((200,218,245,94,38,33,15,259311,61,5),(90,21),
      63192,F(26563,131072),F(39,1000),(120,69,19,1668139,5)),
 21:((233,254,285,121,50,42,23,25783911,79,5),(116,28),
      1070608,None,F(39,1000),(155,88,29,1655018875,0)),
 24:((266,290,325,120,48,41,17,678943,79,6),(118,28),
      258541,F(3572201,16777216),F(34,1000),(156,90,21,17388491,7)),
 27:((299,326,365,139,56,49,20,3380063,90,5),(134,32),
      679883,None,F(43,1000),(177,102,31,4364208891,0)),
}
if __name__=="__main__":
    import sys
    assert all(a in ("--extended","--quick","--repeat24") for a in sys.argv[1:])
    assert vector_tests()==23
    print("108 exact small-network numerical certificates; NumPy",np.__version__,flush=True)
    ns=(6,9) if "--quick" in sys.argv else (6,9,12,15,18,21,24)
    if "--extended" in sys.argv:ns+=(27,)
    if "--repeat24" in sys.argv:ns+=(24,24)
    for n in ns:
        M,t,U=family(n)
        start=monotonic();G,mask=pauli_cone(U,t);pruned=monotonic()
        X,V,C,R,seq,e=choose_factors(n,U,t)
        comp=monotonic();y,z,stat=vector_round(V,C,R,seq,e,F(1,20));done=monotonic()
        a,d=reference_float(n,G,t);ref=monotonic()
        assert abs(y-a)<=z+d and z<=F(1,20)
        b,aux=tensor_baseline(n,G,t);end=monotonic()
        Q=(len(G),sum(g[0]=='T' for g in G))
        if b is not None:
            assert abs(y-b)<=z and abs(a-b)<=d
        if n<=15:
            assert b==exact_circuit(n,U,t)
        if n in EXPECTED:
            fx,hard,nz,exact,cmax,ta=EXPECTED[n]
            assert X==fx and Q==hard and z<=cmax
            assert stat[-1]==nz and (b,aux)==(exact,ta)
        print("echo",n,"counts",X,"hard total,CCZ",Q,"signed nonzero",stat[-1],"estimate",y,
              "physical certificate",z,"FP reference enclosure",(a,d),
              "exact tensor",b,"tensor work",aux,"seconds hard cone, preparation, signed, vector, tensor",
              tuple(round(q-p,6) for p,q in zip((start,pruned,comp,done,ref),
                                               (pruned,comp,done,ref,end))),flush=True)
    print("vectorized certified physical scaling: exact certificate PASS")

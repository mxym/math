"""Depth profile separating structural caps and exact-grid precision limits."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

import numpy as np
from math import prod
from fractions import Fraction as F
from time import monotonic
from verify_factor_vectorized_six_layer_scaling import (
    plan_scopes, layer_view, support_products, choose_factors, reference_float, vector_round, family
)
from verify_factor_output_weighted_messages import nearest

def big_grid(V,C,P,order,e,eps):
    S,A,n0,live=plan_scopes(V,P,C,order)
    U=[np.ones(a.shape,dtype=np.int64) if isphase else a for a,isphase in A]
    caps=[int(v.max()) for v in U];object_steps=0;Uslots=0
    for j,(R,J,v) in enumerate(S[n0:],n0):
        more=2*prod(max(1,caps[i]) for i in J)
        ty=np.int64 if more<1<<63 and all(U[i].dtype==np.int64 for i in J) else object
        object_steps+=ty is object
        z=support_products(U,S,j,0,ty)
        np.add(z,support_products(U,S,j,1,ty),out=z)
        U.append(z);caps.append(int(z.max()));Uslots+=int(z.size)
    Z=prod(int(U[i].item()) for i in live)
    if not Z:return F(0),F(0),(0,0,0,Uslots,0,object_steps)
    vol=F(2)**(e-len(V))*Z
    b=0
    while vol*len(order)*F(2)**(-b-1)>eps:b+=1
    N=[np.asarray(a.astype(object)*(1<<b),dtype=object) for a,p in A]
    rnd=np.frompyfunc(nearest,2,1)
    nonzero=0
    for j,(R,J,v) in enumerate(S[n0:],n0):
        if J:
            p=support_products(N,S,j,0,object)
            np.add(p,support_products(N,S,j,1,object),out=p)
            den=U[j].astype(object)*(1<<(b*(len(J)-1)))
            Q=np.asarray(rnd(p,den),dtype=object)
            np.multiply(Q,U[j],out=Q)
        else:Q=np.asarray(U[j].astype(object)*(1<<b),dtype=object)
        nonzero+=int(np.count_nonzero(Q))
        N.append(Q)
        for i in J:N[i]=None;U[i]=None
    value=F(2)**(e-len(V))*prod(F(int(N[i].item()),1<<b) for i in live)
    err=vol*len(order)*F(2)**(-b-1)
    return value,err,(b,vol,vol.numerator.bit_length()-vol.denominator.bit_length(),
                      Uslots,nonzero,object_steps)

def deep_family(n,depth,t=None):
    M,wire,_=family(n)
    if t is None:t=wire
    U=[('H',i) for i in range(n)]
    for j in range(depth):
        U.extend(('T',*v) for v in M[j%3])
        if j+1<depth:U.extend(('H',i) for i in range(n))
    U.append(('H',t))
    return t,U

from verify_factor_vectorized_six_layer_scaling import pauli_cone, tensor_baseline
from verify_factor_fixed_affine_guard_search import out
from random import Random

def small_mp():
    rng=Random(420);r=0
    for j in range(90):
        n=1+j%7
        P={x for x in range(1<<n) if x.bit_count()<=3 and rng.randrange(13)==0}
        C=[{x for x in range(1<<n) if x.bit_count()<=2 and rng.randrange(11)==0} for _ in range(j%4)]
        order=list(range(n));rng.shuffle(order)
        e=j%5
        a,b,M=big_grid(list(range(n)),C,P,order,e,F(1,20))
        exact=F(2)**(e-n)*sum(1-2*out(P,x) for x in range(1<<n) if not any(out(q,x) for q in C))
        assert abs(a-exact)<=b<=F(1,20)
        r+=bool(a!=exact)
    return r

WIDTH={
 (9,6):10,(9,8):10,(9,10):10,(9,12):10,(9,16):10,
 (12,6):15,(12,8):15,(12,10):14,(12,12):16,(12,16):14,
 (15,6):16,(15,8):19,(15,10):19,(15,12):20,(15,16):18,
 (18,6):15,(18,8):21,(18,10):25,(18,12):24,(18,16):25,
}
BIG={(9,16):(47,35),(12,12):(42,31),(12,16):(58,46),(15,12):(47,35),(15,16):(70,57)}
CAP={(18,10),(18,12),(18,16)}

def check_cell(n,d,tn=False):
    t,U=deep_family(n,d)
    t0=monotonic()
    X,V,C,R,order,e=choose_factors(n,U,t)
    t1=monotonic()
    w,entries=X[6:8];assert w==WIDTH[n,d]
    a=b=None
    Q=(0,None,None)
    if w>23 or entries>30000000:
        phase="scope cap"
        assert (n,d) in CAP
    else:
        try:
            a,b,I=vector_round(V,C,R,order,e,F(1,20))
            Q=(I[0],I[1].numerator.bit_length()-I[1].denominator.bit_length(),I[-1])
            phase="binary64"
            assert (n,d) not in BIG
        except (ValueError,RuntimeError) as err:
            a,b,I=big_grid(V,C,R,order,e,F(1,20))
            Q=(I[0],I[2],I[4])
            phase="mp grid after "+str(err)
            assert Q[:2]==BIG[n,d]
    t2=monotonic()
    G,mask=pauli_cone(U,t)
    u,v=reference_float(n,G,t)
    t3=monotonic()
    gap=None
    if a is not None:
        gap=abs(a-u)+v
        assert b<=F(1,20) and abs(a-u)<=b+v
    elif (n,d) not in CAP:assert False
    print("depth",n,d,"structure",X,"status",phase,"grid bits,unsigned log floor,nonzero signed",Q,
          "hard gates",len(G),"estimate",a,"strict certificate",float(b) if b is not None else None,
          "observed error upper",float(gap) if gap is not None else None,
          "seconds plan,cert solve,hard vector",tuple(round(c-p,5) for c,p in ((t1,t0),(t2,t1),(t3,t2))),flush=True)
    if tn and (n,d) in {(9,16),(12,16),(15,12),(18,10)}:
        x,c=tensor_baseline(n,G,t)
        if x is not None:
            assert abs(x-u)<=v
            if a is not None:assert abs(x-a)<=b
        print("exact greedy tensor comparison",n,d,x,c,round(monotonic()-t3,5),flush=True)
    return a,b,Q

if __name__=="__main__":
    import sys
    assert all(a in ("--quick","--tensor") for a in sys.argv[1:])
    assert small_mp()==14
    print("90 exact multiprecision factor tests, changes 14",flush=True)
    N=(9,) if "--quick" in sys.argv else (9,12,15,18)
    for n in N:
        for d in (6,8,10,12,16):check_cell(n,d,"--tensor" in sys.argv)
    print("depth profile: physical certificates PASS",flush=True)

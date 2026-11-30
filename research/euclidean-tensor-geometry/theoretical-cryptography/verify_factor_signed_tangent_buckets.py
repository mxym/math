"""First-order signed residual correction with exact incomparable-pair certificates."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from math import prod
from random import Random
from time import monotonic
from verify_factor_support_normalized_buckets import planner, alt_prep, support_round, DD
from verify_factor_output_weighted_messages import nearest
from verify_factor_constrained_signed_scaling import family
from verify_factor_regular_echo_stress import exact_circuit
from verify_factor_fixed_affine_guard_search import out, ix

def pairs_acc(C,A,E):
    total=err=0
    for i in C:
        err+=E[i]+total*A[i]
        total+=A[i]
    return total,err

def count_pairs(D,n0,live):
    A=[0]*n0;E=[0]*n0
    for S,C,*_ in D[n0:]:
        n,u=pairs_acc(C,A,E)
        A.append(1+n);E.append(u)
    return pairs_acc(live,A,E)

def coarse_b(vol,K,eps):
    b=0
    while vol*K*F(2)**(-2*b-2)>eps:b+=1
    return b

def value_at(children,projections,k,side,S,L,LF,dmax):
    idx=[arr[k]^(mask if side else 0) for arr,mask in projections]
    v=[S[i][h] for i,h in zip(children,idx)]
    if not any(LF[i] for i in children):return prod(v),0
    pref=[1]
    for x in v:pref.append(pref[-1]*x)
    suf=1;der=0
    for j in range(len(children)-1,-1,-1):
        i=children[j];a,exp=L[i]
        if LF[i]:
            der+=(a[idx[j]]*pref[j]*suf)<<(dmax-exp)
        suf*=v[j]
    return pref[-1],der

def tangent_dense(V,C,P,seq,e,eps,force=None):
    D,n0,live,Z=planner(V,C,P,seq)
    if not Z:return (F(0),F(0),F(0),F(0),(0,)*9)
    fac=F(2)**(e-len(V));vol=fac*Z
    n,K=count_pairs(D,n0,live)
    b=coarse_b(vol,K,eps) if force is None else force
    unit=1<<b
    S=[tuple(v*unit for v in leaf[4]) for leaf in D[:n0]]
    L=[(tuple(0 for v in a),0) for a in S]
    LF=[False]*n0;A=[F(0)]*n0;E=[F(0)]*n0
    ternary=0;nonzero_tables=0;resid_cells=0;tan_cells=0;maxshift=0
    for scope,children,v,U,_,M in D[n0:]:
        w=len(children)
        if w:
            dmax=max((L[j][1] for j in children if LF[j]),default=0)
            wr=b*w;wd=dmax+b*(w-1)
            d0=max(wr,wd)
            q0=[0]*len(U);l0=[0]*len(U);du=0;dv=1
            for k,u in enumerate(U):
                if not u:continue
                s,z=value_at(children,M,k,0,S,L,LF,dmax)
                t,w0=value_at(children,M,k,1,S,L,LF,dmax)
                raw=s+t
                unsigned=u<<(wr-b)
                a=nearest(raw,unsigned)
                assert abs(a)<=unit
                q=u*a;q0[k]=q
                err=(q<<(wr-b))-raw
                if err:
                    resid_cells+=1
                    if abs(err)*dv>du*u:du=abs(err);dv=u
                z0=((z+w0)<<(d0-wd))-(err<<(d0-wr))
                l0[k]=z0
                tan_cells+=bool(z0)
            dd=F(du,dv*(1<<wr));assert dd<=F(2)**(-b-1)
            nz=any(l0)
            if nz:
                nonzero_tables+=1
                g=0
                for a in l0:g|=abs(a)
                pow2=min(d0,(g&-g).bit_length()-1)
                if pow2:l0=[a>>pow2 for a in l0];d0-=pow2
            else:d0=0
        else:
            q0=[u*unit for u in U];l0=[0]*len(U);dd=F(0);d0=0;nz=False
        maxshift=max(maxshift,d0);ternary+=bool(dd)
        a,y=pairs_acc(children,A,E);A.append(a+dd);E.append(y)
        S.append(tuple(q0));L.append((tuple(l0),d0));LF.append(nz)
    a,y=pairs_acc(live,A,E)
    Sroot=prod(F(S[j][0],unit) for j in live)
    Lroot=sum(F(L[i][0][0],1<<L[i][1])*prod(F(S[j][0],unit) for j in live if j!=i)
              for i in live)
    return fac*Sroot,fac*(Sroot+Lroot),vol*a,vol*y,(
        b,n,K,ternary,nonzero_tables,resid_cells,tan_cells,maxshift,sum(len(x[3]) for x in D[n0:]))

def test_tangent():
    g=Random(416);nr=0;exact_after=0
    for j in range(140):
        n=1+j%7
        P={a for a in range(1<<n) if a.bit_count()<=3 and g.randrange(11)==0}
        C=[{a for a in range(1<<n) if a.bit_count()<=3 and g.randrange(13)==0}
           for _ in range(j%4)]
        o=list(range(n));g.shuffle(o)
        e=j%5
        raw,val,old,new,T=tangent_dense(list(range(n)),C,P,o,e,F(1,20),j%4)
        expect=F(2)**(e-n)*sum(1-2*out(P,a) for a in range(1<<n) if not any(out(c,a) for c in C))
        assert abs(raw-expect)<=old and abs(val-expect)<=new
        nr+=bool(raw-expect)
        exact_after+=raw!=expect and val==expect
    return nr,exact_after

def positive_at(children,M,k,side,D,P,Q,flags):
    if not any(flags[i] for i in children):return (0,0)
    a0=1;a1=a2=0
    for i,(arr,flip) in zip(children,M):
        t=arr[k]^(flip if side else 0)
        u=D[i][3][t]
        if not u:return 0,0  # positive coefficients also vanish off support.
        p,q=P[i][t],Q[i][t]
        a2=a2*u+a1*p+a0*q
        a1=a1*u+a0*p
        a0*=u
    return a1,a2

def tangent_weighted(V,C,P,seq,e,eps,force=None):
    D,n0,live,Z=planner(V,C,P,seq)
    if not Z:return (F(0),)*6+((0,)*10,)
    fac=F(2)**(e-len(V));vol=fac*Z
    n,K=count_pairs(D,n0,live)
    b=coarse_b(vol,K,eps) if force is None else force
    unit=1<<b
    top=b*max((len(x[1]) for x in D[n0:]),default=0)
    S=[tuple(v*unit for v in leaf[4]) for leaf in D[:n0]]
    L=[(tuple(0 for v in a),0) for a in S]
    LF=[False]*n0;A=[F(0)]*n0;E=[F(0)]*n0
    P=[(0,)*len(a) for a in S];Q=list(P);flags=[False]*n0
    ternary=0;nonzero_tables=0;resid_cells=0;tan_cells=0;maxshift=0
    for scope,children,v,U,_,M in D[n0:]:
        w=len(children)
        held1=[0]*len(U);held2=[0]*len(U)
        if w:
            dmax=max((L[j][1] for j in children if LF[j]),default=0)
            wr=b*w;wd=dmax+b*(w-1)
            d0=max(wr,wd)
            q0=[0]*len(U);l0=[0]*len(U);du=0;dv=1
            for k,u in enumerate(U):
                if not u:continue
                s,z=value_at(children,M,k,0,S,L,LF,dmax)
                t,w0=value_at(children,M,k,1,S,L,LF,dmax)
                raw=s+t
                unsigned=u<<(wr-b)
                a=nearest(raw,unsigned)
                assert abs(a)<=unit
                q=u*a;q0[k]=q
                err=(q<<(wr-b))-raw
                if err:
                    resid_cells+=1
                    if abs(err)*dv>du*u:du=abs(err);dv=u
                z0=((z+w0)<<(d0-wd))-(err<<(d0-wr))
                l0[k]=z0
                a1,a2=positive_at(children,M,k,0,D,P,Q,flags)
                b1,b2=positive_at(children,M,k,1,D,P,Q,flags)
                held1[k]=a1+b1+(abs(err)<<(top-wr))
                held2[k]=a2+b2
                tan_cells+=bool(z0)
            dd=F(du,dv*(1<<wr));assert dd<=F(2)**(-b-1)
            nz=any(l0)
            if nz:
                nonzero_tables+=1
                g=0
                for a in l0:g|=abs(a)
                pow2=min(d0,(g&-g).bit_length()-1)
                if pow2:l0=[a>>pow2 for a in l0];d0-=pow2
            else:d0=0
        else:
            q0=[u*unit for u in U];l0=[0]*len(U);dd=F(0);d0=0;nz=False
        maxshift=max(maxshift,d0);ternary+=bool(dd)
        a,y=pairs_acc(children,A,E);A.append(a+dd);E.append(y)
        S.append(tuple(q0));L.append((tuple(l0),d0));LF.append(nz)
        P.append(tuple(held1));Q.append(tuple(held2));flags.append(any(held1))
    a,y=pairs_acc(live,A,E)
    W0,W1,W2=1,0,0
    for i in live:
        u,p,q=D[i][3][0],P[i][0],Q[i][0]
        W2=W2*u+W1*p+W0*q;W1=W1*u+W0*p;W0*=u
    v1=fac*F(W1,1<<top);v2=fac*F(W2,1<<(2*top))
    assert W0==Z and v1<=vol*a and v2<=vol*y
    Sroot=prod(F(S[j][0],unit) for j in live)
    Lroot=sum(F(L[i][0][0],1<<L[i][1])*prod(F(S[j][0],unit) for j in live if j!=i)
              for i in live)
    return fac*Sroot,fac*(Sroot+Lroot),vol*a,vol*y,v1,v2,(
        b,n,K,ternary,nonzero_tables,resid_cells,tan_cells,maxshift,sum(len(x[3]) for x in D[n0:]),top)

def tests_weighted():
    rng=Random(42310);N=0;nontriv=0
    for j in range(140):
        n=2+j%7
        P={a for a in range(1<<n) if a.bit_count()<=3 and rng.randrange(13)==0}
        C=[{a for a in range(1<<n) if a.bit_count()<=3 and rng.randrange(16)==0}
           for _ in range(j%4)]
        o=list(range(n));rng.shuffle(o)
        e=j%5
        exact=F(2)**(e-n)*sum(1-2*out(P,t) for t in range(1<<n) if not any(out(c,t) for c in C))
        a,b,c,d,g,h,T=tangent_weighted(list(range(n)),C,P,o,e,F(1,20),j%4)
        assert abs(a-exact)<=g<=c and abs(b-exact)<=h<=d
        x=tangent_dense(list(range(n)),C,P,o,e,F(1,20),j%4)
        assert (a,b,c,d)==x[:4]
        N+=bool(h<d);nontriv+=bool(b-exact)
    # Three independent nonlinear signs ensure incomparable nonzero local errors.
    for k in range(2,5):
        n=3*k;P={7<<(3*j) for j in range(k)}
        a,b,c,d,g,h,_=tangent_weighted(list(range(n)),[],P,list(range(n)),0,F(1,20),0)
        true=F(3,4)**k
        assert abs(a-true)<=g and 0<abs(b-true)<=h<=d
        nontriv+=1
    return N,nontriv

EXPECTED={
    6:(7,3,F(425,8192),1855,F(25,512),F(13,1000)),
    9:(9,5,F(13536533,33554432),11663,F(3309,8192),F(31,1000)),
   12:(9,7,F(34096760829,137438953472),215103,F(16259,65536),F(36,10000)),
   15:(10,6,F(872684768109,4398046511104),378631,F(6509,32768),F(211,10000)),
}
if __name__=="__main__":
    import sys
    assert all(a=="--quick" for a in sys.argv[1:])
    assert test_tangent()==(59,59)
    assert tests_weighted()==(2,4)
    print("283 exact signed systems including incomparable residuals: PASS",flush=True)
    for n in ((6,9) if "--quick" in sys.argv else (6,9,12,15)):
        _,_,_,_,B,_=EXPECTED[n]
        M,t,U=family(n)
        start=monotonic()
        a,v,s,V,C,R,seq,e,b,w,piv=alt_prep(n,M,t)
        planned=monotonic()
        base=support_round(V,C,R,seq,e,F(1,20))
        ordinary=monotonic()
        A=tangent_dense(V,C,R,seq,e,F(1,20))
        unif=monotonic()
        attempts=[]
        for q in range(max(0,A[4][0]-4),A[4][0]+1,2):
            T=tangent_weighted(V,C,R,seq,e,F(1,20),q)
            attempts.append((q,T[5]))
            if T[5]<=F(1,20):break
        weighed=monotonic()
        assert B==exact_circuit(n,U,t)
        assert abs(base[0]-B)<=base[1]<=F(1,20)
        assert abs(A[0]-B)<=A[2] and abs(A[1]-B)<=A[3]<=F(1,20)
        assert abs(T[0]-B)<=T[4]<=T[2] and abs(T[1]-B)<=T[5]<=min(T[3],F(1,20))
        assert (A[4][0],T[6][0],T[1],T[6][8],B,T[5]<=EXPECTED[n][-1])==EXPECTED[n][:-1]+(True,)
        print("echo",n,"baseline finite bits/estimate",base[2][0],base[0],
              "coarse uniform",A[:4],A[4],"weighted",T[0],T[1],T[4],T[5],T[6],
              "actual uniform/weighted",abs(A[1]-B),abs(T[1]-B),"attempts",attempts,
              "times plan/baseline/uniform/weighted",
              tuple(round(x,5) for x in (planned-start,ordinary-planned,unif-ordinary,weighed-unif)),flush=True)
    print("tangent-supported physical approximation: exact PASS")

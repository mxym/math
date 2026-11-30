"""Dual trial corrections through signed local transfer, with a small heap."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

from fractions import Fraction as F
from time import monotonic
from verify_factor_observable_residual_stream import (
    packet, insert, turn, gram_fast, dot_fast, pauli_effect, deep_family, system, moment, rz, exact_from_zero
)
from verify_factor_observable_residual_interval import omp_fast, operator_action, gram_choose

def paired_value(n,P,e,h,G,A):
    T=operator_action(P,A,n)
    den=1<<(h+e)
    p=F(dot_fast(G,T,n),den)
    q=F(dot_fast(A,T,n),den)
    return p,q,len(T)

def cut_state(n,d,K,index=1):
    t,U=deep_family(n,d)
    D,s=packet([(1<<i,0) for i in range(n)],set(),n)
    R={D:F(s)};h=0;N=-1;spent=F(0)
    for j,g in enumerate(U):
        R=turn(R,g,n);h+=g[0]=="H"
        if len(R)<=K:continue
        Q,p,_,_=omp_fast(list(R),list(R.values()),n,h,K,F(0),True)
        if not p:R=Q;continue
        P,e=pauli_effect(U[j+1:],n,t,5000);assert P is not None
        N+=1
        if N==index:return j,n,t,U,R,Q,h,P,e,p,spent
        if len(P)>25:spent+=p
        R=Q

def trial_find(n,G,Q,h,P,e,rank=32,top=8,reg=F(0)):
    # No significance is assigned to this approximate operator by the proof.
    T=monotonic()
    C=dict(sorted(P.items(),key=lambda kv:(-abs(kv[1]),kv[0]))[:top])
    U=operator_action(C,G,n)
    X=list(Q);B=[[F(gram_fast(j,k,n),1<<h) for k in X] for j in X]
    b=[F(dot_fast({k:F(1)},U,n),1<<(h+e)) for k in X]
    R=gram_choose(B,b,min(rank,len(X)))
    x=[X[k] for k in R]
    D=[b[k] for k in R]
    A=[[B[j][k] for k in R] for j in R]
    H=[[F(0)]*len(R) for j in R]
    for j,k in enumerate(x):
        M=operator_action(C,{k:F(1)},n)
        for i,l in enumerate(x[:j+1]):
            H[j][i]=H[i][j]=F(dot_fast({l:F(1)},M,n),1<<(h+e))
    rays=[]
    for s in (1,-1):
        rate=reg
        for _ in range(20):
            S=[[(1+rate)*w+s*z for w,z in zip(r,v)] for r,v in zip(A,H)]
            try:
                u=system(S,[s*z for z in D])
            except StopIteration:
                rate=rate*2 if rate else F(1,64)
                continue
            break
        else:raise RuntimeError("trial solve")
        rays.append({q:w for q,w in zip(x,u) if w})
    return rays,(len(R),round(monotonic()-T,4))

def moment_trial_bounds(n,G,h,P,e,rays,p):
    lows=[];stats=[]
    for s,A in zip((1,-1),rays):
        c,m,z=paired_value(n,P,e,h,G,A)
        g=F(dot_fast(G,A,n),1<<h)
        a=F(dot_fast(A,A,n),1<<h)
        v=max(F(0),2*(g+s*c)-a-s*m)
        lows.append(v);stats.append(z)
    L=-p+lows[0];U=p-lows[1]
    assert L<=U
    return (L,U),(sum(stats),tuple(float(w) for w in lows))
    

from verify_factor_pauli_boundary_transfer import (
    ix, EndCache, KernelMerge, bare_characteristic, bool_network
)

from heapq import heappush, heapreplace
from verify_factor_output_specific_soft_exit import TABLE

def top_ccz(O,n,g,cap):
    mask=sum(1<<i for i in g)
    if not any(x&mask for x in O):return O,None
    glob=[sum(1<<(n+g[j]) for j in ix(i)) for i in range(8)]
    def loc(x,d):return sum(1<<j for j in range(3) if x>>(g[j]+d)&1)
    H=[];subset=set()
    for x in O:
        a,b=loc(x,0),loc(x,n)
        for u,c in TABLE[a,b]:
            y=x^glob[u]
            if y in subset:continue
            # Self-adjoint CCZ conjugation has a symmetric real Pauli transfer.
            z=sum(s*O.get(y^glob[v],0) for v,s in TABLE[a,b^u])
            if not z:continue
            v=(abs(z),-y,y,z)
            if len(H)<cap:
                heappush(H,v);subset.add(y)
            elif v[:2]>H[0][:2]:
                old=heapreplace(H,v)
                subset.remove(old[2]);subset.add(y)
    return {k:v for _,_,k,v in sorted(H,reverse=True)},len(H)

def clipped_memory(U,n,t,cap):
    P={1<<(n+t):1};e=0
    for op,*g in U[::-1]:
        if op=="H":
            q=1<<g[0];v=q<<n;S={}
            for k,c in P.items():
                a,b=bool(k&q),bool(k&v)
                S[k^(q|v) if a!=b else k]=-c if a and b else c
            P=S
        elif op=="P":
            q=1<<g[0];P={k:(-v if k&q else v) for k,v in P.items()}
        else:
            assert op=="T"
            P,d=top_ccz(P,n,g,cap)
            e+=(d is not None)
        assert len(P)<=cap
    return P,e

def trial_checked_by_transfer(n,U,t,R,Q,G,h,ctx,p,K=32):
    A,ae=clipped_memory(U,n,t,K)
    rays,sc=trial_find(n,G,Q,h,A,ae,K,K,F(1,32))
    lows=[]
    for g,s in zip(rays,(1,-1)):
        c=ctx.moment(G,g,n,h);m=ctx.moment(g,g,n,h)
        v=F(dot_fast(G,g,n),1<<h)
        u=F(dot_fast(g,g,n),1<<h)
        lows.append(max(F(0),2*(v+s*c)-u-s*m))
    L=-p+lows[0];S=p-lows[1]
    return (L+S)/2,(S-L)/2

class MomentEnd(EndCache):
    def __init__(self,net,cap=20):
        super().__init__(net,cap);self.pairs={}
    def moment(self,L,R,n,h):
        X=F(0)
        for g,v in L.items():
            for q,w in R.items():
                k=(g,q)
                if k not in self.pairs:
                    self.pairs[k]=self.effect(bare_characteristic(g,q,n))
                    self.pairs[q,g]=self.pairs[k]
                X+=v*w*self.pairs[k]
        return X/(1<<h)

def transfer_stream(n,d,K,eps=F(1,20)):
    t,U=deep_family(n,d)
    A,s=packet([(1<<i,0) for i in range(n)],set(),n)
    R={A:F(s)};h=0;rows=[];spent=F(0);cor=F(0);peak=1
    st=monotonic()
    for j,g in enumerate(U):
        R=turn(R,g,n);h+=g[0]=="H"
        peak=max(peak,len(R))
        if len(R)<=K:continue
        Ta=monotonic()
        Q,p,_,k=omp_fast(list(R),list(R.values()),n,h,K,F(0),True)
        Tb=monotonic()
        if not p:
            rows.append((j,len(R),len(Q),"zero",0,round(Tb-Ta,3)));R=Q
            continue
        G=dict(R);H=dict(R)
        for x,w in Q.items():insert(G,x,-w);insert(H,x,w)
        W=U[j+1:];N=bool_network(W,n,t)
        ctx=MomentEnd(N,18)
        if ctx.e<=4:
            c=ctx.moment(G,H,n,h);err=F(0);tag="full"
        elif spent+p<=eps:
            c=2*ctx.moment(G,Q,n,h);err=p;tag="cross"
        else:
            m,err=trial_checked_by_transfer(n,W,t,R,Q,G,h,ctx,p)
            if spent+err>eps:return None,None,rows,peak,monotonic()-st
            c=m+2*ctx.moment(G,Q,n,h)
            tag="trials"
        Tc=monotonic()
        cor+=c;spent+=err
        row=(j,len(R),len(Q),tag,float(err),ctx.m,ctx.peak,ctx.count,len(ctx.cache),ctx.slots,round(Tb-Ta,3),round(Tc-Tb,3))
        print("transfer cut",row,flush=True)
        rows.append(row);R=Q
    return cor+rz(R,n,t,h),spent,rows,peak,monotonic()-st


from verify_factor_output_specific_soft_exit import expand

def trunc_pauli(U,n,t,cap):
    P={1<<(n+t):1};e=0;peak=1
    for op,*g in U[::-1]:
        if op=="H":
            q=1<<g[0];v=q<<n;T={}
            for k,w in P.items():
                x=bool(k&q);z=bool(k&v)
                T[k^(q|v) if x!=z else k]=-w if x and z else w
            P=T
        elif op=="P":
            q=1<<g[0];P={k:(-v if k&q else v) for k,v in P.items()}
        else:
            assert op=="T"
            X=expand(P,n,g,4*cap)
            assert X is not False
            if X is not None:
                peak=max(peak,len(X));e+=1
                P=dict(sorted(X.items(),key=lambda kv:(-abs(kv[1]),kv[0]))[:cap])
    return P,e,peak

def trial_rounded_merge():
    j,n,t,U,R,Q,h,P,e,p,spent=cut_state(9,6,96)
    G=dict(R)
    for x,w in Q.items():insert(G,x,-w)
    D,fe=clipped_memory(U[j+1:],n,t,32)
    X,S=trial_find(n,G,Q,h,D,fe,32,32,F(1,32))
    T=monotonic();M=KernelMerge(bool_network(U[j+1:],n,t))
    C=[]
    for w in X:C+=[M.add_moment(G,w,n,h),M.add_moment(w,w,n,h)]
    S0=monotonic()
    y,E,counts=M.evaluate(C,F(1,6000))
    S1=monotonic()
    for k,w in enumerate(X):
        u,v,_=paired_value(n,P,e,h,G,w)
        assert abs(y[2*k]-u)<=E[2*k] and abs(y[2*k+1]-v)<=E[2*k+1]
    L=[]
    for i,(sg,w) in enumerate(zip((1,-1),X)):
        a,b=y[2*i:2*i+2]
        c,d=E[2*i:2*i+2]
        x=F(dot_fast(G,w,n),1<<h);g=F(dot_fast(w,w,n),1<<h)
        L.append(max(F(0),2*(x+sg*a)-g-sg*b-(2*c+d)))
    cert=spent+p-sum(L)/2
    print("merged terminal kernels",len(M.bound),sum(map(len,C)),counts, "four errors",list(map(float,E)),"cert",float(cert),
      "aggregation and evaluation s",round(S0-T,4),round(S1-S0,4),"width slots",M.width,M.slots,flush=True)
    assert cert<=F(1,20)


if __name__=="__main__":
    from sys import argv
    assert all(x in ("--controls","--quick") for x in argv[1:])
    n,d,K=9,6,96
    t,U=deep_family(n,d)
    if "--controls" in argv:
        for g in (8,24,32,64):
            P,e=clipped_memory(U[47:],n,t,g)
            A,d0,pk=trunc_pauli(U[47:],n,t,g)
            assert P==A and e==d0
        trial_rounded_merge()
    if "--quick" not in argv:
        a,e,rows,p,st=transfer_stream(n,d,K)
        assert a is not None and p==169 and len(rows)==10
        Tr=monotonic();z=exact_from_zero(n,U,t);dt=monotonic()-Tr
        assert z==F(3309,8192) and abs(z-a)<=e and F(48,1000)<e<F(49,1000)
        assert max(r[6] for r in rows if len(r)>7)==6
        assert sum(r[3]=="trials" for r in rows)==1
        print("transfer stream completed, midpoint",float(a),"strict",float(e),"actual",float(abs(a-z)),
          "peak",p,"seconds",round(st,4),"reference seconds",round(dt,5),flush=True)
    print("dual trial transfer: PASS",flush=True)

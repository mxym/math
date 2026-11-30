#!/usr/bin/env python3
"""Exact regression for crossed block overlaps with continuous phases."""
from fractions import Fraction as F
from itertools import product,combinations
from random import Random
from verify_factor_cubic_frames import ga,gc,gp,gs,gn,sm,pr,sign
from verify_factor_rare_signed_phases import subsets,comps,N,disjoint_neighborhoods
from verify_factor_continuous_local_phases import gm,inv

if not __debug__:
    raise RuntimeError("Run without -O.")

def tp(U,S,x):
    z=F(1)
    for j,k in zip(S,x):z*=U[j][k]
    return z

def uv(h):
    t=F(1,1<<h)
    return (1-t*t)/(1+t*t),2*t/(1+t*t)

def normsq(A): return sum(x*x for x in A.values())

def fp(S,q):return tuple(S),{z:q(z) for z in product(range(2),repeat=len(S))}

def val(Fw,x):return pr(T[tuple(x[i] for i in S)] for S,T in Fw)

def draw(n,case):
    r=Random(367+n+case)
    PL=[tuple(range(i,min(i+2,n))) for i in range(0,n,2)]
    PR=[(0,)]+[tuple(range(i,min(i+2,n))) for i in range(1,n,2)]
    P=PL+PR
    bad={0} if case%4==1 else set()
    U=[(F(1),F(0)) if i==2 else uv(36) if i%3==0 else (F(3,5),F(4,5)) for i in range(n)]
    T=[];V=[];R=[];coef=[];actual=[]
    Eactive=[]
    aa,dd=uv(200);eta=F(1,1<<198)
    for j,S in enumerate(P):
        p={x:tp(U,S,x) for x in product(range(2),repeat=len(S))}
        use=2 in S or (j%4==2 and case%3==2)
        al=aa if use else F(1)
        E={z:F(0) for z in p}
        if use:
            e=2 if 2 in S else next(i for i in S if U[i][1])
            UU=list(U);UU[e]=(-U[e][1],U[e][0])
            E={x:dd/al*tp(UU,S,x) for x in p}
            if j not in bad:Eactive.append(j)
        m={x:al*(p[x]+E[x]) for x in p}
        if j in bad:
            m={x:F(all(x)) for x in p}
        assert normsq(m)==1 and min(m.values())>=0
        assert normsq(E)<=eta*eta
        T.append(p);R.append(E);coef.append(al);actual.append(m)
    weak=uv(145)
    strong=(F(3,5),F(4,5))
    factors=[
        fp((1,2,3),lambda z:strong if z==(1,1,1) else (1,0)),
        fp((3,4,5),lambda z:weak if z==(1,1,1) else (1,0)),
        fp((4,5),lambda z:weak if z==(1,1) else (1,0)),
    ]
    if case%4==3:factors+=[fp((1,3),lambda z:strong if z==(1,1) else (1,0))]
    single=[[(1,0),r.choice([(1,0),(0,1),(F(3,5),F(4,5))])] for i in range(n)]
    return P,bad,U,T,R,coef,actual,Eactive,factors,single,eta

def check(n,case):
    PP,bad,U,PV,EE,aa,M,EA,Fx,Sn,eta=draw(n,case)
    b1=max(map(len,PP))
    G=[set() for _ in U]
    for S in PP+[S for S,A in Fx]:
        for i in S:G[i]|=set(S)-{i}
    D=max(map(len,G));f=max(D+1,3);r0=F(1,1<<50)
    delta=F(1,1<<55);u=max(r0,delta)
    lam=r0/2;L=2**(D+3+3)
    hu=[{x for x,z in enumerate(v) if z*z>=lam} for v in U]
    ru=[set((0,1))-Z for Z in hu]
    assert min(map(len,hu))>=1
    assert all(sum(U[i][x]**2 for x in R)<=r0 for i,R in enumerate(ru))
    assert eta<=u**(b1+1)
    aa_ind=[0 if i in H else min(H) for i,H in enumerate(hu)]
    for S,A in Fx:
        assert all(z==(1,0) for x,z in A.items() if any(v==aa_ind[i] for i,v in zip(S,x)))
    strong={};weak={}
    for S,A in Fx:
        X=frozenset(S)
        if max(gn(gm(A[z],(1,0))) for z in product(*(sorted(hu[i]) for i in S))) >= (delta/L**len(S))**2:
            strong[X]=A
        else:weak[X]=A
    H=set().union(*strong)
    a=[sm(gs(Sn[i][x],U[i][x]**2) for x in hu[i]) for i in range(n)]
    Cmarks=H|set().union(*(PP[j] for j in bad))|{i for i in range(n) if gn(a[i])<F(1,4)}
    full=(0,0)
    pos=F(0);normal_rare=C()
    for x in product((0,1),repeat=n):
        m=F(1)
        for Sp,Mat in zip(PP,M):m*=Mat[tuple(x[i] for i in Sp)]
        phase=gp(val(Fx,x),pr(Sn[i][x[i]] for i in range(n)))
        y=gs(phase,m)
        full=ga(full,y);pos+=m
        if x[2]==1:normal_rare=ga(normal_rare,y)
    assert gn(full)<=pos*pos<=1
    rslot={i:i for i in range(n) if i not in Cmarks and ru[i]}
    bslots=[U for U in weak]
    fslot={B:n+i for i,B in enumerate(bslots)}
    off=n+len(bslots)
    Pslot={j:j+off for j in EA}
    Bslot={j:j+off for j in bad}
    Fp={i:N(G,{i}) for i in set(Cmarks)|set(rslot)}
    Fp.update({i:B for B,i in fslot.items()})
    Fp.update({p:set(PP[j]) for j,p in list(Pslot.items())+list(Bslot.items())})
    J=set(Cmarks)|set(Bslot.values())
    V=set(Fp)-J
    GG={i:{j for j,F2 in Fp.items() if j!=i and F1&F2} for i,F1 in Fp.items()}
    deltaA=max(2,max(map(len,GG.values()),default=0))
    c0=(deltaA+2)**2;s=2**f*u
    assert s<=F(1,100*c0)
    glob=gs(pr(a[i] for i in range(n) if i not in Cmarks),prod_raw(aa[j] for j in range(len(PP)) if j not in bad))
    def local(X,mk):
        Cc=sorted(set().union(*(Fp[i] for i in X|mk)))
        DS=set(Cc);weights=pr(a[i] for i in DS if i not in Cmarks)
        Smarks=Cmarks&DS if mk else set()
        if not mk: assert not DS&Cmarks
        pairs=[]
        for j,P0 in enumerate(PP):
            IS=tuple(i for i in P0 if i in DS)
            if not IS:continue
            if Bslot.get(j) in mk:
                assert set(P0)<=DS
                pairs.append((P0,M[j]))
            elif Pslot.get(j) in X:
                assert set(P0)<=DS
                pairs.append((P0,EE[j]))
            else:
                pairs.append((IS,{x:tp(U,IS,x) for x in product((0,1),repeat=len(IS))}))
        Z=[(S,A) for S,A in Fx if set(S)<=DS]
        Zsum=(0,0)
        options=[(0,1) if i in Smarks else ru[i] if i in X else hu[i] for i in Cc]
        for xs in product(*options):
            x=dict(zip(Cc,xs));coeff=F(1)
            for S,Mat in pairs:coeff*=Mat[tuple(x[i] for i in S)]
            if coeff==0:continue
            unit=pr(Sn[i][x[i]] for i in Cc)
            for S,Tab in Z:
                X0=frozenset(S);z=Tab[tuple(x[i] for i in S)]
                if X0 in strong:
                    unit=gp(unit,z);continue
                yes=fslot[X0] in X
                rare=any(x[j] in ru[j] for j in S)
                if yes and rare:unit=(0,0);break
                if yes:unit=gp(unit,gm(z,(1,0)))
                elif rare:unit=gp(unit,z)
            Zsum=ga(Zsum,gs(unit,coeff))
        return gp(Zsum,inv(weights))
    w0={}
    unexpected_seen=False
    def w(C):
        nonlocal unexpected_seen
        C=frozenset(C)
        if C not in w0:
            w0[C]=local(C,set())
            assert gn(w0[C])<=s**(2*len(C))
            if 2 in C and all(Pslot.get(j) in C for j,P0 in enumerate(PP) if 2 in P0) and gn(w0[C]):
                unexpected_seen=True
        return w0[C]
    cache={}
    def Z(W):
        W=frozenset(W)
        if W not in cache:cache[W]=sm(pr(w(C) for C in comps(X,GG)) for X in subsets(W))
        return cache[W]
    tab={}
    for Q in subsets(V):
        if any(not Z0&J for Z0 in comps(Q|J,GG)):continue
        W=V-N(GG,Q|J)
        z=gp(glob,Z(W))
        assert gn(z)<=1
        e=local(Q,J)
        assert gn(e)<=2**(2*f*len(J))*s**(2*len(Q))
        if 2 in Q and all(Pslot.get(j) in Q for j,P0 in enumerate(PP) if 2 in P0) and gn(e):
            unexpected_seen=True
        tab[len(Q)]=ga(tab.get(len(Q),(0,0)),gp(z,e))
    assert sm(tab.values())==full
    marker_overhead=2**(f*len(J))*c0**len(J)
    u1=F(marker_overhead)*(c0*s)**2/(1-c0*s)
    assert gn(sm(v for k,v in tab.items() if k>1))<=u1*u1
    if not bad:assert gn(normal_rare)>0
    return len(J),len(w0),len(tab),int(unexpected_seen),int(full[1]!=0)

def prod_raw(L):
    a=F(1)
    for x in L:a*=x
    return a
def C():return (0,0)

def main():
    a=[check(6,j) for j in range(8)]
    ret=list(map(sum,zip(*a)))
    assert ret[3]>=2
    assert min(ret)>0
    print("PASS 8 normalized hybrid overlaps; markers, pure activities, orders, opened zero-vacuum cells, nonreal:",ret)

if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Exact checks of two types of activity in continuous signed phase contractions."""
from fractions import Fraction as F
from itertools import combinations,product
from random import Random
from verify_factor_cubic_frames import ga,gc,gp,gs,gn,sm,pr,sign
from verify_factor_rare_signed_phases import subsets,comps,N,disjoint_neighborhoods,log_p,one_table

if not __debug__:
    raise RuntimeError("Run without -O.")

def unit(k):
    q=F(1,1<<k)
    return (1-q*q)/(1+q*q),2*q/(1+q*q)
def gm(a,b): return ga(a,gs(b,-1))
def inv(a): return gs(gc(a),F(1,gn(a)))
def val(T,z):
    return pr(v[tuple(z[i] for i in S)] for S,v in T)

def anchor(Fx,b,K):
    out={}
    for S,A in Fx:
        for U0 in subsets(S):
            U=tuple(sorted(U0))
            T=out.setdefault(U,{})
            for y in product(*(range(K[i]) for i in U)):
                x=dict(zip(U,y))
                z=pr(A[tuple(x[j] if j in W else b[j] for j in S)]
                        if (len(U)-len(W))%2==0 else
                     gc(A[tuple(x[j] if j in W else b[j] for j in S)])
                     for W in subsets(U))
                T[y]=gp(T.get(y,(1,0)),z)
    return [(U,Z) for U,Z in out.items() if any(y!=(1,0) for y in Z.values())]

def fill(S,f):
    return tuple(S),{x:f(x) for x in product(range(3),repeat=len(S))}

def chk(T,Zraw):
    n=len(T)
    G=[set() for _ in T]
    for U,z in Zraw:
        for i in U:G[i]|=set(U)-{i}
    D=max(map(len,G))
    K=list(map(len,T))
    lam,delta=F(1,1<<45),F(1,1<<36)
    r0=max(K)*lam
    L=2**(D+3+3)
    H=[{x for x,v in enumerate(a) if gn(v)>=lam*lam} for a in T]
    R=[{x for x,v in enumerate(a) if 0<gn(v)<lam*lam} for a in T]
    b=[min(S) for S in H]
    Z=anchor(Zraw,b,K);constant=dict(Z).get((),{():(1,0)})[()]
    for U,Zs in Z:
        assert all(gn(z)==1 for z in Zs.values())
        assert all(z==(1,0) for x,z in Zs.items() if any(u==b[i] for i,u in zip(U,x)))
    strong={}
    weak={}
    Zmulti=[]
    for U,z in Z:
        if len(U)<2:continue
        Zmulti.append((U,z))
        if max(gn(gm(z[x],(1,0))) for x in product(*(sorted(H[i]) for i in U))) >= (delta/L**len(U))**2:
            strong[frozenset(U)]=z
        else:weak[frozenset(U)]=z
    maximal=[U for U in strong if not any(U<V for V in strong)]
    J0=set().union(*maximal)
    alg=[A[:] for A in T]
    for U,z in Z:
        if len(U)==1:
            i=U[0]
            alg[i]=[gp(v,z[(x,)]) for x,v in enumerate(alg[i])]
    direct=(0,0)
    cnt=0
    for z in product(*(range(k) for k in K)):
        u=val(Zraw,z)
        assert u==val(Z,z)
        direct=ga(direct,gp(val(Zmulti,z),pr(alg[i][v] for i,v in enumerate(z))))
        cnt+=1
    sel=disjoint_neighborhoods(G,maximal)
    c=(delta/L**3)**2*(lam/4)**3/F(16)
    assert gn(direct)<=(1-c/2)**(2*len(sel))
    a=[sm(alg[i][x] for x in H[i]) for i in range(n)]
    bad={i for i in range(n) if i not in J0 and gn(a[i])<F(1,4)}
    J=J0|bad
    assert gn(direct)<=F(7,8)**(2*len(disjoint_neighborhoods(G,[{u} for u in bad])))
    lam_G=pr(a[i] for i in range(n) if i not in J)
    w_list=sorted(weak,key=lambda S:tuple(sorted(S)))
    slot={U:i+n for i,U in enumerate(w_list)}
    Fp=[N(G,{i}) for i in range(n)]+list(w_list)
    GG=[{j for j,Nj in enumerate(Fp) if j!=i and N1&Nj} for i,N1 in enumerate(Fp)]
    D0=max(2,max(map(len,GG)));c0=(D0+2)**2
    f=max(D+1,3)
    s=2**f*max(delta,r0)
    assert s<=F(1,100*c0)
    V=frozenset(range(len(Fp)))-J
    def local(X,Mk):
        Loc=sorted(set().union(*(Fp[j] for j in (X|Mk))))
        Us=set(Loc)
        A0=pr(a[i] for i in Loc if i not in Mk)
        assert gn(A0)>0
        L=(range(K[i]) if i in Mk else sorted(R[i]) if i in X else sorted(H[i]) for i in Loc)
        z=(0,0)
        for w in product(*L):
            d=dict(zip(Loc,w));ans=pr(alg[i][x] for i,x in d.items())
            if gn(ans)==0:continue
            for U,Tb in Zmulti:
                U0=frozenset(U)
                if not U0<=Us:continue
                if U0 in strong:
                    v=Tb[tuple(d[i] for i in U)]
                elif any(d[i] not in H[i] for i in U):
                    if slot[U0] in X: ans=(0,0);break
                    v=Tb[tuple(d[i] for i in U)]
                elif slot[U0] in X:
                    v=gm(Tb[tuple(d[i] for i in U)],(1,0))
                else:continue
                ans=gp(ans,v)
            z=ga(z,ans)
        return gp(z,inv(A0))
    seen={}
    def wg(X):
        if X not in seen:
            seen[X]=local(X,set())
            assert gn(seen[X])<=s**(2*len(X))
        return seen[X]
    def Zp(W,mm=None):
        m=len(W) if mm is None else mm
        A=[(0,0)]*(m+1)
        for U in subsets(W):
            if len(U)<=m:A[len(U)]=ga(A[len(U)],pr(wg(X) for X in comps(U,GG)))
        return A
    terms={}
    for Q in subsets(V):
        if any(not W&J for W in comps(Q|J,GG)):continue
        W=V-N(GG,Q|J)
        dval=local(Q,J)
        assert gn(dval)<=2**(2*f*len(J))*s**(2*len(Q))
        beta=gp(lam_G,sm(Zp(W)))
        assert gn(beta)<=1
        terms[len(Q)]=ga(terms.get(len(Q),(0,0)),gp(dval,beta))
        if len(W)<=5:
            m=3;got=log_p(Zp(W,m),m)
            A=[(0,0)]*(m+1)
            for X in subsets(W):
                if not X or len(X)>m or len(list(comps(X,GG)))!=1:continue
                for Y in subsets(X):
                    A=[ga(x,gs(y,sign(len(X)-len(Y))))
                         for x,y in zip(A,log_p(Zp(Y,m),m))]
            assert A==got
    assert sm(terms.values())==direct
    if J:
        tail=F(2**(f*len(J))*c0**len(J))*(c0*s)**2/(1-c0*s)
        assert gn(sm(a for t,a in terms.items() if t>1))<=tail**2
    return cnt,len(strong),len(weak),len(bad),len(seen),int(direct[1]!=0)

def main():
    r=Random(366)
    results=[]
    weak=unit(88);extra=(F(3,5),F(4,5))
    for j in range(16):
        n=6
        T=[one_table(0,r,cancel=(i==1 and j%5==0),heavy2=(j%3!=1)) for i in range(n)]
        # Scale the rare probability down to fit the exact thresholds while
        # maintaining unit local absolute mass and baseline cancellations.
        for i,Tb in enumerate(T):
            dr=F(1,1<<35);rep=F(1,1<<55)
            T[i]=[gs(w,rep/dr) if gn(w)==dr*dr else gs(w,(1-rep)/(1-dr)) for w in Tb]
        A=[
            fill((0,1,2),lambda v:extra if v==(2,1,1) else weak if v==(1,1,1) else (1,0)),
            fill((2,3),lambda v:weak if v==(1,1) else (0,1) if v==(2,1) else (1,0)),
            fill((3,4,5),lambda v:weak if v==(1,1,1) else extra if v==(2,1,1) else (1,0)),
            fill((4,5),lambda v:weak if v==(2,2) else (1,0))]
        if j%4==0:
            A+=[fill((0,5),lambda v:extra if v==(1,1) else (1,0))]
        if j%7==0:
            A+=[fill((3,),lambda v:(-1,0) if v==(0,) else extra)]
        for i in range(1+(j%2)):
            A+=[fill((i,),lambda v:weak if v==(2,) else extra)]
        results.append(chk(T,A))
    c=[sum(a) for a in zip(*results)]
    assert min(c)>0
    print("PASS 16 continuous phase cases; words, strong, weak, bad, pure, nonreal:",c)

if __name__=="__main__":
    main()

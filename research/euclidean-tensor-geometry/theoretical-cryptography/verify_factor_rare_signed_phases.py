#!/usr/bin/env python3
"""Exact heavy/rare grouping checks for bounded-interaction signed phases."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
from verify_factor_cubic_frames import ga, gc, gp, gs, gn, sm, pr, sign

if not __debug__:
    raise RuntimeError("Run without -O.")

def subsets(X):
    X=sorted(X)
    for t in range(len(X)+1):
        yield from map(frozenset,combinations(X,t))

def graph(n,factors):
    G=[set() for _ in range(n)]
    for S,A in factors:
        for i in S:
            G[i]|=set(S)-{i}
    G2=[(X|set().union(*(G[j] for j in X)))-{i} for i,X in enumerate(G)]
    return G,G2

def comps(V,G):
    V=set(V)
    while V:
        C={V.pop()};q=list(C)
        while q:
            for i in G[q.pop()]&V:
                C.add(i);q.append(i);V.remove(i)
        yield frozenset(C)

def N(G,A):
    return set(A)|set().union(*(G[i] for i in A))

def anchored(factors,z,Ks):
    ret={}
    for S,A in factors:
        for U in subsets(S):
            U=tuple(sorted(U));T=ret.setdefault(U,{})
            for y in product(*(range(Ks[i]) for i in U)):
                if any(a==z[i] for i,a in zip(U,y)): continue
                x=dict(zip(U,y))
                val=0
                for W in subsets(U):
                    val^=A[tuple(x[i] if i in W else z[i] for i in S)]
                T[y]=T.get(y,0)^val
    return [(S,{y for y,v in A.items() if v}) for S,A in ret.items() if any(A.values())]
def q(T,x): return sum(tuple(x[i] for i in U) in A for U,A in T)&1

def disjoint_neighborhoods(G, scopes):
    J=[];F=[]
    for S in scopes:
        A=N(G,S)
        if all(not A&U for U in F): J.append(S);F.append(A)
    return J

def log_p(P,m):
    assert P[0]==(1,0)
    Q=[(0,0)]
    for j in range(1,m+1):
        a=gs(P[j],j)
        b=sm(gs(gp(Q[k],P[j-k]),-k) for k in range(1,j))
        Q.append(gs(ga(a,b),F(1,j)))
    return Q

def check_case(n,Ds,Fx):
    G,K=graph(n,Fx)
    D=max(map(len,G), default=0);Delta=max(2,D*D);c0=(Delta+2)**2
    lam=F(1,1<<30);r0=3*lam;s=2**(D+1)*r0
    assert s<=F(1,100*c0) and (D+1)*r0<=F(1,4)
    assert all(all(gn(w)<=1 for w in A) for A in Ds)
    H=[{j for j,w in enumerate(A) if gn(w)>=lam*lam} for A in Ds]
    R=[{j for j,w in enumerate(A) if 0<gn(w)<lam*lam} for A in Ds]
    O=[min(A) for A in H]
    Q=anchored(Fx,O,[len(T) for T in Ds])
    F0=tuple(A for A in Q if A[0])
    constant=q([A for A in Q if not A[0]],{})
    scopes=[]
    for S,A in F0:
        if len(S)>=2 and any(all(x in H[i] for i,x in zip(S,y)) for y in A):
            scopes.append(frozenset(S))
    M=[S for S in scopes if not any(S<T for T in scopes)]
    J0=set().union(*M)
    sel=disjoint_neighborhoods(G,M)
    count=0
    exact=(0,0)
    for x in product(*(range(len(T)) for T in Ds)):
        z=sum(A[tuple(x[i] for i in S_)] for S_,A in Fx)&1
        assert z==q(Q,x)
        exact=ga(exact,gs(pr(A[x[i]] for i,A in enumerate(Ds)),sign(z^constant)))
        count+=1
    c=(lam/4)**max(2,max((len(U) for U,A in Fx),default=0))
    assert gn(exact)<=(1-c/2)**(2*len(sel))
    a={i:sm(gs(Ds[i][x],sign(q([X for X in F0 if X[0]==(i,)],{i:x})))
            for x in H[i]) for i in range(n) if i not in J0}
    bad={i for i,v in a.items() if gn(v)<F(1,4)}
    Js=disjoint_neighborhoods(G,[{i} for i in sorted(bad)])
    assert gn(exact)<=F(3,4)**(2*len(Js))
    J=frozenset(J0|bad);V=frozenset(range(n));Good=V-J
    L=pr(a[i] for i in Good)
    assert set(a)|J0==V
    def local(S,Mk):
        I=sorted(N(G,S|Mk))
        T=[X for X in F0 if set(X[0])<=set(I)]
        W=(Good&set(I))
        Al=pr(gp(a[i],gc(a[i])) for i in W)[0]
        assert Al>0
        z=sm(gs(pr(Ds[i][y[i]] for i in I),sign(q(T,y)))
             for xs in product(*(list(R[i]) if i in S else
                     list(range(len(Ds[i]))) if i in Mk else list(H[i]) for i in I))
             for y in [dict(zip(I,xs))])
        return gp(z,gs(pr(gc(a[i]) for i in W),F(1,Al)))
    wp={}
    def w(C):
        if C not in wp:
            assert not N(G,C)&J
            wp[C]=local(C,set())
            assert gn(wp[C])<=s**(2*len(C))
        return wp[C]
    def Z(A,deg=None):
        n=len(A) if deg is None else deg
        p=[(0,0)]*(n+1)
        for U in subsets(A):
            if len(U)<=n:
                val=pr(w(C) for C in comps(U,K))
                p[len(U)]=ga(p[len(U)],val)
        return p
    tab={}
    for S in subsets(Good):
        if any(not T&J for T in comps(S|J,K)): continue
        A=Good-N(K,S|J)
        d=local(S,J)
        assert gn(d)<=2**(2*D*len(J))*s**(2*len(S))
        p=Z(A)
        P=gp(L,sm(p))
        assert gn(P)<=1
        tab[len(S)]=ga(tab.get(len(S),(0,0)),gp(P,d))
        if len(A)<=7:
            Mx=3;p1=log_p(Z(A,Mx),Mx)
            ref=[(0,0)]*(Mx+1)
            for X in subsets(A):
                if not X or len(X)>Mx or len(list(comps(X,K)))!=1:continue
                for Y in subsets(X):
                    hs=log_p(Z(Y,Mx),Mx)
                    ref=[ga(u,gs(v,sign(len(X)-len(Y)))) for u,v in zip(ref,hs)]
            assert ref==p1
    if not J:
        assert set(tab)=={0}
    else:
        high=sm(v for k,v in tab.items() if k>1)
        err=F(2**(D*len(J))*c0**len(J))*(c0*s)**2/(1-c0*s)
        assert gn(high)<=err*err
    assert sm(tab.values())==exact
    return count,len(J0),len(bad),len(wp),exact

def one_table(o, r, phased=True, cancel=False, heavy2=True):
    tiny=F(1,1<<35)
    if not heavy2:
        w=[(1-tiny,0),(0, tiny),(0,0)]
    else:
        a=(1-tiny)/2 if cancel else (1-tiny)*F(4,5)
        b=1-tiny-a
        phi=(1,0) if not phased else r.choice([(1,0),(0,1),(-1,0),(F(3,5),F(4,5))])
        w=[gs(phi,a),gs(phi,-b if cancel else b),(0,tiny)]
    return w[o:]+w[:o]

def fill(S, f):
    return tuple(S),{x:int(bool(f(x))) for x in product(range(3),repeat=len(S))}

def main():
    rng=Random(3631);bulk=0;nb=nh=nw=nonreal=0
    for it in range(25):
        n=7
        # Strand of rare-controlled higher-arity factors; both visible and
        # hidden interaction scopes are present, with small degree.
        offsets=[0]*n
        T=[one_table(offsets[i],rng,cancel=(it%5==1 and i==1),
              phased=bool(it%2),heavy2=(it%4!=2)) for i in range(n)]
        f=[
          fill((0,1,2),lambda z:z==(2,1,1)),
          fill((2,3),lambda z:z==(2,1)),
          fill((3,4,5),lambda z:z==(2,2,1)),
          fill((5,6),lambda z:z==(2,1))]
        if it%4==0:
            f+=[fill((0,6),lambda z:z==(1,1))]
        if it%3==0:
            f+=[fill((1,),lambda z:z==(1,))]
        if it%7==0:
            f+=[fill((3,4,5),lambda z:z==(1,1,1))]
        f+=[fill((2,),lambda z:it%4==0 and z==(0,))]
        a,h,b,w,z=check_case(n,T,f)
        bulk+=a;nh+=h;nb+=b;nw+=w;nonreal+=z[1]!=0
    assert min(nh,nb,nw,nonreal)>0
    print("PASS 25 exact signed phases:",bulk,"word assignments;",
          nh,"hard vertices;",nb,"small-baseline markers;",nw,"pure activities;",nonreal,"nonreal answers")

if __name__=="__main__":
    main()

"""Exact residual interval inspection for one physical observable."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from time import monotonic
from random import Random
from verify_factor_observable_residual_stream import (
    packet, insert, turn, gram_fast, dot_fast, pauli_effect, apply_pauli_fast,
    moment, rz, deep_family, exact_from_zero, qbad, system, omp
)
from math import lcm

def omp_fast(K,w,n,h,cap,tol,return_best=False):
    C=len(K)
    L=lcm(*(q.denominator for q in w))
    W=[int(q*L) for q in w]
    G=[[0]*C for _ in range(C)]
    for i in range(C):
        for j in range(i+1):
            G[i][j]=G[j][i]=gram_fast(K[i],K[j],n)
    Z=[sum(a*b for a,b in zip(g,W)) for g in G]
    A=[row.copy() for row in G];R=Z.copy()
    Q=sum(a*b for a,b in zip(R,W));D=1
    kept=[];pool=list(range(C));norm=Q
    while len(kept)<cap and qbad(Q,D,h,L,tol):
        v=None
        for j in pool:
            assert A[j][j]>=0
            if not A[j][j] or not R[j]:continue
            if v is None or R[j]**2*A[v][v]>R[v]**2*A[j][j]:v=j
        if v is None:break
        s=A[v][v];r=R[v]
        u=s*Q-r*r
        assert u>=0 and u%D==0
        Q=u//D;pool.remove(v)
        for i in pool:
            for j in pool:
                if j<i:continue
                t=A[i][j]*s-A[i][v]*A[j][v]
                assert t%D==0
                A[i][j]=A[j][i]=t//D
            t=R[i]*s-A[i][v]*r
            assert t%D==0
            R[i]=t//D
        D=s;kept.append(v)
    err=F(Q,(1<<h)*D*L*L)
    if err>tol*tol and not return_best:return None,err,C,len(kept)
    weights=system([[G[i][j] for j in kept] for i in kept],[F(Z[i],L) for i in kept])
    good={K[i]:a for i,a in zip(kept,weights) if a}
    expect=F(norm,L*L)-sum(a*F(Z[i],L) for i,a in zip(kept,weights))
    assert expect==err*(1<<h)
    return good,err,C,len(kept)


def psd_quad(A,B):
    # Evaluate B^T A^+ B in exact arithmetic by Schur updates. Null
    # directions of A have zero residual linear term if data are feasible.
    V=[list(map(F,x)) for x in A];L=list(map(F,B))
    N=len(B);todo=set(range(N));r=F(0)
    while todo:
        p=next((i for i in todo if V[i][i]),None)
        if p is None:
            assert all(V[i][j]==0 for i in todo for j in todo)
            assert not any(L[i] for i in todo)
            break
        v=V[p][p];a=L[p]
        assert v>0
        todo.remove(p)
        r+=a*a/v
        for i in todo:
            for j in todo:
                V[i][j]-=V[i][p]*V[p][j]/v
            L[i]-=V[i][p]*a/v
    return r

def tail_interval(G,M,s,d,p):
    n=len(s)
    A=F(-p)+psd_quad([[G[i][j]+M[i][j] for j in range(n)] for i in range(n)],
                      [s[i]+d[i] for i in range(n)])
    B=F(p)-psd_quad([[G[i][j]-M[i][j] for j in range(n)] for i in range(n)],
                     [s[i]-d[i] for i in range(n)])
    assert A<=B
    return A,B

def gram_choose(G,d,n):
    G=[r.copy() for r in G];d=list(d)
    todo=list(range(len(d)));R=[];D=F(1)
    while len(R)<n:
        k=None
        for i in todo:
            assert G[i][i]>=0
            if d[i] and G[i][i] and (k is None or d[i]**2*G[k][k]>d[k]**2*G[i][i]):k=i
        if k is None:return R
        p=G[k][k];q=d[k]
        todo.remove(k);R.append(k)
        for i in todo:
            for j in todo:
                G[i][j]=(G[i][j]*p-G[i][k]*G[k][j])/D
            d[i]=(d[i]*p-G[i][k]*q)/D
        D=p
    return R

def operator_action(P,R,n):
    T={}
    for p,a in P.items():
        for q,b in R.items():
            K,c=apply_pauli_fast(q,p,n);insert(T,K,a*b*c)
    return T


def inspected_tail_n(U,t,R,Q,h,p,eps,n,pcap=5000,tp=8,budgets=(8,12,16,24,32)):
    # Prescreen test directions with only tp effect Pauli terms. Only the
    # subsequent exact signed moments certify anything.
    G=dict(R)
    for x,w in Q.items():insert(G,x,-w)
    P,e=pauli_effect(U,n,t,pcap)
    if P is None:return None,None,(0,0)
    m=len(P);L=list(Q);A={}
    small=dict(sorted(P.items(),key=lambda t:(-abs(t[1]),t[0]))[:tp])
    A0=operator_action(small,G,n)
    b0=[F(dot_fast({x:F(1)},A0,n),1<<(e+h)) for x in L]
    G0=[[F(gram_fast(x,y,n),1<<h) for y in L] for x in L]
    O=gram_choose(G0,b0,min(max(budgets),len(L)))
    if len(O)<min(max(budgets),len(L)):
        extra=[x for x in sorted(range(len(L)),key=lambda i: -Q[L[i]]**2*G0[i][i]) if x not in O]
        O+=extra[:max(budgets)-len(O)]
    N=[];d=[];M=[]
    den=1<<(e+h)
    D=tuple(dict.fromkeys(min(x,len(O)) for x in budgets))
    if not D or D[-1]==0:return None,None,(m,0)
    i=0
    for b in D:
        for ii in O[i:b]:
            x=L[ii]
            X=operator_action(P,{x:F(1)},n)
            c=F(dot_fast(G,X,n),den)
            rr=[F(dot_fast({y:F(1)},X,n),den) for y in N+[x]]
            for j,r in enumerate(M):r.append(rr[j])
            M.append(rr);d.append(c);N.append(x)
        i=b
        H=[[G0[j][k] for k in O[:b]] for j in O[:b]]
        L1,U1=tail_interval(H,M,[F(0)]*b,d,p)
        z=(L1+U1)/2;delta=(U1-L1)/2
        if delta>eps:continue
        # Secured the confidence interval without computing <rho, O rho>.
        C,_=moment(G,Q,P,n,h,e)
        return 2*C+z,delta,(m,b,float(L1),float(U1))
    return None,None,(m,i,float(L1),float(U1))

def inspected_stream(n,d,K,mp=5000,full=25,eps=F(1,20),tp=8):
    t,U=deep_family(n,d)
    A,s=packet([(1<<i,0) for i in range(n)],set(),n)
    R={A:F(s)};h=0;rows=[];spent=F(0);cor=F(0);peak=1
    T=monotonic()
    for j,g in enumerate(U):
        R=turn(R,g,n);h+=g[0]=="H"
        peak=max(peak,len(R))
        if len(R)<=K:continue
        Q,p,_,k=omp_fast(list(R),list(R.values()),n,h,K,F(0),True)
        if not p:
            rows.append((j,len(R),len(Q),0,0,"zero",0));R=Q;continue
        P,e=pauli_effect(U[j+1:],n,t,mp)
        if P is None:return None,None,peak,rows+[(j,"Pauli cap")],monotonic()-T
        G=dict(R)
        for x,w in Q.items():insert(G,x,-w)
        H=dict(R)
        for x,w in Q.items():insert(H,x,w)
        tag=None
        if len(P)<=full:
            c,b=moment(G,H,P,n,h,e);err=F(0);tag="full"
        elif spent+p<=eps:
            c,b=moment(G,Q,P,n,h,e);c*=2;err=p;tag="cross"
        elif U[j+1:]:
            # Use the same Lagrangian interval construction as standalone
            # analysis; no reference value used to make the choice.
            c,err,b=inspected_tail_n(U[j+1:],t,R,Q,h,p,eps-spent,n,mp,tp)
            if c is None:return None,None,peak,rows+[(j,"dual refused",b)],monotonic()-T
            tag="matrix inspected"
        else:raise AssertionError
        cor+=c;spent+=err
        rows.append((j,len(R),len(Q),float(p),float(err),tag,b))
        R=Q
    a=cor+rz(R,n,t,h)
    assert spent<=eps
    return a,spent,peak,rows,monotonic()-T


def exact_fixtures():
    assert tail_interval([[F(1)]],[[F(1,2)]],[F(0)],[F(1,4)],F(1))==(F(-23,24),F(7,8))
    for z in (F(-23,24),F(7,8)):
        assert all((1+s*F(1,2))*(1+s*z)>=F(1,16) for s in (-1,1))
    R=Random(427);used=0;dead=0
    def dot(a,b):return sum(x*y for x,y in zip(a,b))
    for j in range(180):
        n=3+j%7
        v=[F(R.choice((-2,-1,1,2))) for _ in range(n)]
        def H(x):return [a-2*dot(v,x)/dot(v,v)*s for a,s in zip(x,v)]
        p=[F(R.randint(-2,2)) for _ in range(n)]
        A=[[F(R.randint(-2,2)) for _ in range(n)] for _ in range(4)]
        A.append(A[-1].copy())
        if j%3==0:A.append(p.copy())
        prev=(-dot(p,p),dot(p,p));x=dot(p,H(p))
        for i in range(1,1+len(A)):
            V=A[:i];M=[[dot(a,H(b)) for b in V] for a in V]
            G=[[dot(a,b) for b in V] for a in V]
            q=[dot(p,a) for a in V];c=[dot(H(p),a) for a in V]
            l,h=tail_interval(G,M,q,c,dot(p,p))
            assert prev[0]<=l<=x<=h<=prev[1]
            if V[-1]==p:assert l==x==h
            prev=l,h;used+=1
            dead+=l==h
    return used,dead

if __name__=="__main__":
    from sys import argv
    assert all(t=="--quick" for t in argv[1:])
    a=exact_fixtures()
    assert a[0]==960
    print("exact Schur checks, collapsed",a,flush=True)
    if "--quick" not in argv:
        y,e,p,rows,T=inspected_stream(9,6,96)
        assert y is not None and F(48,1000)<e<F(49,1000) and p==169
        assert sum(row[5]=="matrix inspected" for row in rows)==1 and len(rows)==10
        t,U=deep_family(9,6)
        st=monotonic();z=exact_from_zero(9,U,t);ref=monotonic()-st
        assert z==F(3309,8192) and abs(y-z)<=e
        print("inspected",float(y),float(e),"actual error",float(abs(y-z)),"peak cuts",p,rows,
              "stream/exact reference seconds",round(T,4),round(ref,5),flush=True)
    print("observable residual intervals: PASS",flush=True)

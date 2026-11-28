"""Rational edge/twin replay; optional --spectral NumPy/SciPy diagnostics."""
from fractions import Fraction as F
from itertools import combinations
from math import cos, pi, sin, sqrt
import sys

if not __debug__:
    raise RuntimeError("Run without -O.")


def graph(n):
    return [{} for _ in range(n)]


def add(G,u,v,a=1,b=1):
    G[u][v]=a
    G[v][u]=b


def edge(L,h,physical=False):
    m=(1<<(h+1))-1
    size=2*m+int(physical)
    F0=graph(L+2*size)
    norm2=[1]*len(F0)
    for j in range(L-1):
        add(F0,j,j+1)
    markers=[]
    for r,host in enumerate((1,L-2)):
        off=L+r*size
        add(F0,host,off)
        star=off+2*(m-1)+1
        markers.append(star)
        for j in range(m):
            a,b=off+2*j,off+2*j+1
            if b==star and not physical:
                add(F0,a,b,2,1)
                norm2[b]=2
            else:
                add(F0,a,b)
            if j:
                p=(j-1)//2
                add(F0,off+2*p+1,a)
        if physical:
            add(F0,star-1,off+2*m)
    return F0,norm2,markers


def matpower(G,x):
    return [sum(v*x[j] for j,v in row.items()) for row in G]


def solve(G,k):
    n=len(G)
    A=[[F(r.get(j,0)) for j in range(n)]+[F(int(i==k))]
       for i,r in enumerate(G)]
    for i in range(n):
        j=next(k for k in range(i,n) if A[k][i])
        A[i],A[j]=A[j],A[i]
        for j in range(i+1,n):
            q=A[j][i]/A[i][i]
            if q:
                for col in range(i,n+1):
                    A[j][col]-=q*A[i][col]
    x=[F(0)]*n
    for i in reversed(range(n)):
        x[i]=(A[i][-1]-sum(v*c for v,c in zip(A[i][i+1:n],x[i+1:]))) / A[i][i]
    assert matpower(G,x)==[int(i==k) for i in range(n)]
    return x


def exact_replay():
    cases=0
    for L in (4,8,12):
        for h in (1,2,3):
            F0,w,b= edge(L,h)
            m=(1<<(h+1))-1
            x,y,z=[solve(F0,j) for j in (0,L-1,b[0])]
            assert x[0]==y[L-1]==0 and x[L-1]==y[0]==-1
            dd=lambda p,q:sum(wt*a*b for wt,a,b in zip(w,p,q))
            assert dd(x,x)==dd(y,y)==F(L,2)+m-F(1,2)
            assert dd(x,y)==0
            assert 2*abs(x[b[0]])==1 and y[b[0]]==0
            # Rational basis has norm sqrt(2) on the twin coordinate.
            # Matrix element in the orthonormal basis multiplies the
            # inner products with this input vector by 1/sqrt(2).
            assert dd(x,z)==0 and abs(dd(y,z))==1
            # Independently test support of marked leaf inverse column.
            assert sum(bool(j) for j in z[:L])==1 and bool(z[0])
            assert all(v==0 for v in z[L+2*m:])
            cases+=1
    return cases


def entire(G0,L,h,physical=False):
    es=[(i,j) for i,j in combinations(range(len(G0)),2) if j in G0[i]]
    Fb,w,tag=edge(L,h,physical)
    D=len(G0)+len(es)*len(Fb)
    H=graph(D)
    for j,(u,v) in enumerate(es):
        off=len(G0)+j*len(Fb)
        for p,r in enumerate(Fb):
            H[off+p]={off+q:c for q,c in r.items()}
        add(H,u,off)
        add(H,v,off+L-1)
    return H,len(G0)+tag[0]


def topo(G):
    depth={0:0}
    q=[0]
    for i in q:
        assert len(G[i])<=3 and i not in G[i]
        for j in G[i]:
            assert G[j][i]==G[i][j]==1
            if j not in depth:
                depth[j]=depth[i]+1
                q.append(j)
            assert (depth[j]^depth[i])&1
    assert len(q)==len(G)
    small=len(G)+1
    for i in range(len(G)):
        d={i:0}
        par={i:-1}
        q=[i]
        for v in q:
            if 2*d[v]>=small:
                continue
            for w in G[v]:
                if w not in d:
                    d[w]=d[v]+1
                    par[w]=v
                    q.append(w)
                elif w!=par[v]:
                    small=min(small,d[w]+d[v]+1)
    return small


def twin_replay():
    G=graph(6)
    for i in range(3):
        for j in range(3,6):
            add(G,i,j)
    P,bp=entire(G,4,1,True)
    E,be=entire(G,4,1)
    g=topo(P)
    assert g==20 and len(P[bp])==1
    x=[int(i==bp) for i in range(len(P))]
    y=[int(i==be) for i in range(len(E))]
    for k in range(21):
        assert 2*x[bp]==y[be]+int(k==0)
        x,y=matpower(P,x),matpower(E,y)
    return len(P),g


def c(mu,k):
    a,b=6/mu,2/mu
    if k==0:
        return (mu/64)*(2*a)*(2*b)
    f=pi*k/8
    return (mu/64)*(2*sin(a*f)/f)*(2*sin(b*f)/f)


def filter_replay():
    tests=0
    for mu in (32,91,200):
        K=40*mu
        C=[c(mu,j) for j in range(K+1)]
        assert abs(C[0])+sum(2*abs(x) for x in C[1:])<3
        for a in (0,2,4,5,6,7,8,10,16):
            x=a/mu
            fn=max(0,min(1,(8-a)/4))
            est=C[0]+sum(2*coef*cos(pi*k*x/8) for k,coef in enumerate(C[1:],1))
            assert abs(fn-est)<3*mu/K
            tests+=1
    return tests


def spectral_replay():
    import numpy as np
    from scipy.sparse import csc_matrix, eye
    from scipy.sparse.linalg import splu
    errors=[]
    for h in (4,6,8):
        m=(1<<(h+1))-1
        L=4
        F0,w,b=edge(L,h)
        n=len(F0)
        ii,jj,vv=[],[],[]
        for i,row in enumerate(F0):
            for j,z in row.items():
                ii.append(i)
                jj.append(j)
                vv.append(z*sqrt(w[i]/w[j]))
        Fm=csc_matrix((vv,(ii,jj)),shape=(n,n))
        I=eye(n,format="csc")
        T=np.zeros((n,2)); T[0,0]=1; T[L-1,1]=1
        mu=1+3*(L/2+m-.5)
        ep=[]

        def resol(lam):
            return splu(lam*I-Fm).solve(T)

        for a in (-3,0,3):
            s=lambda l,R: l-3*R[0,0]-a*R[L-1,0]
            l,h1=-4/mu,4/mu
            assert s(l,resol(l))<0<s(h1,resol(h1))
            for _ in range(40):
                q=(l+h1)/2
                if s(q,resol(q))<0:
                    l=q
                else:
                    h1=q
            lam=(l+h1)/2
            R=resol(lam)
            D=1+3*(R[:,0]@R[:,0])+a*(R[:,0]@R[:,1])
            gL,gR=R[b[0],0],R[b[0],1]
            W=((gL+gR*(a/3))**2/6 if a else
               (gL*gL+gR*gR)*2/3)
            ep.append((mu*lam,2*mu*W/D))
        worst=0
        for t in (0,0.3,0.9,1.2):
            true=(2+cos(3*t))/3
            out=sum(w*cos(t*l) for l,w in ep)
            worst=max(worst,abs(out-true))
        errors.append(float(worst))
    assert all(y<x for x,y in zip(errors,errors[1:])) and errors[-1]<.01
    print("non-certifying sparse spectral diagnostics:",errors)


if __name__=="__main__":
    print("exact two-tooth edge, slope, and derivative cases:",exact_replay())
    print("unweighted bipartite twin order/girth and 21 moments:",twin_replay())
    print("finite Fourier diagnostics:",filter_replay())
    if "--spectral" in sys.argv:
        spectral_replay()
    print("PASS high-girth leaf-return reduction")

"""Physical projector certificate on the actual first nonflat Fourier boundary."""
from fractions import Fraction as F
from random import Random
from itertools import combinations
from time import perf_counter
from math import sqrt
from collections import Counter
import numpy as np
if not __debug__:raise RuntimeError("Use ordinary Python mode.")

def matchings(n):
    rng=Random(2026113000+n)
    for _ in range(200000):
        seen=set();M=[]
        for j in range(3):
            q=list(range(n));rng.shuffle(q);T=[tuple(q[i:i+3]) for i in range(0,n,3)]
            ed={tuple(sorted(e)) for t in T for e in combinations(t,2)}
            if ed&seen:break
            seen|=ed;M.append(T)
        if len(M)==3:return M
    raise ValueError("generator failed")

def distribution(groups,features):
    # 9/16 on 000, 1/16 on each other word, independently over first triples.
    mask=lambda t:sum(1<<i for i in t)
    bit=[i for g in groups for i in g];G=[mask(g) for g in groups];Ftr=[mask(f) for f in features]
    p=[0]*(1<<len(features))
    for x in range(1<<len(bit)):
        w=sum(1<<a for j,a in enumerate(bit) if x>>j&1)
        v=sum(int(w&f==f)<<i for i,f in enumerate(Ftr))
        p[v]+=9**sum(not w&g for g in G)
    assert sum(p)==16**len(groups)
    return p

def plans(n):
    M=matchings(n);A,B=M[:2];out=[]
    for I0 in combinations(range(len(A)),len(A)//2):
        I=set(I0);S={a for i in I for a in A[i]};T=set(range(n))-S
        D=[g for g in B if set(g)&S and set(g)&T]
        P=distribution([g for i,g in enumerate(A) if i in I],[set(g)&S for g in D])
        Q=distribution([g for i,g in enumerate(A) if i not in I],[set(g)&T for g in D])
        for flip,p,q in [(False,P,Q),(True,Q,P)]:
            out.append((I0,flip,D,p,q))
    return M,out

def walsh_hist(p):
    return [sum((-1)**((i&j).bit_count()%2)*z for j,z in enumerate(p)) for i in range(len(p))]

def select(p,q):
    # Floats choose pivots only. Stop and error are replayed in exact arithmetic.
    H=np.array(walsh_hist(p),dtype=float)/sum(p);N=len(p)
    K=H[np.bitwise_xor.outer(np.arange(N),np.arange(N))];Q=np.array(q,dtype=float)/sum(q)
    I=[];remain=[]
    for _ in range(N):
        e=float(np.diag(K)@Q);remain.append(e)
        if e<=1/1600+1e-14:break
        diag=K.diagonal().copy();good=diag>1e-14
        score=np.full(N,-1.);score[good]=(Q@(K[:,good]**2))/diag[good]
        u=int(score.argmax());assert u not in I;I.append(u);v=K[:,u].copy()
        K-=np.outer(v,v)/K[u,u]
    return I,remain

def certify(p,q,I):
    H=walsh_hist(p);N=len(p);K=[[F(H[x^y],sum(p)) for y in range(N)] for x in range(N)]
    W=[F(i,sum(q)) for i in q];R=[sum(w*K[i][i] for i,w in enumerate(W))]
    for u in I:
        v=K[u][:];h=v[u];assert h>0
        for i in range(N):
            if not v[i]:continue
            g=v[i]/h
            for j in range(i,N):K[j][i]=K[i][j]=K[i][j]-g*v[j]
        R.append(sum(w*K[i][i] for i,w in enumerate(W)))
    assert all(x>=y>=0 for x,y in zip(R,R[1:]))
    return R

def full(n):
    t=perf_counter();M,W=plans(n);choices=[]
    for blocks,flip,D,p,q in W:
        I,err=select(p,q);choices.append((len(I),len(p),blocks,flip,I,err,p,q,D))
    l,N,blocks,flip,I,e,p,q,D=min(choices,key=lambda v:v[:4])
    r=certify(p,q,I);assert len(r)==len(I)+1 and r[-1]<=F(1,1600)<r[-2]
    print(n, 'ordered cuts',len(W),'full-rank to greedy-rank census',sorted(Counter((x[1],x[0]) for x in choices).items()),
          'best first groups',blocks,'flip',flip,'pivots',I,'prev/last',float(r[-2]),float(r[-1]),
          'bias certificate',2*sqrt(float(r[-1])),'seconds',round(perf_counter()-t,4),flush=True)
    return M,(blocks,flip,D,p,q,I,r)
def data(p,q):
    N=len(p);C=np.array([[(-1)**((i&j).bit_count()%2) for j in range(N)] for i in range(N)])
    G=C.T@np.diag(np.array(p)/sum(p))@C;Q=np.array(q)/sum(q)
    return C,G,Q

def tail18(p,q):
    C,G,Q=data(p,q);v=np.linalg.eigh(np.sqrt(Q[:,None]*Q[None,:])*G)[1][:,0]*np.sqrt(Q)
    v=v/max(abs(v));w=np.rint(v*4096).astype(int).tolist()
    if next(x for x in w if x)<0:w=[-i for i in w]
    H=walsh_hist(p);y=[sum(F(H[i^j]*a,sum(p)) for j,a in enumerate(w)) for i in range(len(p))]
    den=sum(u*v for u,v in zip(w,y));er=sum(F(z,sum(q))*r**2 for z,r in zip(q,y))/den
    assert er<=F(1,1600)
    # Project away the normalized physical left vector C*w.
    U=C-np.outer(C@w,np.array([float(z/den) for z in y]))
    return w,er,U

def negative(p,q,h):
    # Inertia of H Q H - h P^{-1}, congruent to rho - h I.
    G=walsh_hist(q);N=len(p)
    a=[[F(G[i^j],sum(q))-(F(h*sum(p),p[i]) if i==j else 0) for j in range(N)] for i in range(N)]
    neg=0
    for k in range(N):
        assert a[k][k] # No zero pivots at the specified rational threshold.
        neg+=a[k][k]<0
        for i in range(k+1,N):
            z=a[i][k]/a[k][k]
            for j in range(i,N):a[j][i]=a[i][j]=a[i][j]-z*a[k][j]
    return neg

def ruleout(n,W):
    k=13 if n==15 else 6;bounds=[]
    for _,_,_,p,q in W:
        N=len(p);l=N-k
        E=max(F(N*min(q)*sum(sorted(p)[:l]),sum(p)*sum(q)),
              F(N*min(p)*sum(sorted(q)[:l]),sum(p)*sum(q)))
        if E<=F(1,1600):
            assert n==15 and N==16
            nu=negative(p,q,F(1,3000));assert nu==1
            lam=F(N*min(p)*min(q),sum(p)*sum(q))
            E=(l-nu)*F(1,3000)+nu*lam
        assert E>F(1,1600);bounds.append(E)
        if n==18 and N==8:
            best_drop=F(min(q)*N*N,sum(q))/sum(F(sum(p),x) for x in p)
            assert best_drop>F(1,1600)
    print("all competing cuts ruled out at rank",k,"least verified discarded mass",min(bounds),flush=True)

def had(A,n):
    for i in range(n):
        v=A.reshape(-1,2,1<<i);p=v[:,0,:].copy();v[:,0,:]=p+v[:,1,:];v[:,1,:]=p-v[:,1,:]
    A*=2**(-n/2)
def vals(X,g):
    m=sum(1<<x for x in g)
    return (X&m)==m
def phase(X,gates):
    q=np.zeros(len(X),dtype=bool)
    for g in gates:q^=vals(X,g)
    return np.where(q,-1.,1.)
def final_bias(A,n):
    x=np.arange(1<<n);return float(A@A[x^(1<<(n//2))])

def raw_evolution(M,n,d,X):
    A=np.ones(1<<n)*2**(-n/2);signs=[phase(X,t) for t in M]
    for j in range(d):
        A*=signs[j%3]
        if j+1<d:had(A,n)
    return final_bias(A,n)

def physical(n):
    t0=perf_counter();M,W=plans(n);ruleout(n,W)
    choices=[]
    for I0,f,D,p,q in W:
        I,_=select(p,q);choices.append((len(I),len(p),I0,f,I,D,p,q))
    _,N,blocks,rev,I,D,p,q=min(choices,key=lambda x:x[:4]);C,G,Q=data(p,q)
    if n==15:
        er=certify(p,q,I)[-1];r=len(I)
        U=C[:,I]@np.linalg.solve(G[np.ix_(I,I)],G[I,:])
    else:
        w,er,U=tail18(p,q);r=N-1;print("rational discarded ray coefficients",w,flush=True)
    assert er<=F(1,1600);tp=perf_counter()-t0
    d=16 if n==15 else 10;X=np.arange(1<<n);ts=perf_counter();a=raw_evolution(M,n,d,X);base=perf_counter()-ts
    expected={15:F(265563071560977371675,2361183241434822606848),18:F(42647995605099,281474976710656)}[n]
    assert abs(a-float(expected))<1e-12
    ts=perf_counter();A=np.ones(1<<n)
    for g in M[0]:
        s=sum(1<<x for x in g);zz=X&s
        odd=np.zeros(len(X),dtype=bool)
        for x in g:odd^=vals(X,[x])
        A*=np.where(zz==0,0.75,np.where(odd,0.25,-0.25))
    L={x for i in blocks for x in M[0][i]}
    if rev:L=set(range(n))-L
    u=np.zeros(len(X),dtype=int);v=u.copy()
    for j,gg in enumerate(D):
        g=set(gg);u+=vals(X,g&L)*(1<<j);v+=vals(X,g-L)*(1<<j)
    A*=phase(X,[g for g in M[1] if g not in D])*U[u,v]
    assert abs((1.-A@A)-float(er))<1e-12
    A/=sqrt(1.-float(er));had(A,n)
    signs=[phase(X,t) for t in M]
    for j in range(2,d):
        A*=signs[j%3]
        if j+1<d:had(A,n)
    b=final_bias(A,n);replay=perf_counter()-ts
    assert abs(b-a)<=2*sqrt(float(er))+1e-12
    print("nonflat physical optimum rank, exact lost norm squared, bias allowance, old/new bias, plan/baseline/projected-replay seconds",n,
          r,er,2*sqrt(float(er)),a,b,tp,base,replay,flush=True)
if __name__=='__main__':
    for n in (15,18):physical(n)

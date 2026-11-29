from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt
from random import Random

def law(P,L):
    # P contains integer numerators with one common row sum.
    # Starts are uniform, appearing as one copy of each state.
    d=len(P)
    S=[[(j,x) for j,x in enumerate(row) if x] for row in P]
    unit=[tuple(int(j==i) for j in range(d)) for i in range(d)]
    A={(z,i):1 for i,z in enumerate(unit)}
    for n in range(1,L):
        B=defaultdict(int)
        for (a,i),p in A.items():
            for j,w in S[i]:
                z=list(a);z[j]+=1
                B[tuple(z),j]+=p*w
        A=B
    B=defaultdict(int)
    for (z,i),v in A.items():B[z]+=v
    D=d*sum(P[0])**(L-1)
    assert sum(B.values())==D
    return {z:F(v,D) for z,v in B.items()}

def det(A):
    A=[list(r) for r in A]
    n=len(A);p=1;sgn=1
    for k in range(n-1):
        j=next((j for j in range(k,n) if A[j][k]),None)
        if j is None:return 0
        if j!=k:A[k],A[j]=A[j],A[k];sgn=-sgn
        b=A[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                x=A[i][j]*b-A[i][k]*A[k][j]
                assert x%p==0
                A[i][j]=x//p
        p=b
    return sgn*A[-1][-1]

def skew(K,cycle,w):
    for i,j in zip(cycle,cycle[1:]+cycle[:1]):
        K[i][j]+=w;K[j][i]-=w

def ring(d):
    m=d-2;split=1+(d-4)//2
    A=(0,1,m);B=(split,split+1,m+1)
    E={tuple(sorted((i,(i+1)%m))) for i in range(m)}
    E|={tuple(sorted((i,T[2]))) for T in [A,B] for i in T[:2]}
    X=[[0]*d for _ in range(d)]
    for i,j in E:X[i][j]=X[j][i]=2
    for i in range(d):X[i][i]=12-sum(X[i])
    Y=[r[:] for r in X]
    skew(X,A,1);skew(X,B,1)
    skew(Y,A,-1);skew(Y,B,1)
    for M in (X,Y):
        assert all(M[i][i]>0 and sum(r)==12 and min(r)>=0 for i,r in enumerate(M))
        assert all(sum(r)==12 for r in zip(*M))
    return X,Y

rings=equal_horizons=law_terms=0
for d in range(6,16):
    P,Q=ring(d)
    for L in range(1,d//2+1):
        A=law(P,L)
        assert A==law(Q,L)
        equal_horizons+=1;law_terms+=len(A)
    X=[r[:-2] for r in P[:-2]];Y=[r[:-2] for r in Q[:-2]]
    assert abs(det(X)-det(Y))==2**(d-2)
    rings+=1

def expo(d,L):
    z=[0]*d
    for i in L:z[i]+=1
    return tuple(z)

def rt(q):
    assert q>=0
    u,v=isqrt(q.numerator),isqrt(q.denominator)
    assert u*u==q.numerator and v*v==q.denominator
    return F(u,v)

def pairdata(F3,d):
    pi=[sum(z[i]*v for z,v in F3.items())/3 for i in range(d)]
    a=[rt(F3.get(expo(d,[i]*3),0)/pi[i]) for i in range(d)]
    return pi,a

def generic_reconstruct(F3,d):
    pi,a=pairdata(F3,d)
    Sm={};B={}
    for i,j in combinations(range(d),2):
        f=F3[expo(d,[i,i,j])];g=F3[expo(d,[i,j,j])]
        S=(f*pi[j]-g*pi[i])/(a[i]*pi[j]-a[j]*pi[i])
        T=(f-a[i]*S)/pi[i]
        Sm[i,j]=Sm[j,i]=S
        B[i,j]=B[j,i]=rt(S*S-4*pi[i]*pi[j]*T)
    rels={}
    for i,j,k in combinations(range(d),3):
        target=F3[expo(d,[i,j,k])]
        bas=sum(Sm[x,y]*Sm[y,z]/(2*pi[y]) for x,y,z in [(i,j,k),(j,k,i),(k,i,j)])
        terms=[B[x,y]*B[y,z]/(2*pi[y]) for x,y,z in [(i,j,k),(j,k,i),(k,i,j)]]
        assert len(set(terms))==3 and min(terms)>0
        ans=[]
        for e,f in product((-1,1),repeat=2):
            if bas+e*terms[0]+f*terms[1]+e*f*terms[2]==target:ans.append((e,f))
        assert len(ans)==1
        rels[i,j,k]=ans[0]
    A={(0,1):B[0,1],(1,0):-B[0,1]}
    for k in range(2,d):
        e,f=rels[0,1,k]
        A[1,k]=e*B[1,k];A[k,1]=-A[1,k]
        A[k,0]=e*f*B[k,0];A[0,k]=-A[k,0]
    for i,j in combinations(range(2,d),2):
        e,f=rels[0,i,j]
        A[i,j]=(1 if A[0,i]>0 else -1)*e*B[i,j]
        A[j,i]=-A[i,j]
    return [[a[i] if i==j else (Sm[i,j]+A[i,j])/(2*pi[i]) for j in range(d)] for i in range(d)]

rng=Random(7730)
generic=signs=two_visit=0
for d in range(4,9):
    count=0
    while count<8:
        K=[[0]*d for _ in range(d)]
        for i,j in combinations(range(d-1),2):
            a=rng.randrange(-2000,2001)
            K[i][j]=a;K[j][i]=-a
        for i in range(d-1):
            K[i][-1]=-sum(K[i]);K[-1][i]=-K[i][-1]
        if any(len({abs(K[i][j]),abs(K[j][k]),abs(K[k][i])})<3 or not(K[i][j]*K[j][k]*K[k][i]) for i,j,k in combinations(range(d),3)):continue
        P=[[(20000+i+j+K[i][j]) if i!=j else 0 for j in range(d)] for i in range(d)]
        for i in range(d):P[i][i]=400000-sum(P[i])
        assert min(P[i][i] for i in range(d))>0 and all(sum(r)==400000 for r in zip(*P))
        repl=generic_reconstruct(law(P,3),d)
        Q=[[F(x,400000) for x in r] for r in P]
        assert repl==Q or repl==[list(r) for r in zip(*Q)]
        R=[r[:] for r in P];skew(R,(0,1,2),1)
        assert law(P,2)==law(R,2)
        assert P[0][1]*P[1][0]!=R[0][1]*R[1][0]
        generic+=1;signs+=d*(d-1)*(d-2)//6;two_visit+=1;count+=1

three_state=0
for P in ([[0,7,3],[3,0,7],[7,3,0]], [[2,5,3],[3,3,4],[5,2,3]], [[0,1,0],[0,0,1],[1,0,0]]):
    d=3;N=sum(P[0]);F3=law(P,3);pi,a=pairdata(F3,d)
    t=[2*pi[i]*(1-a[i]) for i in range(d)]
    for i,j in combinations(range(d),2):
        k=3-i-j;S=(t[i]+t[j]-t[k])/2
        v=(F3.get(expo(d,[i,i,j]),0)-a[i]*S)/pi[i]
        assert v==F(P[i][j]*P[j][i],N*N)
    three_state+=1
print("Separated rings / equal horizons / visit-count terms:",rings,equal_horizons,law_terms)
print("Generic rational chains / triangle sign panels / two-visit indistinguishability / three-state cases:",generic,signs,two_visit,three_state)

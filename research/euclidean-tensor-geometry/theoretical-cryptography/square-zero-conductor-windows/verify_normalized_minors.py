"""Verify normalized minors and finite submodule search independently."""
from fractions import Fraction
from itertools import combinations, permutations
from random import Random


def mul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]


def eye(n): return [[int(i==j) for j in range(n)] for i in range(n)]


def det(A):
    k=len(A)
    z=0
    for perm in permutations(range(k)):
        t=1
        for i in range(k):
            t*=A[i][perm[i]]
            if not t: break
        if t:
            z+=(-1)**sum(perm[i]>perm[j] for i in range(k) for j in range(i+1,k))*t
    return z


def sm(A,I,J): return det([[A[i][j] for j in J] for i in I])


def vp(x,p):
    x=Fraction(x)
    if not x: return 10**9
    t=0; a=x.numerator;b=x.denominator
    while a%p==0: a//=p;t+=1
    while b%p==0: b//=p;t-=1
    return t


def scal(A,x): return [[a*x for a in row] for row in A]


def vmods(p,c,R,h,b,M):
    # Nontrivial unit mu=2 in Q_3[sqrt(6)]; e=2 and residue degree one.
    Q=p**M; m=4
    E0=[[0]*m for _ in range(m)]
    for j in range(2):
        block=eye(2) if b[j]==0 else [[0,6],[1,0]]
        u=pow(2,h[j],Q)
        for i in range(2):
            for k in range(2):
                E0[2*j+i][2*j+k]=u*block[i][k]%Q
    out={}
    for k in range(1,m+1):
        v0=sum(sorted([h[0]+c,h[0]+c,h[1]+c,h[1]+c])[:k])
        subs=list(combinations(range(m),k))
        P={}; Rn={}; T={}
        for I in subs:
            for J in subs:
                P[I,J]=sm(R[0],I,J)%Q
                T[I,J]=sm(R[1],I,J)%Q
                if sum(i<2 for i in I)!=sum(j<2 for j in J): continue
                t=sum(h[i//2]+c for i in I)-v0
                assert t>=0
                if t<M: Rn[I,J]=sm(E0,I,J)*pow(p,t,Q)%Q
        for I in subs:
            for J in subs:
                out[k,I,J]=(v0,sum(P[I,K]*z*T[L,J] for (K,L),z in Rn.items())%Q)
    return out


def normalized_trial(rng,h,b):
    p=3; m=4; c=rng.randint(1,3)
    def U(pair):
        A=eye(m); A[pair[0]][pair[1]]=rng.randint(1,6)
        Ai=eye(m); Ai[pair[0]][pair[1]]=-A[pair[0]][pair[1]]
        return A,Ai
    A,Ai=U(rng.sample(range(m),2)); B,Bi=U(rng.sample(range(m),2))
    a=[rng.randint(0,c) for _ in range(m)]
    d=[rng.randint(0,c) for _ in range(m)]
    top_inv=mul([[p**(c-a[i]) if i==j else 0 for j in range(m)] for i in range(m)],Ai)
    bottom=mul(B,[[p**d[i] if i==j else 0 for j in range(m)] for i in range(m)])
    # Actual p^c N_L is top_inv * E * bottom.
    E=[[0]*m for _ in range(m)]
    for j in range(2):
        F=eye(2) if b[j]==0 else [[0,6],[1,0]]
        x=p**(h[j]+c)*2**h[j]
        for i in range(2):
            for k in range(2): E[2*j+i][2*j+k]=x*F[i][k]
    W=mul(mul(top_inv,E),bottom)
    M=2*m*c+m+1;q=p**M
    projected=vmods(p,c,(top_inv,bottom),h,b,M)
    periods=2*p**(M-1)
    shifted=vmods(p,c,(top_inv,bottom),[h[0]+periods,h[1]+periods],b,M)
    best=[10**9]*m
    for (k,I,J),(v,t) in projected.items():
        num=sm(W,I,J)
        assert num%p**v==0 and (num//p**v)%q==t
        assert shifted[k,I,J][0]==v+k*periods and shifted[k,I,J][1]==t
        best[k-1]=min(best[k-1],vp(t,p))
    assert all(x<=2*c*(i+1)+i+1 for i,x in enumerate(best))
    return len(projected),int(h[0]==h[1]),max(best)


def finite_quotients():
    # f=T-1, optional rescaling eta=(T-1)/2 gives c0=c=1, p=2.
    # L'/2L' submodules, with explicit integer bases of their preimages.
    T=([[2,0],[0,2]],[[1,0],[0,2]],[[2,0],[0,1]],[[1,0],[1,2]],[[1,0],[0,1]])
    trials=0
    for aim in range(13):
        via_full=set(); via_window=set()
        for a in range(17):
            E=[[0,2**(a+1)],[0,0]]
            for v in T:
                X=mul(E,v)
                z=det(v)
                Inv=scal([[v[1][1],-v[0][1]],[-v[1][0],v[0][0]]],Fraction(1,z))
                N=mul(Inv,X)
                assert min(vp(x,2) for row in N for x in row)>=0
                ans=min(vp(x,2) for row in N for x in row)
                if ans==aim:
                    via_full.add(a)
                    if abs(a+1-aim)<=1: via_window.add(a)
                trials+=1
        assert via_full==via_window and via_window
    return trials


def main():
    rng=Random(8991); total=ties=peak=0
    for i in range(36):
        h1=rng.randrange(96);h2=h1 if i%3==0 else rng.randrange(96)
        z,t,b=normalized_trial(rng,(h1,h2),(rng.randrange(2),rng.randrange(2)))
        total+=z;ties+=t;peak=max(peak,b)
    print(f"finite-precision Cauchy-Binet: {total} exact minors, {ties} equal-level panels, max stabilized offset {peak}")
    print(f"unit period shifts, including huge quotient exponents: PASS; finite-submodule window trials {finite_quotients()}")


if __name__=="__main__":
    main()

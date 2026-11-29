#!/usr/bin/env python3
"""Exact small verification of the winding aggregate and cut rank."""
from random import Random
from fractions import Fraction as F
from collections import defaultdict
import verify_factor_transparent_fault_frames as V
import verify_factor_clifford_winding as W

if not __debug__: raise RuntimeError("Run without -O")

def coord(B,v):
    x=V.coor(V.pivots(B),v)
    assert x is not None
    return x

def rows(A,x):
    return sum(((a&x).bit_count()&1)<<j for j,a in enumerate(A))

def gauss_marginal():
    rng=Random(218147)
    cnt=0
    for _ in range(100):
        n=rng.randrange(1,7);q=rng.randrange(1,5)
        a=[rng.randrange(4) for j in range(n)]
        b=[(i,j) for i in range(n) for j in range(i) if rng.getrandbits(1)]
        c=rng.randrange(4)
        def R(x):
            return (c+sum(k for i,k in enumerate(a) if x>>i&1)+
                    2*sum((x>>i&1) and (x>>j&1) for i,j in b))%4
        L=[rng.randrange(1<<n) for i in range(q)]
        K=V.kernel(L,n)
        k=len(K)
        B=K.copy()
        for e in V.eye(n):
            if V.coor(V.pivots(B),e) is None:B.append(e)
        P=[R(V.bv(B,x)) for x in range(1<<n)]
        target=[W.plus_sum(W.rot(W.ONE,2*R(x)) for x in range(1<<n) if rows(L,x)==z)
                for z in range(1<<q)]
        d=k
        phase=W.ONE
        while d:
            _,A,C=W.phase_polynomial(P,len(P).bit_length()-1)
            odds=[i for i in range(d) if A[i]%2]
            if odds:
                i=odds[0];f=1<<i;ao=A[i]
                phase=W.mul(phase,W.add(W.ONE,W.rot(W.ONE,2*ao)))
                P=[(v-ao*((P[x^f]-v-ao)%4//2))%4 for x,v in enumerate(P) if not x&f]
                d-=1
            else:
                pairs=[(i,j) for i,j in C if i<d and j<d]
                if pairs:
                    i,j=pairs[0];f=1<<i;g=1<<j
                    phase=W.scale(phase,2)
                    P=[(v+2*((P[x^f]-v)%4//2)*((P[x^g]-v)%4//2))%4
                       for x,v in enumerate(P) if not x&(f|g)]
                    d-=2
                else:break
        A1=[]
        out=[W.ZERO]*(1<<q)
        for x in range(1<<(n-k)):
            z=x<<d
            if any(P[z]!=P[z|(1<<j)] for j in range(d)):continue
            u=rows(L,V.bv(B[k:],x))
            out[u]=W.scale(W.rot(phase,2*P[z]),1<<d)
            A1.append(x)
        assert out==target
        if A1:
            s=A1[0];C=V.basis([x^s for x in A1])
            assert {x^s for x in V.subspace(C)}==set(A1)
            W.phase_polynomial([P[(x^s)<<d] for x in V.subspace(C)],len(C))
        cnt+=1
    return cnt

def rank5(A):
    if not A:return 0
    A=[r[:] for r in A]
    h=0
    for j in range(len(A[0])):
        pivot=next((i for i in range(h,len(A)) if A[i][j]%5),None)
        if pivot is None:continue
        A[h],A[pivot]=A[pivot],A[h]
        v=pow(A[h][j],-1,5)
        A[h]=[x*v%5 for x in A[h]]
        for i in range(h+1,len(A)):
            v=A[i][j]
            A[i]=[(x-v*y)%5 for x,y in zip(A[i],A[h])]
        h+=1
    return h

def trellis(B,a0,coeff,phase):
    n=len(coeff);D=len(B)
    full=(1<<n)-1
    width=[]
    stages=[]
    def Q(y):return phase(coord(B,y^a0))
    def polar(u,v):return ((Q(a0^u^v)-Q(a0^u)-Q(a0^v)+Q(a0))%4)//2
    for j in range(n+1):
        f=(1<<j)-1
        U=[V.bv(B,x) for x in V.kernel([sum((v>>i&1)<<k for k,v in enumerate(B))
                                      for i in range(j,n)],D)]
        Z=[V.bv(B,x) for x in V.kernel([sum((v>>i&1)<<k for k,v in enumerate(B))
                                      for i in range(j)],D)]
        C=U+Z
        for z in B:
            if V.coor(V.pivots(C),z) is None:C.append(z)
        q=len(U)+len(Z)
        def pmap(u,Z=Z):
            return sum(polar(u,z)<<i for i,z in enumerate(Z))
        L=V.pivots([pmap(u) for u in U])
        ps=V.pivots([v&f for v in B])
        def desc(z,C=C,q=q,U=U,pmap=pmap):
            x=coord(C,z^a0)
            return x>>q,pmap(V.bv(U,x&((1<<len(U))-1)))
        def rep(D,C=C,q=q,U=U,L=L):
            u,v=D
            key=V.coor(L,v)
            assert key is not None
            return a0^V.bv(C[q:],u)^V.bv(U,key)
        def extend(p,ps=ps,f=f):
            z=V.coor(ps,p^(a0&f))
            return None if z is None else a0^V.bv(B,z)
        stages.append((desc,rep,extend))
        w=D-q;c=len(L)
        width.append(w+c)
        M=[[0]*(1<<(n-j)) for i in range(1<<j)]
        for y in V.subspace(B):
            z=y^a0
            M[z&f][z>>j]=pow(2,Q(z),5)
        assert rank5(M)==1<<(w+c)
    C={(stages[0][0](a0),0):W.ONE}
    for j in range(n):
        A=defaultdict(lambda:W.ZERO)
        for (d,k),v in C.items():
            r=stages[j][1](d)
            for b in (0,1):
                pre=(r&((1<<j)-1))|(b<<j)
                s=stages[j+1][2](pre)
                if s is None:continue
                q=stages[j+1][0](s)
                t=stages[j+1][1](q)
                tn=(t&((2<<j)-1))|(s&~((2<<j)-1))
                rj=(k+coeff[j]*b)%8
                A[q,rj]=W.add(A[q,rj],W.rot(v,2*(Q(s)-Q(tn))))
        C=A
    ans=[W.ZERO]*8
    for (d,k),v in C.items():
        ans[k]=W.add(ans[k],W.rot(v,2*Q(stages[-1][1](d))))
    return width,ans

def cut_examples():
    rng=Random(218481)
    tries=0
    for _ in range(100):
        n=rng.randrange(1,8)
        a0=rng.randrange(1<<n)
        B=V.basis([rng.randrange(1<<n) for _ in range(rng.randrange(n+1))])
        d=len(B)
        p=[rng.randrange(4) for j in range(d)]
        E=[(i,j) for i in range(d) for j in range(i) if rng.getrandbits(1)]
        c=rng.randrange(4)
        def F(x):
            return (c+sum(v for j,v in enumerate(p) if x>>j&1)+
                    2*sum(x>>i&1 and x>>j&1 for i,j in E))%4
        z=[rng.choice((-1,1)) for j in range(n)]
        w,A=trellis(B,a0,z,F)
        B1=[W.ZERO]*8
        for j in range(1<<d):
            t=a0^V.bv(B,j)
            k=sum(x for i,x in enumerate(z) if t>>i&1)%8
            B1[k]=W.add(B1[k],W.rot(W.ONE,2*F(j)))
        assert A==B1 and w[0]==w[-1]==0
        tries+=1
    return tries

def reduction(steps):
    C=[]
    def cn(i,j):
        C.extend([("H",j),("G",i,j,4),("H",j)])
    for op,*q in steps:
        if op=="D":
            a,b,c=q
            C.extend([("G",a,b,2),("G",a,c,2)])
            cn(b,c);C.append(("G",a,c,-2));cn(b,c)
        elif op=="C":cn(*q)
        else:C.append((op,*q))
    return C

def display(C,S,w):
    A={S:W.ONE};h=0
    for op,i,*r in C:
        if op=="H":
            A=W.gate(A,"H",i,None,w>>h&1);h+=1
        elif op=="G":A=W.gate(A,"G",i,*r)
        else:A=W.gate(A,"X",i,None,0)
    return A,h

def paired_score(C,x,o):
    H=sum(g[0]=="H" for g in C)
    s=len({g[1] for g in C if g[0]=="H"})
    assert H-s>=0
    def path(j):
        a=x;p=k=0
        for op,i,*w in C:
            if op=="H":
                t=j>>k&1;k+=1
                p+=2*t*(a>>i&1)
                a=(a&~(1<<i))|(t<<i)
            elif op=="X":a^=1<<i
            else:
                z,w=w
                p+=(w//2)*(a>>i&1)*(a>>z&1)
        return a,p%4
    vals=[path(j) for j in range(1<<H)]
    bins=defaultdict(list)
    for d in range(1<<H):
        Q=[(u-v+2*(a>>o&1))%4 for j,(a,u) in enumerate(vals)
                             if a==(r:=vals[j^d])[0] for v in [r[1]]]
        if Q:
            assert len(Q)==1<<H
            bins[d]=W.gauss4(Q)
    assert len(bins)==1<<(H-s)
    return W.plus_sum(bins.values()),H,s

def bases():
    rng=Random(218916)
    tests=0;paths=0
    for _ in range(50):
        n=3;S=[]
        for j in range(rng.randrange(1,7)):
            op=rng.choice(("H","H","X","C","D"))
            k={"H":1,"X":1,"C":2,"D":3}[op]
            S.append((op,*rng.sample(range(n),k)))
        C=reduction(S);a=rng.randrange(8);o=rng.randrange(3)
        vals=V.cols(n,S,0)[a];h=sum(g[0]=="H" for g in S)
        v=F(sum(t*t*V.sgn(i&(1<<o)) for i,t in vals.items()),1<<h)
        A,H=display(C,a,0)
        z=W.plus_sum(W.scale(W.mul(t,W.conj(t)),V.sgn(i&(1<<o))) for i,t in A.items())
        assert z==(v*(1<<H),0,0,0)
        if H<=7:
            y,h1,s=paired_score(C,a,o)
            assert y==z and h1==H;paths+=1
        tests+=1
    return tests,paths

if __name__=="__main__":
    print("PASS kernel marginals",gauss_marginal(),"; cut ranks and all bins",cut_examples(),
          "; universal pair-phase literal/paired checks",bases())

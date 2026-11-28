#!/usr/bin/env python3
"""Exact modular rank/CRT/count checks for the residue descent."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, prod
from random import Random

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

def prime_divs(m):
    P=[]
    for p in range(2,m+1):
        if m%p==0 and not any(p%q==0 for q in P):P.append(p)
    return P
def primary(m,p):
    r=1
    while m%(r*p)==0:r*=p
    return r
def crt_projector(m,q):
    z=m//q
    return z*pow(z,-1,q)%m

def inverse(A,m):
    n=len(A)
    R=[[v%m for v in row]+[int(i==j) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        hit=next((j for j in range(i,n) if gcd(R[j][i],m)==1),None)
        if hit is None:return None
        R[i],R[hit]=R[hit],R[i]
        k=pow(R[i][i],-1,m)
        R[i]=[v*k%m for v in R[i]]
        for j in range(n):
            if j==i:continue
            a=R[j][i]
            R[j]=[(v-a*w)%m for v,w in zip(R[j],R[i])]
    assert all(R[i][j]==int(i==j) for i in range(n) for j in range(n))
    return [row[n:] for row in R]
def determinant(A):
    n=len(A)
    return sum((-1)**sum(p[i]>p[j] for j in range(n) for i in range(j))*
               prod(A[i][p[i]] for i in range(n)) for p in permutations(range(n)))

def matvec(a,B,m):
    return tuple(sum(v*row[j] for v,row in zip(a,B))%m for j in range(len(a)))
def inner(a,b):return sum(x*y for x,y in zip(a,b))

def rule(B,I,J,W,m,p):
    q=primary(m,p); e=crt_projector(m,q); s=len(I)
    A=[[B[u,v] for v in J] for u in I]
    Ainv=inverse(A,q)
    assert Ainv is not None
    assert all(sum(A[i][k]*Ainv[k][j] for k in range(s))%q==int(i==j)
               for i in range(s) for j in range(s))
    U={u:matvec([B.get((u,v),0) for v in J],Ainv,q) for u in W}
    V={u:tuple(B.get((v,u),0)%q for v in I) for u in W}
    def f(u):return U[u]+V[u]
    def d(u,v):return inner(U[u],V[v])%q
    def S(a,b):
        if p>2:return (inner(a[:s],b[s:])+inner(b[:s],a[s:]))*pow(2,-1,q)%q
        if a>b:a,b=b,a
        return inner(a[:s],b[s:])%q
    R={}; N={}; graph=set(); rare=set()
    for u,v in combinations(W,2):
        if u[0]==v[0]:continue
        b=B.get((u,v),0)
        m1=(b-d(u,v))%p; m2=(b-d(v,u))%p
        assert (inverse([[B.get((x,y),0) for y in J+[v]]
                        for x in I+[u]],p) is not None)==bool(m1)
        assert (inverse([[B.get((x,y),0) for y in J+[u]]
                        for x in I+[v]],p) is not None)==bool(m2)
        if m1 or m2:graph.add((u,v))
        sym=S(f(u),f(v)); w=(b-e*sym)%m
        t=e*(w%q)%m if w%p else 0
        if t:rare.add((u,v))
        v1=(w-t)%m; assert v1%p==0
        R[u,v]=R[v,u]=t
        N[u,v]=N[v,u]=v1//p
        assert (e*sym+t+p*N[u,v]-b)%m==0
        for a in prime_divs(m):
            qa=primary(m,a)
            if a!=p:assert t%qa==0 and e*sym%qa==0 and p*N[u,v]%qa==b%qa
    assert rare<=graph
    def pairs(values):
        C=Counter(f(u) for u in values)
        residues=sorted((a,x%(2*q)) for a,x in C.items())
        cphase=0
        for i,(a,x) in enumerate(residues):
            cphase+=S(a,a)*x*(x-1)//2
            cphase+=sum(S(a,b)*x*y for b,y in residues[i+1:])
        assert (cphase-sum(S(f(u),f(v)) for u,v in combinations(values,2)))%q==0
        if p>2:
            su=[sum(U[u][j] for u in values)%q for j in range(s)]
            sv=[sum(V[u][j] for u in values)%q for j in range(s)]
            h=sum(inner(U[u],V[u]) for u in values)%q
            assert (cphase-pow(2,-1,q)*(inner(su,sv)-h))%q==0
        return e*cphase%m
    return R,N,pairs,rare

def witness(B,types,p,rng):
    n=len(types)
    good=[(u,v) for u in types for v in types if u[0]!=v[0] and B[u,v]%p]
    if not good or rng.randrange(5)==0:return [],[]
    u,v=rng.choice(good); I,J=[u],[v]
    if rng.randrange(3)==0:
        opts=[(a,b) for a,b in good if len({u[0],v[0],a[0],b[0]})==4 and
               inverse([[B[x,y] for y in J+[b]] for x in I+[a]],p) is not None]
        if opts:
            a,b=rng.choice(opts); I.append(a);J.append(b)
    return I,J

def descent_checks(rng):
    total=asym=nonunit=0; branches=0
    mods=[2,3,4,6,8,9,10,12,15,18,20,24,30,36]
    for it in range(98):
        m=mods[it%len(mods)]
        p=rng.choice(prime_divs(m)); q=primary(m,p)
        n=5 if it%4 else 6
        T=[(i,v) for i in range(n) for v in range(3)]
        B={}
        for x,y in combinations(T,2):
            a=0 if x[0]==y[0] or not x[1] or not y[1] else rng.randrange(m)
            B[x,y]=B[y,x]=a
        types=[u for u in T if u[1]]
        I,J=witness(B,types,p,rng); used={u[0] for u in I+J}
        if I and gcd(determinant([[B[u,v] for v in J] for u in I]),m)!=1:nonunit+=1
        W=[u for u in T if u[0] not in used]
        vals=[[u for u in W if u[0]==i] for i in range(n) if i not in used]
        R,N,count,rare=rule(B,I,J,W,m,p)
        branches+=bool(I); asym+=len(rare)
        lower=m//p
        # Distinct levels may choose a different primary component.
        if lower>1:
            p2=prime_divs(lower)[-1]
            R2,N2,count2,_=rule(N,[],[],W,lower,p2)
        for x in product(*vals):
            base=sum(B[u,v] for u,v in combinations(x,2))%m
            mid=sum(R[u,v] for u,v in combinations(x,2))
            sub=sum(N[u,v] for u,v in combinations(x,2))
            assert (base-count(x)-mid-p*sub)%m==0
            if lower>1:
                sub2=sum(R2[u,v]+p2*N2[u,v] for u,v in combinations(x,2))
                assert (base-count(x)-mid-p*(count2(x)+sub2))%m==0
            total+=1
    assert nonunit>0 and asym>0 and branches>0
    return total,nonunit,branches,asym

def normsq(W,m):
    # Exact norm of sum W[j] zeta_m^j for the four small cyclotomic fields.
    if m==2:return (W[0]-W[1])**2
    if m==3:
        a=W[0]-W[2]; b=W[1]-W[2]
        return a*a+b*b-a*b
    if m==4:return (W[0]-W[2])**2+(W[1]-W[3])**2
    if m==6:
        a=(W[0]-W[2]-W[3]+W[5]); b=(W[1]+W[2]-W[4]-W[5])
        return a*a+b*b+a*b
    raise ValueError(m)

def char_rank_checks(rng):
    N=0; N2=0
    for m,c2 in ((2,F(0)),(3,F(1,4)),(4,F(1,2)),(6,F(3,4))):
        assert (m-1)**2*c2**(m**3)<=F(1,4)
        for p in prime_divs(m):
            for r in (1,2,3,4):
                for _ in range(8):
                    while inverse(A:=[[rng.randrange(m) for j in range(r)]
                                        for i in range(r)],p) is None:pass
                    n1=r+rng.randrange(2); n2=r+rng.randrange(2)
                    B=[row+[rng.randrange(m) for _ in range(n2-r)] for row in A]
                    B+= [[rng.randrange(m) for _ in range(n2)] for _ in range(n1-r)]
                    s=[rng.randrange(m) for _ in range(n1)]; t=[rng.randrange(m) for _ in range(n2)]
                    V=list(product((0,1),repeat=n2)); U=list(product((0,1),repeat=n1))
                    for tail in product((0,1),repeat=n2-r):
                        words={tuple((inner(B[i],z+tail)+s[i])%m for i in range(r))
                               for z in product((0,1),repeat=r)}
                        assert len(words)==1<<r
                    W=[F(0)]*m
                    for x,y in product(U,V):
                        e=(sum(x[i]*inner(B[i],y) for i in range(n1))+inner(s,x)+inner(t,y))%m
                        W[e]+=F(1,len(U)*len(V))
                    assert normsq(W,m)**(m**3)<=F(3,4)**(2*r)
                    N2+=gcd(determinant(A),m)!=1
                    N+=1
    assert N2>0
    return N,N2

def addvec(a,b,m):return tuple((x+y)%m for x,y in zip(a,b))
def negvec(a,m):return tuple(-x%m for x in a)
def conv(A,B,m):
    Z=defaultdict(F)
    for x,p in A.items():
        for y,q in B.items():Z[addvec(x,y,m)]+=p*q
    return dict(Z)
def diffs(A,t,m):
    N={negvec(x,m):p for x,p in A.items()}
    C=conv(A,N,m)
    R={tuple(0 for _ in next(iter(A))):F(1)}
    for _ in range(t):R=conv(R,C,m)
    return R

def box_checks(rng):
    M=0
    K=3
    for m in (3,4,6):
        for _ in range(7):
            # One categorical left block, two on the right.
            A=[[(0,0),(1,0),(0,1)] for _ in range(3)]
            P=[]
            for i in range(3):
                w=[rng.randrange(1,10) for _ in range(3)]
                P.append([F(a,sum(w)) for a in w])
            table=[[rng.randrange(m) for _ in range(4)] for _ in range(2)]
            B=lambda x,y:sum(a*inner(row,y) for a,row in zip(x,table))%m
            Loc=[[rng.randrange(m) for _ in range(3)] for _ in range(3)]
            within=[[rng.randrange(m) for _ in range(3)] for _ in range(3)]
            W=[F(0)]*m
            X=dict(zip(A[0],P[0]))
            Y={A[1][j]+A[2][k]:P[1][j]*P[2][k] for j,k in product(range(3),repeat=2)}
            for i,j,k in product(range(3),repeat=3):
                a=(B(A[0][i],A[1][j]+A[2][k])+Loc[0][i]+Loc[1][j]+
                   Loc[2][k]+within[j][k])%m
                W[a]+=P[0][i]*P[1][j]*P[2][k]
            def char_y(y):
                R=[F(0)]*m
                for x,p in X.items():R[B(x,y)]+=p
                return normsq(R,m)
            Y1=diffs(Y,1,m); YK=diffs(Y,K,m)
            a=sum(p*char_y(y) for y,p in Y1.items())
            b=sum(p*char_y(y) for y,p in YK.items())
            c=sum(p*char_y(y)**K for y,p in YK.items())
            assert normsq(W,m)**2<=a and a**K<=b and b**K<=c
            M+=1
    return M

def count_wrap_checks(rng):
    for q in (2,4,8,3,9,5,25):
        s=2
        A=[tuple(rng.randrange(q) for _ in range(2*s)) for _ in range(7)]
        S=lambda a,b:inner(min(a,b)[:s],max(a,b)[s:])%q
        vals=[rng.choice(A) for _ in range(100)]
        z=sum(S(a,b) for a,b in combinations(vals,2))%q
        C=sorted((a,n%(2*q)) for a,n in Counter(vals).items())
        v=sum(S(a,a)*u*(u-1)//2+sum(S(a,b)*u*w for b,w in C[i+1:])
              for i,(a,u) in enumerate(C))
        assert v%q==z

def allsets(S):
    S=list(S)
    for k in range(len(S)+1):yield from combinations(S,k)

def merged_fiber_checks(rng):
    # Exact group-algebra counts, before substituting a root of unity.
    # Explicitly includes each support restriction, auxiliary count
    # lookup and the descendant's phase exponent in the reconstructed table.
    records=0; calls=0
    for m,p in ((4,2),(6,2),(6,3),(8,2),(9,3),(10,5),(12,2),(15,5)):
        T=[(i,v) for i in range(4) for v in range(3)]
        B={}
        for x,y in combinations(T,2):
            a=0 if x[0]==y[0] or not x[1] or not y[1] else rng.randrange(m)
            B[x,y]=B[y,x]=a
        types=[u for u in T if u[1]]
        R,N,count,rare=rule(B,[],[],T,m,p)
        p2=prime_divs(m//p)[0]
        R2,N2,count2,_=rule(N,[],[],T,m//p,p2)
        lov={u:rng.randrange(m) for u in T}
        tags={u:(rng.randrange(5),rng.randrange(8)) for u in T}
        P={}
        for j in range(4):
            W=[rng.randrange(1,5) for _ in range(3)]
            for x,w in enumerate(W):P[j,x]=F(w,sum(W))
        def lab(word):return (sum(tags[u][0] for u in word)%5,sum(tags[u][1] for u in word)%8)
        direct=defaultdict(F); events=[]
        for word in product(*[[u for u in T if u[0]==i] for i in range(4)]):
            ex=(sum(lov[u] for u in word)+sum(B[u,v] for u,v in combinations(word,2)))%m
            prob=prod(P[u] for u in word)
            direct[lab(word),ex]+=prob
            ex2=count2(word)+sum(R2[u,v]+p2*N2[u,v] for u,v in combinations(word,2))
            exp=(sum(lov[u] for u in word)+count(word)+p*ex2)%m
            events.append((set(word),lab(word),exp,prob))
            records+=1
        out=defaultdict(F)
        for S in allsets(types):
            if len({u[0] for u in S})!=len(S):continue
            coeff=defaultdict(int)
            for A in allsets(S):
                ex=sum(R[u,v] for u,v in combinations(A,2))%m
                coeff[ex]+=(-1)**(len(S)-len(A))
            if not any(coeff.values()):continue
            for word,b,exp,prob in events:
                if set(S)<=word:
                    for e,a in coeff.items():
                        if a:out[b,(exp+e)%m]+=prob*a
            calls+=1
        assert all(out[k]==direct[k] for k in set(out)|set(direct))
    return records,calls

def checks():
    rng=Random(947013)
    words,nonunit,choices,rare=descent_checks(rng)
    chars,nonunit_char=char_rank_checks(rng)
    box=box_checks(rng); count_wrap_checks(rng)
    rec,calls=merged_fiber_checks(rng)
    print("PASS:",words,"residue-descent words;",choices,"nonempty lifts;",
          nonunit,"nonunit full-modulus pivots;",rare,"rare entries;",
          chars,"exact conditional characters;",nonunit_char,"nonunit character minors;",
          box,"odd/composite Jensen boxes;",rec,"merged words",calls,
          "typed support conditions; wrapped counts exact.")

if __name__=="__main__":
    checks()

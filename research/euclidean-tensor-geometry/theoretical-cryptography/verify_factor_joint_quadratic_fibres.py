"""Exact replay for half-isotropic reduction and joint mod-eight Gauss sums."""
from itertools import combinations, product
from random import Random
from verify_factor_path_gowers_acceptance import root, zsum, ze
if not __debug__:
    raise RuntimeError("Run without -O.")
rng=Random(90611)
zero=(0,0,0,0)


def par(x):
    return x.bit_count()&1


def basis(vecs):
    x={}
    out=[]
    for a in vecs:
        r=a
        while r:
            i=r.bit_length()-1
            if i not in x:
                x[i]=r
                out.append(a)
                break
            r^=x[i]
    return out


def lin(x,C):
    z=0
    for i,t in enumerate(C):
        if x>>i&1:
            z^=t
    return z


def span(C):
    return {lin(x,C) for x in range(1<<len(C))}


def action(A,x):
    return sum(par(row&x)<<i for i,row in enumerate(A))


def bfun(B,x,y):
    return par(action(B,x)&y)


def pull(B,C):
    return [sum(bfun(B,u,v)<<j for j,v in enumerate(C)) for u in C]


def allspaces(n):
    # Unique row-echelon bases.
    for k in range(n+1):
        for piv in combinations(range(n),k):
            fields=[(i,j) for i,p in enumerate(piv) for j in range(p+1,n)
                    if j not in piv]
            for z in range(1<<len(fields)):
                U=[1<<p for p in piv]
                for e,(i,j) in enumerate(fields):
                    U[i]|=((z>>e)&1)<<j
                yield U


def isotropic(B,U):
    return all(not bfun(B,u,v) for u,v in product(U,repeat=2))


def intertwines(A,C):
    V=span(C)
    return all(action(a,x) in V for a in A for x in C)


def half_exists(A,B):
    return any(len(U)*2==len(B) and isotropic(B,U) and intertwines(A,U)
               for U in allspaces(len(B)))


def quotient(A,B,S):
    n=len(B)
    I=[x for x in range(1<<n) if all(not bfun(B,x,s) for s in S)]
    sb=basis(S)
    C=basis(sb+I)[len(sb):]
    F=basis(sb+C)
    inds={lin(x,F):x>>len(sb) for x in range(1<<len(F))}
    out=[]
    for a in A:
        # Action rows over the quotient basis.
        cs=[inds[action(a,c)] for c in C]
        out.append([sum(((c>>i)&1)<<j for j,c in enumerate(cs)) for i in range(len(C))])
    return out,pull(B,C)


def algebra_cases():
    # Fixed-field irreducible simple and two differently scaled copies.
    A1=[(2,3)]
    B1=(1,2)
    assert not half_exists(A1,B1)
    A2=[(2,3,8,12)]
    B2=(1,2,8,12)
    iv=[x for x in allspaces(4) if len(x)==2 and isotropic(B2,x) and intertwines(A2,x)]
    assert len(iv)==1
    # In F4, square root of the inverse of C is C (order three).
    assert any(span(x)=={0,9,14,7} for x in iv)
    # Non-semisimple self-adjoint nilpotent, whose image is peeled.
    BN=(2,1)
    AN=[(2,0)]
    S=[1]
    assert half_exists(AN,BN)
    assert quotient(AN,BN,S)==([[]],[])
    assert not any(len(U)==1 and U!=S and isotropic(BN,U) and intertwines(AN,U)
                   for U in allspaces(2))
    # A nonself-dual exchanged pair. A_i=diag(P_i,P_i^T).
    BB=[1<<((i+3)%6) for i in range(6)]
    AA=[]
    for i,j in ((0,1),(1,2),(2,0)):
        rows=[0]*6
        rows[i]=1<<j
        rows[j+3]=1<<(i+3)
        AA.append(rows)
    SU=[1,2,4]
    assert isotropic(BB,SU) and intertwines(AA,SU)
    assert half_exists(AA,BB)
    assert quotient(AA,BB,SU)==([[],[],[]],[])
    # Test arbitrary isotropic peels for random symmetric tuples after
    # comparing invariant-Lagrangian and ordinary simultaneous isotropy.
    cnt=0
    for n in (2,4):
        Q=[1<<((i+n//2)%n) for i in range(n)]
        for z in range(32):
            M=[Q]
            A=[]
            for j in range(rng.randrange(0,4)):
                F=[0]*n
                for i in range(n):
                    for k in range(i,n):
                        c=rng.randrange(2)
                        F[i]|=c<<k
                        if i!=k:
                            F[k]|=c<<i
                M.append(F)
                A.append([F[(i+n//2)%n] for i in range(n)])
            yes=half_exists(A,Q)
            assert yes==any(len(S)*2==n and all(isotropic(F,S) for F in M)
                            for S in allspaces(n))
            for S in allspaces(n):
                if S and isotropic(Q,S) and intertwines(A,S):
                    a,b=quotient(A,Q,S)
                    assert half_exists(a,b)==yes
                    cnt+=1
    return cnt


def masks(n,r):
    return [sum(1<<i for i in x) for x in combinations(range(n),r)]


def phase_gen(n):
    P={}
    for j in (1,2,3):
        for w in masks(n,j):
            P[w]=rng.randrange(8>>(j-1))<<(j-1)
    P[0]=rng.randrange(8)
    return lambda x:sum(v for w,v in P.items() if x&w==w)%8


def fibre_gen(a,b):
    h=phase_gen(b)
    qq=[(s,2*rng.randrange(4)) for s in masks(a,1)]
    qq += [(s,4*rng.randrange(2)) for s in masks(a,2)]
    freq=[[(s,rng.randrange(2)) for j in (0,1,2) for s in masks(b,j)]
          for _ in range(a)]
    Q=lambda x:sum(v for w,v in qq if x&w==w)%8
    pi=lambda y:sum((sum(v for w,v in t if y&w==w)%2)<<i
                    for i,t in enumerate(freq))
    PP=lambda x,y:(h(y)+Q(x)+4*par(x&pi(y)))%8
    return PP,h,Q,pi


def linear_change(n):
    b=[1<<i for i in range(n)]
    for _ in range(n*3):
        a,c=rng.sample(range(n),2)
        b[a]^=b[c]
    return b


def pair_check(n,a,b):
    # a,b are the two fibre dimensions, not assumed equal.
    P,p0,pq,pi=fibre_gen(a,n-a)
    F,f0,fq,phi=fibre_gen(b,n-b)
    A,B=linear_change(n),linear_change(n)
    def ip(l,r):
        return par(lin(l,A)&lin(r,B))
    U=1<<a
    VV=1<<b
    def Q(w):
        x,u=w&(U-1),w>>a
        return ((pq(x)-fq(u)+4*ip(x,u))%8)//2

    def beta(x,y):
        return (Q(x^y)-Q(x)-Q(y))//2%2

    k=a+b
    K=basis(w for w in range(1<<k)
            if all(not beta(w,1<<i) for i in range(k)))
    E=basis(K+[1<<i for i in range(k)])[len(K):]
    Ef=sorted(span(E))
    assert all(Q(x)%2==0 for x in span(K))
    G=zsum(root(2*Q(w)) for w in Ef)
    assert G[1]==G[3]==0 and sum(x*x for x in G)==1<<len(E)
    directly=[]
    reduced=[]
    for y,v in product(range(1<<(n-a)),range(1<<(n-b))):
        H=(p0(y)-f0(v)+4*ip(y<<a,v<<b))%8
        sx=pi(y)^sum(ip(1<<i,v<<b)<<i for i in range(a))
        su=phi(v)^sum(ip(y<<a,1<<i)<<i for i in range(b))
        L=sx|(su<<a)
        direct=zsum(root(P(x,y)-F(u,v)+4*ip(x|(y<<a),u|(v<<b)))
                    for x,u in product(range(U),range(VV)))
        estimate=zero
        good=all(2*par(L&w)==Q(w) for w in K)
        if good:
            es=[x for x in Ef if all(beta(x,h)==par(L&h) for h in E)]
            assert len(es)==1
            estimate=tuple(t<<len(K) for t in ze(G,H-2*Q(es[0])))
        # Independent Walsh indicator sum, with the quadratic frequency.
        signed=sum((-1)**(par(L&w)^((Q(w)//2)%2)) for w in span(K))
        assert signed==(1<<len(K))*good
        assert estimate==direct
        directly.append(direct)
        reduced.append(estimate)
    assert zsum(directly)==zsum(reduced)
    return len(E),len(directly)


def large_rank():
    for m in (6,12,18,24):
        side=[0]*m
        for i in range(0,m,2):
            side[i]=1<<(i+1)
            side[i+1]=(1<<(i+1))|(1<<i)
        assert len(basis(side))==m
        J=[(1<<i)|(1<<(i+m)) for i in range(m)]
        J += [(1<<i)|(w<<m) for i,w in enumerate(side)]
        assert len(basis(J))==2*m


if __name__=="__main__":
    print("binary simultaneous-isotropy peel checks:",algebra_cases())
    tests=[pair_check(n,rng.randrange(1,n),rng.randrange(1,n))
           for n in (2,3,4,5) for _ in range(12)]
    print("exact joint Gaussian phase instances/frequency slices:",
          len(tests),sum(y for _,y in tests))
    print("joint rank range:", min(x for x,_ in tests), max(x for x,_ in tests))
    large_rank()
    print("PASS constructive and joint quadratic fibres")

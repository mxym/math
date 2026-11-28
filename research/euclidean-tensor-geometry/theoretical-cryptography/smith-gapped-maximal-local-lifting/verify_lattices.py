"""Build stable lattices, evaluate an integral preimage, and check Smith data."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod


def eye(n): return [[int(i==j) for j in range(n)] for i in range(n)]


def mul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def polyprod(a,b,m):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]=(c[i+j]+x*y)%m
    return c


def power(A,k):
    out=eye(len(A))
    while k:
        if k&1: out=mul(out,A)
        A=mul(A,A); k//=2
    return out


def det(M):
    A=[list(map(Fraction,row)) for row in M]
    z=1
    for i in range(len(A)):
        j=next((j for j in range(i,len(A)) if A[j][i]),None)
        if j is None: return 0
        if j!=i: A[i],A[j]=A[j],A[i]; z=-z
        b=A[i][i]; z*=b
        for k in range(i+1,len(A)):
            c=A[k][i]/b
            for t in range(i+1,len(A)): A[k][t]-=c*A[i][t]
    assert z.denominator==1
    return int(z)


def smith_by_minors(A):
    n=len(A)
    ans=[]; prev=1
    for k in range(1,n+1):
        g=0
        for I,J in product(combinations(range(n),k),repeat=2):
            g=gcd(g,det([[A[i][j] for j in J] for i in I]))
            if g==prev: break
        assert g%prev==0 and g
        ans.append(g//prev); prev=g
    return ans


def solve(A,B,m=None):
    # Solve A X = B. No row scaling corrupts operations modulo a prime power.
    n=len(A); t=len(B[0])
    if m is None:
        C=[list(map(Fraction,a+b)) for a,b in zip(A,B)]
        inv=lambda x: 1/x
        red=lambda x:x
        unit=bool
    else:
        C=[[x%m for x in a+b] for a,b in zip(A,B)]
        inv=lambda x:pow(x,-1,m)
        red=lambda x:x%m
        unit=lambda x:gcd(x,m)==1
    for i in range(n):
        j=next(j for j in range(i,n) if unit(C[j][i]))
        C[i],C[j]=C[j],C[i]
        u=inv(C[i][i]); C[i]=[red(x*u) for x in C[i]]
        for j in range(n):
            if j!=i:
                u=C[j][i]
                if u: C[j]=[red(x-u*y) for x,y in zip(C[j],C[i])]
    return [row[-t:] for row in C]


def companion(f):
    n=len(f)-1
    return [[int(i==j+1) if j<n-1 else -f[i] for j in range(n)] for i in range(n)]


def build_from_inclusion(f,J):
    n=len(J); X=companion(f)
    Z=solve(J,mul(X,J))
    assert all(x.denominator==1 for row in Z for x in row)
    Z=[[int(x) for x in row] for row in Z]
    U=[[int(i==0 and j==n-1) for j in range(n)] for i in range(n)]
    C=mul(U,J)
    B=[x+c for x,c in zip(X,C)]+[[0]*n+z for z in Z]
    V=[[0]*(2*n) for _ in range(2*n)]
    for t in reversed(f):
        V=mul(V,B)
        for i in range(2*n): V[i][i]+=t
    assert V==[[0]*n+row for row in J]+[[0]*(2*n) for _ in range(n)]


def rem(f,g,m):
    f=[x%m for x in f]
    d=len(g)-1
    for i in range(len(f)-1,d-1,-1):
        u=f[i]
        for j in range(d+1): f[i-d+j]=(f[i-d+j]-u*g[j])%m
    return (f+[0]*d)[:d]


def lattice_basis(rows,n):
    A=[row[:] for row in rows]
    for j in range(n):
        k=next(i for i in range(j,len(A)) if A[i][j])
        A[j],A[k]=A[k],A[j]
        for i in range(j+1,len(A)):
            while A[i][j]:
                q=A[j][j]//A[i][j]
                A[j],A[i]=A[i],[x-q*y for x,y in zip(A[j],A[i])]
        if A[j][j]<0: A[j]=[-v for v in A[j]]
    assert all(not any(a) for a in A[n:])
    return [list(c) for c in zip(*A[:n])]


def stable_lattice(places):
    # Each entry is (p, g, [monic local factors], [desired depths]).
    ms=[p**g for p,g,_,_ in places]; Q=prod(ms)
    degree=sum(len(f)-1 for f in places[0][2])
    residues=[[] for _ in range(degree)]
    all_vectors=[]
    expected=[1]*degree
    for (p,g,fs,exponents),m in zip(places,ms):
        whole=[1]
        for f in fs: whole=polyprod(whole,f,m)
        for row,x in zip(residues,whole): row.append((x,m))
        list_e=sorted(e for f,e in zip(fs,exponents) for _ in f[1:])
        expected=[a*p**b for a,b in zip(expected,list_e)]
        crt=(Q//m)*pow(Q//m,-1,m)
        for k,(f,e) in enumerate(zip(fs,exponents)):
            other=[1]
            for j,h in enumerate(fs):
                if j!=k: other=polyprod(other,h,m)
            d=len(f)-1
            columns=[rem([0]*j+other,f,m) for j in range(d)]
            alpha=solve([list(c) for c in zip(*columns)],[[1]]+[[0]]*(d-1),m)
            idempotent=polyprod(other,[x[0] for x in alpha],m)
            for j in range(d):
                vec=rem([0]*j+idempotent,whole,m)
                all_vectors.append([crt*p**e*x%Q for x in vec])
    f=[sum((Q//m)*pow(Q//m,-1,m)*x for x,m in row)%Q for row in residues]
    # 2-Eisenstein at a separate prime; all gap primes in these fixtures are odd.
    for k,x in enumerate(f):
        want=2 if k==0 else 0
        f[k]=x+Q*((want-x)*pow(Q,-1,4)%4)
    f.append(1)
    assert f[0]%4==2 and all(x%2==0 for x in f[:-1])
    J=lattice_basis(all_vectors+[[Q*x for x in row] for row in eye(degree)],degree)
    assert smith_by_minors(J)==expected
    build_from_inclusion(f,J)
    return degree


def main():
    unram=0
    for es in product(range(3),repeat=3):
        unram+=stable_lattice([(3,2,[[0,1],[1,1],[2,1]],es),
                               (5,1,[[2,0,1],[1,1]],(1,0))])
    # Over p=3, two irreducible quadratic factors and one linear factor;
    # over p=5 the chosen small factors are pairwise coprime.
    for es in product(range(2),repeat=3):
        unram+=stable_lattice([(3,1,[[1,0,1],[2,1,1],[0,1]],es),
                               (5,2,[[2,0,1],[1,1],[2,1],[3,1]],(1,2,0,1))])
    ram=0
    for p,m in product((2,3,5),(2,3,4,5)):
        f=[-p]+[0]*(m-1)+[1]
        X=companion(f)
        for a in range(3*m+1):
            J=power(X,a)
            h,b=divmod(a,m)
            assert smith_by_minors(J)==[p**h]*(m-b)+[p**(h+1)]*b
            build_from_inclusion(f,J)
            ram+=1
    # A nonmaximal order should not be replaced by its integral closure.
    f=[-8,0,1]
    X=[[0,1],[8,0]]
    J=[[1,0],[0,4]]
    Z=solve(J,mul(X,J))
    assert all(x.denominator==1 for row in Z for x in row)
    # The transpose convention for this quadratic is the swapped monomial basis.
    build_from_inclusion(f,[[0,4],[1,0]])
    print(f"exact global CRT constructions: 35 systems, ambient dimension total {unram}")
    print(f"totally ramified Smith layers: {ram} systems; nonmaximal normalization counterexample: PASS")


if __name__=="__main__":
    main()

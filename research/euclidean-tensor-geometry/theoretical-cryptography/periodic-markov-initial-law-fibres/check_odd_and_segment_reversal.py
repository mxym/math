"""Independent exact tests of the odd transform and segment reversal."""
from itertools import product
from collections import defaultdict
from fractions import Fraction as F
from sympy import Matrix, Poly, chebyshevu, symbols, zeros

x=symbols('x')
for k in range(1,55):
    left=sum((Poly(chebyshevu(2*j,x),x) for j in range(k)),Poly(0,x))
    assert left==Poly(chebyshevu(k-1,x),x)**2
print("Odd sine boundary identities:",54)

def M(rows):
    return Matrix([[F(y,sum(row)) for y in row] for row in rows])

def odd(A,k):
    return sum([A**(2*i+1) for i in range(k)],zeros(A.rows))

def revtest(U,V):
    k,m=U.rows,V.rows
    B=zeros(k+m)
    B[:k,k:]=U
    B[k:,:k]=V
    N=(B.T-Matrix.eye(B.rows)).nullspace()
    assert len(N)==1
    pi=N[0]/sum(N[0])
    D=Matrix.diag(*pi)
    rev=D*B==B.T*D
    for s in range(1,17):
        C=odd(B,s)
        assert (D*C==C.T*D)==rev
    return rev

rev = 0; n=0
for p,q,r,s in product((1,2,3),repeat=4):
    U=M([[p,5-p],[q,5-q]]); V=M([[r,5-r],[s,5-s]])
    rev+=revtest(U,V); n+=1
# A nonminimal period presented as two classes is not admissible:
# on a four-cycle the odd transform can erase the non-real peripheral roots.
Z=Matrix(4,4,lambda i,j:int(j==(i+1)%4))
assert Z!=Z.T and odd(Z,2)==odd(Z,2).T
print("Bipartite kernels / transforms / reversible cases / peripheral failure:", n,16*n,rev,1)

def integrate_segments(T,k,a):
    # A-start and B-start of a bipartite composite chain. A word is
    # (x,x), B word is (y). Distinct original labels belong to each
    # component. The composite bridge law is doubly stochastic.
    z={((),i):F(1,2) for i in range(2)}
    for j in range(2*k):
        nxt=defaultdict(F)
        for (w,i),p in z.items():
            seg=(i,4+i) if (j+a)%2==0 else (2+i,)
            w=tuple(sorted(w+seg))
            if j+1==2*k: nxt[w,0]+=p
            else:
                K=T if (j+a)%2==0 else list(zip(*T))
                for t in range(2): nxt[w,t]+=p*K[i][t]
        z=nxt
    return z

n=0
for p in range(1,12):
    T=[[F(p,12),F(12-p,12)],[F(12-p,12),F(p,12)]]
    for k in range(1,9):
        assert integrate_segments(T,k,0)==integrate_segments(T,k,1)
        n+=1
print("Whole segment reversal count laws:",n)

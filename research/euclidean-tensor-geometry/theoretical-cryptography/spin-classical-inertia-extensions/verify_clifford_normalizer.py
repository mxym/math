from itertools import permutations, product
from random import Random

def identity(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def tr(M):return tuple(zip(*M))
def scale(c,M):return tuple(tuple(c*x%4 for x in r) for r in M)
def mm(X,Y):return tuple(tuple(sum(a*b for a,b in zip(x,y))%4 for y in tr(Y)) for x in X)
def plus(X,Y):return tuple(tuple((a+b)%4 for a,b in zip(x,y)) for x,y in zip(X,Y))
def diag(xs):return tuple(tuple(x if i==j else 0 for j in range(len(xs))) for i,x in enumerate(xs))
def det(P):
    n=len(P)
    return sum((-1)**sum(s[i]>s[j] for i in range(n) for j in range(i+1,n)) *
        prod(P[i][x] for i,x in enumerate(s)) for s in permutations(range(n)))%4
def prod(xs):
    r=1
    for x in xs:r*=x
    return r
def inv(P):
    d=det(P);n=len(P);assert d&1
    return tuple(tuple(d*(-1)**(i+j)*det(tuple(tuple(P[r][s] for s in range(n) if s!=i)
        for r in range(n) if r!=j))%4 for j in range(n)) for i in range(n))
def wedge(A):
    n=len(A); cols=tuple(tuple(i for i in range(n) if x>>i&1) for x in range(1<<n))
    return tuple(tuple(det(tuple(tuple(A[i][j] for j in v) for i in u)) if len(u)==len(v) else 0
                 for v in cols) for u in cols)
def fermion(n,i,cre):
    b=1<<i; D=1<<n
    return tuple(tuple((-1)**(s&(b-1)).bit_count()%4 if not bool(s&b)==cre and t==s^b else 0
                for s in range(D)) for t in range(D))
def spinor_swap(n,odd):
    # q=-u^2+sum e_i f_i in the odd case. Inside C^0 the
    # generators u e_i, u f_i act by creation and annihilation.
    I=identity(1<<n); root=[]; W=I
    for i in range(n):
        E=fermion(n,i,True);F=fermion(n,i,False)
        assert plus(mm(E,F),mm(F,E))==I
        W1=plus(E,scale(-1,F)); assert mm(W1,W1)==scale(-1,I)
        root.append(W1); W=mm(W,W1)
    if odd and n%2:W=scale(-1,W)
    rev=I
    for H in reversed(root):
        # Reversion fixes e_i,f_i and negates u e_i,u f_i.
        rev=mm(rev,scale(-1,H) if odd and n%2 else H)
    if odd and n%2:rev=scale(-1,rev)
    assert mm(rev,W)==I and mm(W,rev)==I
    return W,rev

rng=Random(20261129);count=0
for n,odd in ((2,False),(2,True),(3,True),(4,False),(4,True),(5,True)):
    W,Wi=spinor_swap(n,odd);I=identity(1<<n)
    for _ in range(10 if n<5 else 4):
        a=identity(n)
        for j in range(12):
            i,j=rng.sample(range(n),2)
            b=[list(row) for row in identity(n)]
            b[i][j]=rng.randrange(4)
            a=mm(a,b)
        a=mm(diag([rng.choice((1,3)) for _ in range(n)]),a)
        assert mm(mm(W,wedge(a)),Wi)==scale(det(a),wedge(tr(inv(a))))
        count+=1
print("normalizer exterior identities over Z4:",count)

W,Wi=spinor_swap(2,False)
P=((0,1),(1,0))
C=mm(diag((3,1)),P)
def comm_from(A):
    return mm(mm(mm(W,wedge(A)),Wi),wedge(inv(A)))
assert det(P)==3 and comm_from(P)==scale(-1,identity(4))
assert det(C)==1 and comm_from(C)==identity(4)
# Over the residue field F4 this is the affine pair s=1,s'=omega,
# with F spectra 0,omega,1,omega+1 and scalar tester a=1.
def add4(x,y):return x^y
labels=(0,2,1,3)
assert tuple(add4(x,1) for x in labels)==(1,3,0,2)
assert tuple(add4(x,2) for x in labels)==(2,0,3,1)
print("F4 scalar-translation fixture, naive commutator and corrected:",3,1)

# Test on an actual signed-transpose profile with every chain length two:
# ordinary reversal would have determinant -1 in the three-chain size-six block.
J=tuple(tuple(int((i,j) in ((1,0),(3,2),(5,4))) for j in range(6)) for i in range(6))
Qr=tuple(tuple(((-1)**i if j==(i^1) else 0)%4 for j in range(6)) for i in range(6))
R0=tuple(tuple(int(j==(i^1)) for j in range(6)) for i in range(6))
assert mm(Qr,J)==mm(scale(-1,tr(J)),Qr) and det(Qr)==1 and det(R0)==3
print("six-dimensional Jordan signed reversal / ordinary reversal:",det(Qr),det(R0))

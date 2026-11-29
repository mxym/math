from collections import deque
from itertools import product

def ident(n):return tuple(int(i==j) for i in range(n) for j in range(n))
def mx(X,Y,n):return tuple(sum(X[n*i+k]*Y[n*k+j] for k in range(n))%4
                           for i in range(n) for j in range(n))
def tr(M,n):return tuple(M[n*j+i] for i in range(n) for j in range(n))
def mono(cols):
    n=len(cols);A=[0]*n**2
    for j,(i,v) in enumerate(cols):A[i*n+j]=v%4
    return tuple(A)
def arr(n,terms):
    L=list(ident(n))
    for i,j,v in terms:L[(i-1)*n+j-1]=v%4
    return tuple(L)
def mod2(M):return tuple(v%2 for v in M)

# Actual normalizer in Sp4(Z/4). Coordinates e1,e2,f1,f2.
I=ident(4)
n1=mono(((1,-1),(0,1),(3,-1),(2,1)))
n2=mono(((0,1),(3,-1),(2,1),(1,1)))
J=(0,0,1,0, 0,0,0,1, 3,0,0,0, 0,3,0,0)
M=lambda A,B:mx(A,B,4)
assert all(M(M(tr(g,4),J),g)==J for g in (n1,n2))
assert M(M(M(n1,n2),n1),n2)==M(M(M(n2,n1),n2),n1)
rep={mod2(I):I}
todo=deque((I,))
while todo:
    A=todo.popleft()
    for B in (n1,n2):
        C=M(A,B);x=mod2(C)
        if x not in rep:rep[x]=C;todo.append(C)
assert len(rep)==8
P=((1,-1),(0,2),(1,1),(2,0))
wt=((1,0),(0,1),(-1,0),(0,-1))
def act(M,v):
    i=next(j for j in range(4) if M[4*j])
    k=next(j for j in range(4) if M[4*j+1])
    return (wt[i][0]*v[0]+wt[k][0]*v[1],wt[i][1]*v[0]+wt[k][1]*v[1])
def cp(r):
    s=r[0]**2+r[1]**2
    return (2*r[0]//s,2*r[1]//s)
def ht(r,bits):
    return sum(a*b for a,b in zip(cp(r),bits))%2
def minus(v):return tuple(-x for x in v)
def L(A,t):
    return sum(ht(r,t) for r in P if minus(act(tr(A,4),r)) in P)
cases=detected=0
for t in product(range(2),repeat=2):
    W=[w for w in rep if all(ht(act(w,r),t)==ht(r,t) for r in P)]
    for a,b in product(W,repeat=2):
        A,B=rep[a],rep[b]
        C=rep[mod2(M(A,B))]
        D=M(M(A,B),tr(C,4))
        assert all(D[4*i+j]==0 for i in range(4) for j in range(4) if i!=j)
        sign=sum(((D[i*5]-1)//2)*t[i] for i in range(2))%2
        assert (-1)**sign==pow(1j,L(A,t)+L(B,t)-L(C,t))
        cases+=1;detected+=sign
assert detected>0
print("Sp4(Z/4) signed normalizer products / detected signs:",cases,detected)

# The positive short coroot-null pair adds an ambient long root at 2.
X=arr(4,((1,2,1),(4,3,-1)))
Xi=arr(4,((1,2,-1),(4,3,1)))
Y=arr(4,((1,4,1),(2,3,1)))
Yi=arr(4,((1,4,-1),(2,3,-1)))
assert M(X,Xi)==I and M(Y,Yi)==I
Z=M(M(M(X,Y),Xi),Yi)
assert Z==arr(4,((1,3,2),))
assert mod2(Z)==mod2(I)
assert M(M(n2,X),tr(n2,4)) in (Y,Yi)
assert M(M(n2,Z),tr(n2,4))==Z
assert M(n2,n2)==mono(((0,1),(1,-1),(2,1),(3,-1)))
print("nonclosed C2 lift: short-root commutator long-root parameter:",Z[2])

# A separate small complete group-level check: all inertia groups in SL2(Z/4).
G=[A for A in product(range(4),repeat=4) if (A[0]*A[3]-A[1]*A[2])%4==1]
I2=ident(2); K=[A for A in G if mod2(A)==mod2(I2)]
assert len(G)==48 and len(K)==8
def mul(X,Y):return mx(X,Y,2)
def inv(A):return (A[3],(-A[1])%4,(-A[2])%4,A[0])
def val(b,A):
    coords=((A[0]-1)//2,A[1]//2,A[2]//2)
    return sum(x*y for x,y in zip(b,coords))%2
profiles=[]
for b in product((0,1),repeat=3):
    H=[A for A in G if all(val(b,mul(mul(A,B),inv(A)))==val(b,B) for B in K)]
    comm={mul(mul(mul(A,B),inv(A)),inv(B)) for A,B in product(H,repeat=2)}
    der={I2};todo=deque(der)
    while todo:
        A=todo.popleft()
        for B in comm:
            C=mul(A,B)
            if C not in der:der.add(C);todo.append(C)
    inter=set(K)&der
    assert all(val(b,A)==0 for A in inter)
    profiles.append((len(H),len(inter)))
print("SL2(Z/4) complete tester inertias / largest derived kernel intersection:",len(profiles),max(x[1] for x in profiles))

# Source-scope check for the printed cyclic affine-quotient assertion in type A.
# Index the four F4 elements by their two additive coordinates.
translations={tuple(a^b for a in range(4)) for b in range(4)}
assert len(translations)==4
assert sum(all(q[q[i]]==i for i in range(4)) for q in translations)==4
assert all(sum(q[i]>q[j] for i in range(4) for j in range(i+1,4))%2==0 for q in translations)
print("F4 distinct affine shifts / of order two:",len(translations),len(translations)-1)

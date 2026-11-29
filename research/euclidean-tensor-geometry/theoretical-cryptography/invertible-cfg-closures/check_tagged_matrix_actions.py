from fractions import Fraction as F
from itertools import product
from random import Random

def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]

def prod(A,B,p=None):
    C=[[sum(x*y for x,y in zip(v,w)) for w in zip(*B)] for v in A]
    return C if p is None else [[x%p for x in u] for u in C]

def seq(A,n,p=None):
    X=eye(n)
    for Y in A: X=prod(X,Y,p)
    return X

def tr(A): return [list(u) for u in zip(*A)]
def det2(A): return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def det(A):
    A=[[F(x) for x in r] for r in A]
    out=1
    for k in range(len(A)):
        pivot=next((j for j in range(k,len(A)) if A[j][k]),None)
        if pivot is None: return 0
        if pivot!=k:
            A[pivot],A[k]=A[k],A[pivot]
            out=-out
        a=A[k][k];out*=a
        for j in range(k+1,len(A)):
            c=A[j][k]/a
            A[j]=[x-c*y for x,y in zip(A[j],A[k])]
    return out

def kron(A,B):
    return [[a*b for a in x for b in y] for x in A for y in B]

def bd(*As):
    n=sum(len(A) for A in As)
    X=[[0]*n for _ in range(n)]
    at=0
    for A in As:
        for i,row in enumerate(A): X[at+i][at:at+len(A)]=row
        at+=len(A)
    return X

rng=Random(567555)
atlas=([[2,1],[0,1]],[[1,2],[1,3]],[[F(1,3),1],[F(1,2),F(1,4)]],[[1,0],[0,-2]])
arr=[eye(2)]+list(atlas)+[prod(A,B) for A,B in product(atlas,repeat=2)]
ops=[]
checks=0
for U,V in product(arr,repeat=2):
    xs=bd(U,eye(2),[[F(det2(U))**-2]])
    ys=bd(eye(2),V,[[F(det2(V))**-2]])
    W=prod(xs,ys)
    assert [r[:2] for r in W[:2]]==U and [r[2:4] for r in W[2:4]]==V
    Y=kron(tr(V),U)
    assert W[4][4]*det(Y)==1
    for j in range(4):
        c=[int(i==j) for i in range(4)]
        X=[[c[i+2*j] for j in range(2)] for i in range(2)]
        Z=prod(prod(U,X),V)
        assert [sum(a*b for a,b in zip(row,c)) for row in Y]==[z for col in zip(*Z) for z in col]
        checks+=1
    ops.append((U,V,Y,W[4][4]))
for _ in range(200):
    U,V,M,s=rng.choice(ops); X,Y,N,t=rng.choice(ops)
    assert prod(M,N)==kron(tr(prod(Y,V)),prod(U,X))
    assert s*t*det(prod(M,N))==1

a=[[F(3,5),-F(4,5),0],[F(4,5),F(3,5),0],[0,0,1]]
b=[[1,0,0],[0,F(4,5),-F(3,5)],[0,F(3,5),F(4,5)]]
T=[seq([a]*j,3) for j in range(9)]
observations=0
for L,M,R in product(T,repeat=3):
    X=seq([L,b,M,tr(b),R],3)
    assert prod(X,tr(X))==eye(3) and det(X)==1
    c=X[2][2]
    assert c==F(16,25)+F(9,25)*M[1][1]
    assert F(7,25)<=c<=1
    assert X[2][0]**2+X[2][1]**2==1-c*c<=F(576,625)<F(19,20)
    observations+=1
zrot=[[1,0,0],[0,0,-1],[0,1,0]]
assert det(zrot)==1 and zrot[2][2]==0
assert zrot[2][0]**2+zrot[2][1]**2==1
# An exact elementary check of infinite order: numerator of cos(n theta)
# with denominator 5^n has residue 3*6^(n-1) modulo 5 for n>=1.
g,h=1,3
for n in range(1,81):
    assert h%5==3*pow(6,n-1,5)%5
    g,h=h,6*h-25*g

p=7
d=[3,2,2,1,1]
off=[sum(d[:j]) for j in range(len(d)+1)]
def alphabet():
    for _ in range(5):
        B=[[0]*off[-1] for _ in range(off[-1])]
        labels=[]
        for i,n in enumerate(d):
            j=rng.choice([-1]+[j for j,u in enumerate(d) if u<=n])
            if j<0:
                labels.append(None);continue
            m=d[j]
            # Full rank in Q and in F_p from a permutation of the first m rows.
            q=list(range(m));rng.shuffle(q)
            D=[[int(q[k]==t)*(1+rng.randrange(3)) for t in range(m)] for k in range(m)]
            D.extend([[rng.randrange(8) for t in range(m)] for k in range(n-m)])
            labels.append((j,D))
            for k,row in enumerate(D): B[off[i]+k][off[j]:off[j]+m]=row
        yield B,labels

def expand(word,alphabet):
    n=off[-1]
    Y=[[0]*n for _ in range(n)]
    merged=0;drops=0;dead=0; end=[]
    for i in range(len(d)):
        j=i; factors=[]; segments=[eye(d[i])]
        for a in word:
            e=alphabet[a][1][j]
            if e is None:
                j=None;break
            k,B=e
            if d[k]<d[j]:
                factors.append(B)
                segments.append(eye(d[k]))
            else:
                segments[-1]=prod(segments[-1],B,p)
            j=k
        if j is None:
            dead+=1
            continue
        assert len(factors)<=d[i]-1
        drops+=len(factors)
        C=segments[0]
        for A,B in zip(factors,segments[1:]): C=prod(prod(C,A,p),B,p)
        for k,row in enumerate(C): Y[off[i]+k][off[j]:off[j+1]]=row
        merged+=j in end
        end.append(j)
    return Y,merged,drops,dead

words=merged=drop=dead=0
for _ in range(10):
    D=list(alphabet())
    for _ in range(160):
        w=[rng.randrange(len(D)) for _ in range(rng.randrange(13))]
        Y,mg,dr,dd=expand(w,D)
        assert Y==seq([D[i][0] for i in w],off[-1],p)
        words+=1;merged+=mg;drop+=dr;dead+=dd
print("Tagged inverse determinant panels / contextual matrix-coordinate tests / composition tests:",len(ops),checks,200)
print("Rational compact cap panels / exact nonperiodic cosine checks:",observations,80)
print("Singular block words / merged survivors / dimension drops / dead input tracks:",words,merged,drop,dead)

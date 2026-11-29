from itertools import product
from random import Random

def bareiss(A):
    a=[list(r) for r in A]; n=len(a); p=1; s=1
    for k in range(n-1):
        j=next((j for j in range(k,n) if a[j][k]),None)
        if j is None:return 0
        if j!=k:a[k],a[j]=a[j],a[k];s=-s
        q=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                v=a[i][j]*q-a[i][k]*a[k][j]
                assert v%p==0;a[i][j]=v//p
        for i in range(k+1,n):a[i][k]=0
        p=q
    return s*a[-1][-1] if n else 1

def test_jordan(lengths,rng):
    pos=[0]
    for s in lengths:pos.append(pos[-1]+s)
    d=pos[-1]; A=[[0]*d for _ in range(d)]
    levels={s:[i for i,t in enumerate(lengths) if t==s] for s in set(lengths)}
    H={}
    for s,g in levels.items():
        m=len(g); h=[[int(i==j) for j in range(m)] for i in range(m)]
        for i in range(m):h[i][i]=rng.choice((1,3))
        if m>1:
            for _ in range(8):
                i,j=rng.sample(range(m),2); t=rng.randrange(4)
                h[i]=[(x+t*y)%4 for x,y in zip(h[i],h[j])]
        H[s]=h
    for i,s in enumerate(lengths):
        for j,t in enumerate(lengths):
            lo=max(0,s-t)
            coeff=[0]*lo+[rng.randrange(4) for _ in range(s-lo)]
            if s==t:
                g=levels[s];coeff[0]=H[s][g.index(i)][g.index(j)]
            for k in range(s):
                for l in range(t):
                    if 0<=k-l<s:A[pos[i]+k][pos[j]+l]=coeff[k-l]
    a=bareiss(A)%4;b=1
    for s,h in H.items():b=b*pow(bareiss(h),s,4)%4
    assert a==b and a&1
    if all(s%2==0 for s in lengths):assert a==1
    return a

rng=Random(20261129)
counts=[0,0]
for _ in range(500):
    t=tuple(rng.randrange(1,5) for i in range(rng.randrange(1,6)))
    counts[(test_jordan(t,rng)-1)//2]+=1
print("exact mixed-chain determinant lifts, signs + / -:", *counts)

# Independent signed-monomial model of the normalizer, with integer swap clock.
# A column maps position i to p[i] with sign (-1)^m[i].
def matmul(A,B):
    p,m=A; q,n=B
    return tuple(p[i] for i in q),tuple(n[i]^m[q[i]] for i in range(len(q)))
def inv(A):
    p,m=A; q=tuple(p.index(i) for i in range(len(p)))
    return q,tuple(m[i] for i in q)
def psgn(A):
    p,m=A
    return (sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))&1)^(sum(m)%2)
def mul(X,Y):
    e,A,s=X; f,B,t=Y
    # Signed permutation A^{-T}=A. The determinant cocycle still has
    # to be retained when a negative A crosses the global swap.
    return e+f,matmul(A,B),s^t^(psgn(A)&f&1)
def invert(X):
    e,A,s=X;return -e,inv(A),s^(psgn(A)&e&1)
def comm(X,Y):
    return mul(mul(mul(X,Y),invert(X)),invert(Y))
def compensate(X):
    e,(p,m),s=X
    nm=tuple(m[i]^(psgn((p,m)) if i==0 else 0) for i in range(len(p)))
    a=e,(p,nm),s;assert psgn(a[1])==0
    return a

def case(A0,orbits,chain,flip,a0):
    tvals=tuple(2*i for i in range(A0))
    label=tuple((r,t,j) for r,t,j in product(range(orbits),tvals,range(chain)))
    eig=tuple((2*A0*r)^t for r,t,_ in label)
    d=len(label)
    X={}
    for t,e in product(tvals,(0,1) if flip else (0,)):
        p=tuple(label.index((r,t0^t,j)) for r,t0,j in label)
        X[t^e]=e,(p,(0,)*d),0
    def evaluate(Y):
        e,(p,m),r=Y
        assert e==0 and p==tuple(range(d))
        v=a0 if r else 0
        for i,x in enumerate(m):
            if x:v^=a0^eig[i]
        return v
    nz=pairs=0
    for s,t in product(X,repeat=2):
        a,b=X[s],X[t]
        c,d0=psgn(a[1]),psgn(b[1])
        raw=evaluate(comm(a,b))
        formula=a0 if (a[0]&d0)^(b[0]&c) else 0
        assert raw==formula
        predicted=(s if d0 else 0)^(t if c else 0)
        new=evaluate(comm(compensate(a),compensate(b)))
        assert new==raw^predicted==0
        pairs+=1;nz+=bool(raw)
    return pairs,nz
p=nz=0
for A0,orbits,s,flip in product((1,2,4,8),(1,2),(1,2,3),(0,1)):
    a,b=case(A0,orbits,s,flip,1)
    p+=a;nz+=b
    if not flip:
        a,b=case(A0,orbits,s,0,0)
        p+=a;nz+=b
print("label-translation pairs / nonzero naive scalar debts:",p,nz)

# Independent root enumeration for the tame pinned triality corollary.
# Order the three outer nodes at indices 0, 2, 3.
D4=((1,-1,0,0),(0,1,-1,0),(0,0,1,-1),(0,0,1,1))
weights={}
for c in product(range(3),repeat=4):
    root=tuple(sum(t*v[i] for t,v in zip(c,D4)) for i in range(4))
    if root.count(0)!=2 or any(abs(x)>1 for x in root):continue
    f=(c[1],c[0]+c[2]+c[3])
    weights[f]=weights.get(f,0)+1
assert weights=={(0,1):3,(1,0):1,(1,1):3,(1,2):3,(1,3):1,(2,3):1}
print("positive D4 roots / folded G2 roots:",sum(weights.values()),len(weights))

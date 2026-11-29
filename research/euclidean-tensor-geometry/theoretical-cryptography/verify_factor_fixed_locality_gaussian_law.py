"""Exact commutator/characteristic identities for FactorFixedLocalityGaussianLaw.md."""
from itertools import combinations, product
from random import Random
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("run in normal Python mode, not with -O")


def zero(n):
    return [[0]*n for _ in range(n)]


def tr(a):
    return [list(x) for x in zip(*a)]


def mm(a,b):
    n=len(a)
    c=zero(n)
    for i,row in enumerate(a):
        for k,x in enumerate(row):
            if x:
                for j,y in enumerate(b[k]):
                    if y:
                        c[i][j]+=x*y
    return c


def add(a,b):
    return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]


def ms(a,b):
    return [[b*x for x in r] for r in a]


def sub(a,b):
    return add(a,ms(b,-1))


def idm(n,e=1):
    return [[e*int(i==j) for j in range(n)] for i in range(n)]


def mix_index(x,d):
    z=0
    for v in x:
        z=d*z+v
    return z


def emb(z,d,Y,h):
    if tuple(Y)==tuple(range(z)):
        return h
    z0=list(product(range(d),repeat=z))
    a=zero(len(z0))
    out=[i for i in range(z) if i not in Y]
    aff=[(tuple(x[i] for i in out),mix_index((x[i] for i in Y),d)) for x in z0]
    for i,(i0,i1) in enumerate(aff):
        for j,(j0,j1) in enumerate(aff):
            if i0==j0:
                a[i][j]=h[i1][j1]
    return a


def histogram(n,d):
    return [sum(x!=0 for x in s) for s in product(range(d),repeat=n)]


def psd(a):
    a=[[F(x) for x in r] for r in a]
    assert tr(a)==a
    while a:
        assert all(r[i]>=0 for i,r in enumerate(a))
        l=next((i for i,r in enumerate(a) if r[i]),None)
        if l is None:
            assert not any(x for r in a for x in r)
            return
        b=a[l][l]
        I=[i for i in range(len(a)) if i!=l]
        a=[[a[i][j]-a[i][l]*a[l][j]/b for j in I] for i in I]



from math import factorial


def expect(a):
    return a[0][0]


def act(a,b):
    return [sum(x*y for x,y in zip(r,b)) for r in a]


def cmt(a,b):
    return sub(mm(a,b),mm(b,a))


def source_groups(n,d,k,rng,mode):
    D=d**n
    mats=[]
    if mode==0 and d==2:
        mats=[((0,),[[0,2],[2,1]]),
              ((0,1),[[0,0,0,3],[0,0,1,0],[0,1,3,2],[3,0,2,0]]),
              ((1,2),[[0,0,1,0],[0,0,3,2],[1,3,6,4],[0,2,4,9]])]
    else:
        masks=[u for r in range(1,k+1) for u in combinations(range(n),r)]
        for s in rng.sample(masks,min(len(masks),8)):
            dim=d**len(s)
            h=zero(dim)
            for i in range(dim):
                for j in range(i+1):
                    h[i][j]=h[j][i]=rng.randrange(-5,6)
            mats.append((s,h))
    H=zero(D)
    R=zero(D)
    W={}
    for S,h in mats:
        h=sub(h,idm(len(h),h[0][0]))
        H=add(H,emb(n,d,S,h))
        G={}
        for j,z in enumerate(product(range(d),repeat=len(S))):
            if h[j][0]:
                Y=tuple(i for i,e in zip(S,z) if e)
                j0=mix_index((t for t in z if t),d)
                if Y not in G:
                    G[Y]=zero(d**len(Y))
                G[Y][j0][0]+=h[j][0]
        rr=h
        for Y,a in G.items():
            Y0=tuple(S.index(y) for y in Y)
            rr=sub(rr,emb(len(S),d,Y0,add(a,tr(a))))
            W[Y]=a if Y not in W else add(W[Y],a)
        assert not any(rr[0]) and not any(s[0] for s in rr)
        R=add(R,emb(n,d,S,rr))
    C=zero(D)
    for Y,w in W.items():
        C=add(C,emb(n,d,Y,w))
    assert H==add(add(C,tr(C)),R)
    return H,R,C,W


def collect_source(n,d,W):
    # Independent contraction formula for overlapping creator supports,
    # using entries of the actual source tensors, not a matrix product.
    A={}
    for Y,u in W.items():
        for Z,w in W.items():
            if not set(Y) < set(Z):
                continue
            T=tuple(i for i in Z if i not in Y)
            for v in product(range(1,d),repeat=len(T)):
                zz=sum(u[mix_index(y,d)][0]*
                       w[mix_index(((dict(zip(T,v))|dict(zip(Y,y)))[i] for i in Z),d)][0]
                       for y in product(range(1,d),repeat=len(Y)))
                z0=mix_index((dict(zip(T,v)).get(i,0) for i in range(n)),d)
                A[z0]=A.get(z0,0)+zz
    return A


def one_check(n,d,k,rng,mode):
    H,R,C,W=source_groups(n,d,k,rng,mode)
    D=d**n
    a=tr(C)
    v=sum(r[0]**2 for r in H)
    assert v and v==sum(r[0]**2 for r in C)
    coarse=max(sum(sum(abs(r[0]) for r in m) for Y,m in W.items() if i in Y)
               for i in range(n))
    B=cmt(a,C)
    K=sub(B,idm(D,v))
    expect_source=collect_source(n,d,W)
    assert [row[0] for row in K]==[expect_source.get(i,0) for i in range(D)]
    s2=sum(r[0]**2 for r in K)
    assert s2<=coarse*coarse*v
    B0=cmt(a,R)
    assert not any(r[0] for r in B0)
    CU=[r[0] for r in C]
    assert [r[0] for r in tr(B0)]==act(R,CU)
    E=sub(cmt(a,H),idm(D,v))
    assert E==add(K,B0) and E[0][0]==0
    sizes=histogram(n,d)
    assert all(not E[i][j] or abs(sizes[i]-sizes[j])<=2*k
               for i,j in product(range(D),repeat=2))
    # Form the coefficient of the real formal exponential e^(z H);
    # after z=i t this is exactly the characteristic identity in the note.
    psi=[[1]+[0]*(D-1)]
    for _ in range(9):
        psi.append(act(H,psi[-1]))
    m=[F(row[0],factorial(i)) for i,row in enumerate(psi)]
    assert not m[1] and 2*m[2]==v
    taylor=0
    for l in range(1,9):
        s=0
        for i in range(l):
            s+=sum(x*y for x,y in zip(psi[i],act(E,psi[l-1-i])))
        assert (l+1)*m[l+1]-v*m[l-1]==F(s,factorial(l))
        taylor+=1
    return len(W),bool(s2),any(act(R,CU)),taylor


if __name__=="__main__":
    rng=Random(153)
    allz=[0]*4
    for n,d,k in ((4,2,3),(4,2,4),(3,3,3),(5,2,2)):
        for j in range(4):
            z=one_check(n,d,k,rng,j)
            allz=[a+int(b) for a,b in zip(allz,z)]
    assert allz[1] and allz[2]
    print("creators, cross-order nonzero source cases, nonzero residual cases, Taylor coefficients:",*allz)
    print("PASS")

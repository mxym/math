#!/usr/bin/env python3
from itertools import product
from random import Random

rng=Random(193411)
INF=None
HIDDEN='z'

def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]

def mm(A,B,Q):
    return [[sum(x*y for x,y in zip(a,b))%Q for b in zip(*B)] for a in A]

def msubscalar(A,a,Q):
    return [[(x-a*(i==j))%Q for j,x in enumerate(row)] for i,row in enumerate(A)]

def rpow(A,n,Q):
    V=eye(len(A))
    for _ in range(n): V=mm(V,A,Q)
    return V

def companion(F,Q):
    h=len(F)-1
    return [[int(i==j+1) if j<h-1 else -F[i]%Q for j in range(h)]
            for i in range(h)]

def diag(blocks):
    n=sum(map(len,blocks))
    A=[[0]*n for _ in range(n)]
    s=0
    for B in blocks:
        for i,a in enumerate(B): A[s+i][s:s+len(a)]=a
        s+=len(B)
    return A

def invmod(A,p,Q):
    n=len(A)
    G=[list(row)+e for row,e in zip(A,eye(n))]
    for i in range(n):
        j=next(j for j in range(i,n) if G[j][i]%p)
        G[i],G[j]=G[j],G[i]
        z=pow(G[i][i],-1,Q)
        G[i]=[x*z%Q for x in G[i]]
        for j,row in enumerate(G):
            if i!=j:
                z=row[i]
                G[j]=[(x-z*y)%Q for x,y in zip(row,G[i])]
    return [a[n:] for a in G]

def rank(rows,p):
    A=[list(x) for x in rows]
    pos=0
    if not A: return 0
    for i in range(len(A[0])):
        cand=next((j for j in range(pos,len(A)) if A[j][i]%p),None)
        if cand is None: continue
        A[pos],A[cand]=A[cand],A[pos]
        z=pow(A[pos][i]%p,-1,p)
        pivot=[x*z%p for x in A[pos]]
        for j in range(pos+1,len(A)):
            c=A[j][i]
            A[j]=[(x-c*y)%p for x,y in zip(A[j],pivot)]
        pos+=1
    return pos

def vp(x,p,L):
    for j in range(L):
        if x%p: return j
        x//=p
    return L

def klog(rows,n,p,L):
    Q=p**L
    A=[list(row) for row in rows]
    logn=0
    while A and n:
        s,i,j=min((vp(x,p,L),i,j)
                   for i,row in enumerate(A) for j,x in enumerate(row))
        if s==L: break
        A[i],A[0]=A[0],A[i]
        for row in A: row[0],row[j]=row[j],row[0]
        t=p**s
        row=[x*pow(A[0][0]//t,-1,Q)%Q for x in A[0][1:]]
        A=[[(x-(a[0]//t)*y)%Q for x,y in zip(a[1:],row)] for a in A[1:]]
        n-=1
        logn+=s
    return logn+n*L

def evaluate(spec,T,r,p,L):
    Q=p**L
    d=len(T)
    def rows():
        for a,slope in spec:
            for i in range(d):
                aL=[];aR=[]
                for c in a:
                    for j in range(d):
                        delta=(i==j)
                        v=c*delta
                        aL.append((v if slope is INF else
                                  -c*T[i][j] if slope==HIDDEN else -v*slope)%Q)
                        aR.append(0 if slope is INF else v%Q)
                yield aL+aR
    return klog(rows(),2*r*d,p,L)

def mul(a,b,Q):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]=(c[i+j]+x*y)%Q
    return c

def eval_poly(T,f,Q):
    n=len(T)
    B=[[0]*n for _ in range(n)]
    for c in f[::-1]:
        B=mm(B,T,Q)
        for i in range(n): B[i][i]=(B[i][i]+c)%Q
    return B

def block_seeds(B,sizes,kappa,Q):
    b=len(B)
    s=max(len(sizes),(b+kappa-1)//kappa)
    starts=[]
    a=0
    for n in sizes:
        starts.append(a);a+=n
    out=[[0]*b for _ in range(s)]
    pos=[min(kappa,n) for n in sizes]
    # In our transposed companions e_start B^i is exactly e_(start+i)
    # for 0<=i<block size; thus no matrix powering is needed for these seeds.
    for i,start in enumerate(starts): out[i][start]=1
    for j in range(s):
        offset=pos[j] if j<len(sizes) else 0
        while offset<kappa:
            i=next((i for i,n in enumerate(sizes) if pos[i]<n),None)
            if i is None: break
            assert pos[i]>=kappa
            out[j][starts[i]+pos[i]-offset]=1
            n=min(kappa-offset,sizes[i]-pos[i])
            pos[i]+=n
            offset+=n
    assert pos==sizes
    return out

def calibrated(Fs,known,p,L):
    Q=p**L
    sizes=[len(F)-1 for F in Fs]
    C=diag([companion(F,Q) for F in Fs])
    B=[list(q) for q in zip(*C)]
    b=len(B);kappa=len(known)-1
    seeds=block_seeds(B,sizes,kappa,Q)
    trail=[]
    for v in seeds:
        for _ in range(kappa):
            trail.append(v)
            v=mm([v],B,Q)[0]
    assert rank(trail,p)==b
    s=len(seeds);r=b+s
    u=eye(r)
    spec=[(u[i],HIDDEN) for i in range(b)]
    P=eye(b)
    for a in known: P=mm(P,msubscalar(B,a,Q),Q)
    for j,v in enumerate(seeds):
        z=u[b+j]
        spec.append((z,INF))
        Qj=mm([v],P,Q)
        for a in known:
            v=mm(Qj,invmod(msubscalar(B,a,Q),p,Q),Q)[0]
            spec.append(([-x%Q for x in v]+z[b:],a))
    return spec,r

def random_monic(deg,known,p,L):
    Q=p**L
    # Product of permissible monic linear and a fixed irreducible quadratic.
    a=next(a for a in range(p) if a not in [x%p for x in known])
    pool=[[-a%Q,1]]
    for u,v in product(range(p),repeat=2):
        if all((x*x+u*x+v)%p for x in range(p)):
            pool.append([v,u,1]);break
    f=[1]
    for _ in range(deg):
        if len(f)>deg: break
        allowed=[g for g in pool if len(f)+len(g)-2<=deg]
        h=rng.choice(allowed)
        h=[(c+p*rng.randrange(Q//p))%Q for c in h[:-1]]+[1]
        f=mul(f,h,Q)
    assert len(f)==deg+1
    return f

def check_probes():
    checked=saving=packing=0
    for p,L,kap in [(3,2,1),(5,2,2),(5,3,3),(7,1,4),(7,2,5)]:
        Q=p**L
        known=list(range(kap+1))
        for sizes in [[1],[2],[3],[4],[2,2],[2,4],[1,5],[1,2,5],[1,1,7]]:
            fs=[random_monic(j,known,p,L) for j in sizes]
            test,r=calibrated(fs,known,p,L)
            b=sum(sizes)
            assert r==b+max(len(fs),(b+kap-1)//kap)
            packing+=r<sum(j+(j+kap-1)//kap for j in sizes)
            saving+=r<2*b
            for ft in [random_monic(2,known,p,L),fs[0],fs[-1]]:
                T=companion(ft,Q)
                assert evaluate(test,T,r,p,L)==sum(
                    klog(eval_poly(T,f,Q),len(T),p,L) for f in fs)
                checked+=1
    return checked,saving,packing

def det_poly(rows,r,p):
    # Signed subset expansion in F_p[z].
    def cv(a,kind):
        if kind==INF: return [(x,) for x in a]+[(0,)]*r
        return ([(0,-x) for x in a] if kind==HIDDEN else [(-kind*x,) for x in a])+[(x,) for x in a]
    D={0:[1]}
    for a,k in rows:
        E={}
        for mask,f in D.items():
            for i,g in enumerate(cv(a,k)):
                if (mask>>i)&1 or not any(g): continue
                s=-1 if (mask>>(i+1)).bit_count()%2 else 1
                j=mask|(1<<i)
                e=E.setdefault(j,[0]*(2*r+1))
                for h,x in enumerate(f):
                    if not x: continue
                    for t,y in enumerate(g):
                        if y: e[h+t]=(e[h+t]+s*x*y)%p
        D=E
    f=D.get((1<<(2*r))-1,[])
    while f and not f[-1]: f.pop()
    return f

def scalar_value(f,a,p):
    v=0
    for x in reversed(f): v=(v*a+x)%p
    return v

def remove(f,a,p):
    while len(f)>1 and scalar_value(f,a,p)==0:
        x=[0]*(len(f)-1)
        x[-1]=f[-1]
        for j in reversed(range(len(x)-1)): x[j]=(f[j+1]+a*x[j+1])%p
        f=x
    return f

def check_degree():
    cases=nz=specializations=0
    for p,kap in [(5,2),(7,3),(7,4),(11,6)]:
        known=list(range(kap+1));k=len(known)+1
        for r in range(1,6):
            for _ in range(25):
                labels=rng.choices(known+[INF]+[HIDDEN]*3,k=2*r)
                rows=[(rng.choices(range(p),k=r),a) for a in labels]
                f=det_poly(rows,r,p)
                cases+=1
                if not f: continue
                n=labels.count(HIDDEN)
                for a in known: f=remove(f,a,p)
                assert len(f)-1<=n-sum(max(0,n+labels.count(a)-r)
                                      for a in known+[INF])<=kap*r//(kap+1)
                nz+=1
                for a in set(range(p))-set(known):
                    B=[]
                    for c,l in rows:
                        x=a if l==HIDDEN else l
                        B.append((c+[0]*r) if x==INF else ([-x*g for g in c]+c))
                    assert 2*r-rank(B,p)<=r-n
                    specializations+=1
    return cases,nz,specializations

def special_corners():
    p=5;known=[0,1,2,3];L=2;Q=p**L
    roots=[4+p*j for j in range(p)]
    tests=[]; nonconst=0
    for n in range(110):
        if n%3:
            F=[-rng.choice(roots)%Q,1]
            spec,_=calibrated([F],known,p,L)
            spec=[(list(a)+[0],j) for a,j in spec]
            for a,j in spec:
                a[-1]=0 if n%3==1 else p*rng.randrange(p)
            for _ in range(n%4):
                spec.append((rng.choices(range(Q),k=3),rng.choice(known+[INF,HIDDEN])))
        else:
            spec=[(rng.choices(range(Q),k=3),rng.choice(known+[INF,HIDDEN]))
                  for _ in range(rng.randrange(8))]
        vals=[evaluate(spec,[[u]],3,p,L) for u in roots]
        u=min(vals)
        assert len(set(vals))==1 or (max(vals)==u+1 and vals.count(u+1)==1),vals
        nonconst+=len(set(vals))!=1
    for L,centers in [(2,(4,9)),(3,(4,9))]:
        Q=p**L
        cf=[[-z%Q,1] for z in centers]
        G=mul(cf[0],cf[1],Q)
        spec,r=calibrated([G] if L==3 else cf,known,p,L)
        assert r==(3 if L==3 else 4)
        roots=[4+p*j for j in range(p**(L-1))]
        val=[evaluate(spec,[[u]],r,p,L) for u in roots]
        top=[u for u,v in zip(roots,val) if v==max(val)]
        assert all(z in top for z in centers)
        assert len(top)==(2 if L==2 else 2*p)
    return 110,nonconst

if __name__=='__main__':
    print("Calibrated kernels / arity savings / shared seed packs:",*check_probes())
    print("Many-slope determinants / nonzero / nonexceptional rank tests:",*check_degree())
    print("Extra-plateau scalar panels / nonconstant, and strict first exits:",*special_corners())
    p,L=5,2
    F,G=[2,0,1],[7,0,1]
    rows,r=calibrated([F],[0,1,2],p,L)
    out=[p**evaluate(rows,companion(g,25),r,p,L) for g in (F,G)]
    assert r==3 and out==[625,25]
    print("Four-known-slope degree-two example, arity and kernel counts:",r,out)

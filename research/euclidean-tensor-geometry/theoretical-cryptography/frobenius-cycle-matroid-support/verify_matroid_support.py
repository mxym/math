"""Truncated polynomial products, rank bases and exact series/parallel reductions."""
from collections import defaultdict
from itertools import combinations
from math import comb
from random import Random

def echelon(A,p,r):
    B=[list(row) for row in A]
    P=[]
    for j in range(r):
        k=next((k for k in range(len(P),len(B)) if B[k][j]%p),None)
        if k is None: continue
        i=len(P)
        B[k],B[i]=B[i],B[k]
        inv=pow(B[i][j]%p,-1,p)
        B[i]=[a*inv%p for a in B[i]]
        for t in range(len(B)):
            if t==i: continue
            c=B[t][j]
            if c: B[t]=[(a-c*b)%p for a,b in zip(B[t],B[i])]
        P.append(j)
    return B[:len(P)], P

def rank(A,p,r): return len(echelon(A,p,r)[1])

def null_one(A,p,r):
    B,P=echelon(A,p,r)
    assert len(P)==r-1
    j=next(j for j in range(r) if j not in P)
    x=[0]*r; x[j]=1
    for i,row in zip(P,B):
        x[i]=-row[j]%p
    return x

def Cprod(cols, p, caps):
    m=len(caps)
    mon={(0,)*m:1}
    for col,a in cols:
        for _ in range(a):
            N=defaultdict(int)
            for x,z in mon.items():
                for e,w in enumerate(col):
                    if w and x[e]<caps[e]:
                        y=x[:e]+(x[e]+1,)+x[e+1:]
                        N[y]=(N[y]+z*w)%p
            mon={y:z for y,z in N.items() if z}
    return mon

def dense(A,p,q):
    return Cprod([(c,q-1) for c in zip(*A)],p,(q-1,)*len(A))

def lucas(a,b,p):
    if not 0<=b<=a: return 0
    out=1
    while a or b:
        if b%p>a%p: return 0
        out=out*comb(a%p,b%p)%p
        a,b=a//p,b//p
    return out

def contraction(A,p,u):
    j=next(j for j,x in enumerate(A[u]) if x)
    iv=pow(A[u][j],-1,p)
    return [tuple((a-b[j]*A[u][t]*iv)%p for t,a in enumerate(b) if t!=j)
            for i,b in enumerate(A) if i!=u]

def strategy(A,p):
    r=len(A[0]) if A else 0
    m=len(A)
    for u,row in enumerate(A):
        if not any(row): return ('loop',u)
        if rank([x for i,x in enumerate(A) if i!=u],p,r)<r: return ('coloop',u)
    for u,v in combinations(range(m),2):
        w=next(w for w,c in enumerate(A[v]) if c)
        lam=A[u][w]*pow(A[v][w],-1,p)%p
        if all(x==lam*y%p for x,y in zip(A[u],A[v])): return ('parallel',u,v,lam)
    for u,v in combinations(range(m),2):
        R=[a for j,a in enumerate(A) if j not in (u,v)]
        if rank(R,p,r)==r-1:
            ell=null_one(R,p,r)
            x=sum(a*b for a,b in zip(A[u],ell))%p
            y=sum(a*b for a,b in zip(A[v],ell))%p
            assert x and y
            return ('series',u,v,y*pow(x,-1,p)%p)
    return None

def reduction(A,s,p,Q):
    r=len(A[0]) if A else 0
    if not A: return 1
    if sum(s)!=r*Q or min(s)<0 or max(s)>Q: return 0
    st=strategy(A,p)
    if st is None: raise ValueError(A)
    kind,u,*tail=st
    t=list(s)
    a=t.pop(u)
    delete=[x for i,x in enumerate(A) if i!=u]
    if kind=='loop':
        return reduction(delete,t,p,Q) if a==0 else 0
    if kind=='coloop':
        return reduction(contraction(A,p,u),t,p,Q) if a==Q else 0
    v,c=tail
    j=v-(u<v)
    if kind=='parallel':
        t[j]+=a
        return pow(c,a,p)*lucas(t[j],a,p)*reduction(delete,t,p,Q)%p
    t[j]+=a-Q
    return pow(c,Q-a,p)*lucas(Q,a,p)*reduction(contraction(A,p,u),t,p,Q)%p

def all_s(m,total,Q):
    if m==0:
        if total==0: yield ()
        return
    for a in range(max(0,total-(m-1)*Q),min(Q,total)+1):
        for x in all_s(m-1,total-a,Q): yield (a,)+x

def build(rng,p,m):
    A=[(1,)]
    while len(A)<m:
        r=len(A[0]); u=rng.randrange(len(A))
        step=rng.randrange(4) if r<3 else rng.choice((0,2))
        c=rng.randrange(1,p)
        if step==0:
            A.append((0,)*r)
        elif step==1:
            A=[row+(0,) for row in A]+[(0,)*r+(1,)]
        elif step==2:
            A.append(tuple(c*j%p for j in A[u]))
        else:
            A=[row+((c if i==u else 0),) for i,row in enumerate(A)]+[(0,)*r+(1,)]
    rng.shuffle(A)
    return A

rng=Random(8809)
cases=points=zero=full=0
for p,q in ((2,2),(2,4),(2,8),(3,3),(3,9),(5,5),(7,7)):
    for _ in range(9):
        m=rng.randint(2,5 if q>=7 else 6)
        A=build(rng,p,m)
        r=len(A[0]); Q=q-1
        table=dense(A,p,q)
        # Cheap, independent base-polytope test from all subset ranks.
        ranks=[]
        for n in range(1,m+1):
            for I in combinations(range(m),n):
                ranks.append((I,rank([A[i] for i in I],p,r)*Q))
        for s in all_s(m,r*Q,Q):
            if not all(sum(s[i] for i in I)<=h for I,h in ranks): continue
            val=reduction(A,s,p,Q)
            assert val==table.get(s,0),(A,p,q,s,val,table.get(s,0))
            points+=1
            zero+=(val==0)
            if q==p: assert val
        full+=q==p
        cases+=1
print(f"parallel/series exact recurrence: {cases} matrices; {points} base-polytope lattice points; {zero} higher-depth vanishings; {full} prime-depth full supports")

obs=minor=base2=0
K4=[(1,0,0),(0,1,0),(0,0,1),(-1,1,0),(-1,0,1),(0,-1,1)]
for p in (3,5,7,11,13,17,19,23,29,31):
    Q=p-1
    A=[tuple(x%p for x in row) for row in K4]
    s=(Q-1,)*3+(1,)*3
    for B,t in [(A,s)]+[
            ([(1,0),(0,1),(1,1),(1,lam)],(Q-m,Q-1,1,m))
            for lam in range(2,p) for m in [(-pow(lam,-1,p))%p]]:
        r=len(B[0])
        v=Cprod(list(zip(B,t)),p,(Q,)*r).get((Q,)*r,0)
        assert not v,(p,B,t,v)
        obs+=1
        if p<=7:
            # Lift by deletion and contraction to actual larger matrices.
            D=B+[tuple(rng.randrange(p) for _ in range(r))]
            D=[row+((rng.randrange(p)),) for row in D]+[(0,)*r+(1,)]
            t2=t+(0,Q)
            cc=Cprod([(col,Q) for col in zip(*D)],p,t2).get(t2,0)
            assert cc==0
            minor+=1
    for q in (p**2,p**3):
        d=(p-1,p-1,q-2*p+1)
        assert sum(d)==q-1 and lucas(q-1,d[0],p)*lucas(q-1-d[0],d[1],p)==0
        minor+=1
for _ in range(50):
    r,m=3,6
    A=[(1,0,0),(0,1,0),(0,0,1)]+[tuple(rng.randrange(2) for _ in range(r)) for _ in range(m-r)]
    table=dense(A,2,2)
    for I in combinations(range(m),r):
        s=tuple(int(i in I) for i in range(m))
        assert table.get(s,0)==int(rank([A[i] for i in I],2,r)==r)
        base2+=1
print(f"excluded-minor checks: {obs} odd-prime obstructions; {minor} lifted or higher-depth cases; {base2} first-binary basis coefficients")

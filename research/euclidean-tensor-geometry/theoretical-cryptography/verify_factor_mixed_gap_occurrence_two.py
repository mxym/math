"""Exact truth tables, tensor grouping, and weighted support tests."""
from fractions import Fraction as F
from random import Random
from collections import Counter
from itertools import product,combinations

if not __debug__:
    raise RuntimeError("Use ordinary Python, not -O.")

R=Random(6102359)
K=((1,1),(1,-1))
I=((1,0),(0,1))
U=((1,1),(0,1))


def G_truth(n,E):
    count=1<<n
    def column(j):
        b=1<<j
        u=((1<<b)-1)<<b
        b*=2
        while b<count:
            u |= u<<b
            b*=2
        return u
    cols=[column(j) for j in range(n)]
    y=0
    for e in E:
        u=cols[e[0]]
        for j in e[1:]:
            u &= cols[j]
        y^=u
    return count-2*y.bit_count()


def mm(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in (0,1)) for j in (0,1))
                 for i in (0,1))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def kp(l):
    z=I
    for _ in range(l):
        z=mm(z,K)
    return z


def zipped(arity,edges,ends):
    M=len(arity)
    n=0
    cub=[[] for _ in range(M)]
    terms=[]
    for u,v,L in edges:
        v0=list(range(n,n+L+1))
        n+=L+1
        cub[u].append(v0[0]);cub[v].append(v0[-1])
        terms += list(zip(v0,v0[1:]))
    for u,L,w in ends:
        v0=list(range(n,n+L+1))
        n+=L+1
        cub[u].append(v0[0])
        terms += list(zip(v0,v0[1:]))
        if w:
            terms.append((v0[-1],))
    terms += [tuple(sorted(a)) for a in cub]
    assert list(map(len,cub))==list(arity)
    return n,terms


def f_log(z,k):
    q=[F(0)]*k
    for j in range(k):
        q[j]=(z[j+1]*(j+1) if j+1<len(z) else F(0))-sum(
             q[i]*z[j-i] for i in range(j) if j-i<len(z))
    return [F(0)]+[a/(i+1) for i,a in enumerate(q)]


def weight_degree(Cis,W,k):
    c=len(Cis)
    ans=[F(0)]*(k+1)
    for s,val in Cis.items():
        j=sum(W[i] for i in s)
        if j<=k:
            ans[j]+=val
    return ans


def grouping(arity,edges,ends):
    M=len(arity)
    def find(p,x):
        if p[x]==x:
            return x
        return find(p,p[x])
    def join(p,u,v):
        p[find(p,u)]=find(p,v)
    p=list(range(M))
    Ec=[]
    for a,b,L in edges:
        Z=kp(L)
        # entry between u,v column vectors, independent exact K^L product
        X=tuple(tuple(dot(U[i],tuple(dot(row,U[j]) for row in Z)) for j in (0,1))
                for i in (0,1))
        if L%2:
            join(p,a,b)
            assert X[0][1]==X[1][0]==0 and X[1][1]*2==-X[0][0]
        else:
            assert X[0][1]==X[1][0]==X[1][1] and X[0][0]==2*X[1][1]
        Ec.append((a,b,X))
    B=[]
    for u,L,s in ends:
        w=(1,-1 if s else 1)
        V=tuple(dot(row,w) for row in kp(L))
        X=tuple(dot(u,V) for u in U)
        B.append((u,X))
    def raw(z):
        out=(-2)**sum(z)
        for u,v,C in Ec:
            out*=C[z[u]][z[v]]
        for u,V in B:
            out*=V[z[u]]
        return out
    # Fully separate tensor-selector sum, without enforcing equality by hand.
    exact=sum(raw(xs) for xs in product((0,1),repeat=M))
    base=set(find(p,x) for x in range(M))
    bound={a:[1,1] for a in base}
    for u,vec in B:
        for i in range(2):
            bound[find(p,u)][i]*=vec[i]
    if any(not any(v) for v in bound.values()):
        assert exact==0
        return exact,1,0,0
    fixed={a:int(not v[0]) for a,v in bound.items() if not all(v)}
    free=sorted(base-set(fixed))
    sets=[{u for u in range(M) if find(p,u)==x} for x in free]
    W=list(map(len,sets))
    ext=Counter()
    ext_fixed_zero=Counter()
    deg=Counter()
    order={a:i for i,a in enumerate(free)}
    for x,y,L in edges:
        a,b=find(p,x),find(p,y)
        if a==b:
            continue
        assert not L%2
        if a in free and b in free:
            ext[tuple(sorted((order[a],order[b])))]+=1
            deg[order[a]]+=1;deg[order[b]]+=1
        if a in free and fixed.get(b,-1)==0:
            ext_fixed_zero[order[a]]+=1
        if b in free and fixed.get(a,-1)==0:
            ext_fixed_zero[order[b]]+=1
    def sf(S):
        z={a:int(i in S) for a,i in order.items()}
        z.update(fixed)
        return raw([z[find(p,u)] for u in range(M)])
    w0=sf(set())
    assert w0
    R0=[F(sf({i}),w0) for i in range(len(free))]
    L2=[R0[i]**2*2**deg[i] for i in range(len(free))]
    if not any(s for u,L,s in ends):
        assert w0>0 and exact>0
        for i in range(len(free)):
            nb=sum(u in sets[i] for u,L,s in ends)
            expected_exp=2*W[i]-sum(arity[u] for u in sets[i])-nb-ext_fixed_zero[i]
            assert expected_exp<=-W[i] and L2[i]==F(1,2**(-expected_exp))
    else:
        if all(v<1 for v in L2):
            assert exact*w0>0
    C={}
    for mask in range(1<<len(free)):
        S={i for i in range(len(free)) if mask>>i&1}
        r=F(2**sum(v for a,v in ext.items() if set(a)<=S))
        for i in S:
            r*=R0[i]
        C[frozenset(S)]=r
        assert r==F(sf(S),w0)
    assert sum(C.values())*w0==exact

    # Independent supported-log recombination by subsets before/after weighting.
    t=4
    direct=f_log(weight_degree(C,W,t),t)
    alog=[F(0)]*(t+1)
    bc=0
    for S in C:
        W0=sum(W[i] for i in S)
        if not S or W0>t:
            continue
        built={next(iter(S))}
        while True:
            X=built|{i for ij in ext for i in ij if i in S and set(ij)&built}
            if X==built:
                break
            built=X
        v=[F(0)]*(t+1)
        for Q in C:
            if not Q<=S:
                continue
            c={x:y for x,y in C.items() if x<=Q}
            k=f_log(weight_degree(c,W,t),t)
            m=(-1)**(len(S)-len(Q))
            v=[a+m*b for a,b in zip(v,k)]
        assert all(not g for g in v[:W0])
        if built!=S:
            assert all(not x for x in v)
        else:
            alog=[a+b for a,b in zip(alog,v)]
            bc+=1
    assert alog==direct
    return exact,0,bc,int(any(w>1 for w in W))


def examples():
    for k in range(3,9):
        terms=[tuple(sorted((i,(i+1)%k))) for i in range(k)]
        A=kp(k)
        assert G_truth(k,terms)==A[0][0]+A[1][1]
        assert bool(A[0][0]+A[1][1])==bool(k%2==0)
    assert G_truth(2,[(0,),(1,),(0,1)])==-2
    assert grouping([3],[],[(0,1,0),(0,0,1),(0,0,0)])[0]==0
    cc=Counter()
    for n in range(1,6):
        for j in range(25):
            r=[3+(i==0 and j%5==0) for i in range(n)]
            stubs=[i for i in range(n) for _ in range(r[i])]
            R.shuffle(stubs)
            m=R.randrange(len(stubs)//2+1)
            edges=[]
            for i in range(m):
                a,b=stubs[2*i:2*i+2]
                L=R.randrange(3) if a!=b else R.randrange(1,3)
                edges.append((a,b,L))
            ends=[(u,R.randrange(3),int(j%2 and R.random()<.4)) for u in stubs[2*m:]]
            N,E=zipped(r,edges,ends)
            if len(set(E))!=len(E) or any(len(e)!=len(set(e)) for e in E):
                continue
            g,zero,log,big=grouping(r,edges,ends)
            if N<=22:
                assert g==G_truth(N,E)
                cc["direct truth"]+=1
            cc["models"]+=1
            cc["pin conflicts"]+=zero
            cc["connected weighted logs"]+=log
            cc["moderate group size"]+=big
    assert all(v for v in cc.values())
    return dict(cc)


if __name__=="__main__":
    print(examples(),"mixed Boolean occurrence-two exact PASS")

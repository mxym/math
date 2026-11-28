"""Compare factorization-free SCC criteria with brute exact simple cycles."""
from fractions import Fraction as Q
from math import gcd, lcm
from random import Random

def reach(n, edges):
    t=[[i==j for j in range(n)] for i in range(n)]
    for i,j,_ in edges:t[i][j]=True
    for k in range(n):
        for i in range(n):
            for j in range(n):
                t[i][j]|=t[i][k] and t[k][j]
    return t

def gcd_free(numbers):
    def add(z,u,v):
        if u!=1:z[u]=[a+b for a,b in zip(z.get(u,[0]*len(v)),v)]
    A={}
    for i,u in enumerate(numbers):
        add(A,u,[int(i==j) for j in range(len(numbers))])
    while 1:
        keys=sorted(A)
        overlap=next(((a,b,gcd(a,b)) for i,a in enumerate(keys) for b in keys[i+1:] if gcd(a,b)>1),None)
        if overlap is None:break
        a,b,d=overlap
        u,v=A.pop(a),A.pop(b)
        add(A,a//d,u);add(A,b//d,v);add(A,d,[x+y for x,y in zip(u,v)])
    for j,m in enumerate(numbers):
        assert m==prod(b**v[j] for b,v in A.items())
    return A

def prod(it):
    ans=1
    for x in it:ans*=x
    return ans

def dp_test(n,edges,end):
    route=reach(n,edges)
    prod_edges=[(i,j,a) for i,j,a in edges if route[0][i] and route[j][end]]
    flags=[]
    # Finite valuation of an a/b has exponent of a minus exponent of b.
    bases=gcd_free([w for _,_,x in prod_edges for w in (abs(x.numerator),x.denominator)])
    modes=[[abs(x) for _,_,x in prod_edges]]+[[v[2*k]-v[2*k+1] for k in range(len(prod_edges))] for v in bases.values()]
    for m,weights in enumerate(modes):
        f=set();g=set()
        for z in range(n):
            curr={z:(1,1) if m==0 else (0,0)}
            for _ in range(n):
                nxt={}
                for (x,y,_),w in zip(prod_edges,weights):
                    if x not in curr:continue
                    lo,hi=curr[x]
                    l,h=(lo*w,hi*w) if m==0 else (lo+w,hi+w)
                    if y not in nxt:nxt[y]=l,h
                    else:nxt[y]=min(l,nxt[y][0]),max(h,nxt[y][1])
                curr=nxt
                if z not in curr:continue
                l,h=curr[z]
                if (h>=1 if m==0 else l<0):f.add(z)
                if (l<=1 if m==0 else h>0):g.add(z)
        flags.append(any(route[x][y] for x in f for y in g))
    return flags[0], any(flags[1:])

def distinct_primes(m):
    p=2
    ans=set()
    while p*p<=m:
        if m%p==0:
            ans.add(p)
            while m%p==0:m//=p
        p+=1
    if m>1:ans.add(m)
    return ans

def val(x,p):
    a,b=abs(x.numerator),x.denominator
    r=0
    while a%p==0:a//=p;r+=1
    while b%p==0:b//=p;r-=1
    return r

def brute(n,edges,end):
    route=reach(n,edges)
    cycl=[]
    def dfs(u,start,used,weight):
        for i,v,a in edges:
            if i!=u:continue
            if v==start:cycl.append((start,weight*abs(a)))
            elif v not in used:dfs(v,start,used|{v},weight*abs(a))
    for u in range(n):
        if route[0][u] and route[u][end]:dfs(u,u,{u},Q(1))
    real=any(wa>=1>=wb and route[a][b] for a,wa in cycl for b,wb in cycl)
    ps=set()
    for _,_,a in edges:ps|=distinct_primes(abs(a.numerator))|distinct_primes(a.denominator)
    pp=False
    for p in ps:
        first=[a for a,w in cycl if val(w,p)<0]
        second=[b for b,w in cycl if val(w,p)>0]
        pp|=any(route[a][b] for a in first for b in second)
    return real, pp

rng=Random(781203)
pool=list(map(Q,("-21/10","-5/14","-1","1","2","3","1/2","1/3","2/3","3/2","3/5","5/3","7/2","6/5","12/25","18/35","10/9","49/6")))
fixtures=[
 (2,[(0,0,Q(1,2)),(0,1,Q(1)),(1,1,Q(3))],1,(False,False)),
 (2,[(0,0,Q(3)),(0,1,Q(1)),(1,1,Q(1,2))],1,(True,False)),
 (2,[(0,0,Q(3,2)),(0,1,Q(1)),(1,1,Q(2))],1,(False,True)),
 (2,[(0,1,Q(1,2)),(1,0,Q(2))],1,(True,False)),
 (3,[(0,1,Q(7)),(0,2,Q(1)),(2,2,Q(1))],1,(False,False)),
]
for n,G,end,want in fixtures:
    assert dp_test(n,G,end)==brute(n,G,end)==want
counts=[0,0,0,0]
for _ in range(650):
    n=rng.randint(1,5)
    edges=[(i,j,rng.choice(pool)) for i in range(n) for j in range(n) if rng.random()<0.34]
    if rng.random()<0.5:edges+=[(rng.randrange(n),rng.randrange(n),rng.choice(pool))]
    end=rng.randrange(n)
    a=dp_test(n,edges,end)
    assert a==brute(n,edges,end),(n,edges,end,a)
    counts[2*a[0]+a[1]]+=1
assert all(counts)
print("fixed graph/scope sentinels:",len(fixtures),"; random exact graph panels:",sum(counts))
print("regular / finite-only / real-only / both:",*counts)

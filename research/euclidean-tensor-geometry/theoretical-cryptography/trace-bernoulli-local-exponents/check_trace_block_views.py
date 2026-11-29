# Exact block comparison, without using numerical root finding.
import random
from collections import defaultdict
from heapq import heappush, heappop
from math import prod

A = "abcd"
PRIMES = dict(zip(A,(2,3,5,7)))
ALLPAIRS = tuple(a+b for j,a in enumerate(A) for b in A[j+1:])

def canon(s,dep):
    out = []
    ds = [0]*len(s)
    edges = [[] for _ in s]
    for i,a in enumerate(s):
        for j in range(i+1,len(s)):
            b=s[j]
            if a==b or "".join(sorted(a+b)) in dep:
                edges[i].append(j)
                ds[j]+=1
    h=[]
    for i,a in enumerate(s):
        if not ds[i]:
            heappush(h,(a,i))
    while h:
        a,i=heappop(h)
        out.append(a)
        for j in edges[i]:
            ds[j]-=1
            if not ds[j]:
                heappush(h,(s[j],j))
    return "".join(out)

def primitive(s):
    if not s:
        return None
    return next(s[:j] for j in range(1,len(s)+1)
                if len(s)%j==0 and s[:j]*(len(s)//j)==s)

def annotation(s,q):
    return (tuple(s.count(a) for a in A),q)

def product(W,Q,dep):
    P={"":1}
    for w,q in zip(W,Q):
        N=defaultdict(int,P)
        for f,c in P.items():
            N[canon(f+w,dep)]+=q*c
        P=dict(N)
    return P

def check(W,Q,dep):
    W=[canon(w,dep) for w in W]
    a=[annotation(w,q) for w,q in zip(W,Q)]
    tagged=[prod(PRIMES[x] for x in w)*q for w,q in zip(W,Q)]
    assert len(set(a))==len(set(tagged))
    groups=defaultdict(list)
    for j,x in enumerate(a):
        groups[x].append(j)
    views=tuple(sorted(dep))+tuple(A)+("*",)
    run_maps=[]
    for v in views:
        roots=[primitive("x"*len(w) if v=="*" else "".join(x for x in w if x in v))
               for w in W]
        blocks=[]
        r,p=-1,None
        for u in roots:
            if u is None:
                blocks.append(None)
                continue
            if p!=u:
                r+=1
                p=u
            blocks.append(r)
        run_maps.append(blocks)
    whole=[]
    tested=split=joins=0
    for occ in groups.values():
        b=[occ[0]]
        for i,j in zip(occ,occ[1:]):
            truth=(W[i]!=W[j] or
                   any(canon(W[i]+W[k],dep)!=canon(W[k]+W[i],dep)
                       for k in range(i+1,j)))
            visible=any(R[i] is not None and R[i]!=R[j] for R in run_maps)
            assert truth==visible,(W,Q,dep,i,j,truth,visible)
            tested+=1
            if truth:
                split+=1
                whole.append(b)
                b=[]
            else:
                joins+=1
            b.append(j)
        whole.append(b)
    whole.sort(key=lambda b:b[0])
    order=[j for b in whole for j in b]
    T=[(19*j)%37+1 for j in range(len(W))]
    assert product(W,T,dep)==product([W[j] for j in order],[T[j] for j in order],dep)
    return tested,split,joins,whole,groups,views,run_maps

EX=list("adabacada")
ex=check(EX,[1]*len(EX),{"ab","ac"})
b=[indices for indices in ex[3] if all(EX[i]=="a" for i in indices)]
assert list(map(len,b))==[2,1,2]
occ=ex[4][annotation("a",1)]
vs={v:len({R[i] for i in occ}) for v,R in zip(ex[5],ex[6])}
assert vs["ab"]==vs["ac"]==2 and vs["a"]==vs["*"]==1
assert [len(x) for x in check(["ab","ba","ab"],[1,1,1],{"ab"})[3]]==[1,1,1]
R=random.Random(2156960)
hits=[0,0,0]
for trial in range(512):
    dep={v for v in ALLPAIRS if R.getrandbits(1)}
    pool=["".join(R.choice(A) for _ in range(R.randint(1,4))) for _ in range(4)]
    W=[R.choice(pool) for _ in range(R.randint(2,9))]
    Q=[R.choice((1,1,11,13)) for _ in W]
    res=check(W,Q,dep)
    for j in range(3):
        hits[j]+=res[j]
print("trace lists / repeated-annotation gaps / strict cuts / joins:",512,*hits)
print("two-view directed refinements / final sizes:",2,2,2,1,2)
print("PASS exact trace block boundaries and regrouping")

"""Exact finite replay for the quadratic circuit-width gap reduction."""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations, product
from math import isqrt

if not __debug__:
    raise RuntimeError("run without python -O")

def value(bits, E):
    return sum((((bits>>u)^(bits>>v))&1)==s for u,v,s in E)

def opt(n,E):
    A=[value(x,E) for x in range(1<<n)]
    return max(A), A.index(max(A))

cube=[(i,i^(1<<j),1) for i in range(8) for j in range(3) if not(i>>j)&1]
cube.extend((i,i^7,0) for i in range(4))
assert len(cube)==16 and len(set(cube))==16
for b in (0,1):
    for word in range(8):
        mask=sum(((word>>k)&1)<<u for k,u in enumerate((3,5,6)))
        truth=(word.bit_count()&1)==b
        test=[(u,v,s^(b and (3 in (u,v)))) for u,v,s in cube]
        scores=[value(mask+sum(((aux>>k)&1)<<u for k,u in enumerate((1,2,4,7))),test)
                for aux in range(16)]
        assert max(scores)==(12 if truth else 10)

def reduce_cube(n, clauses):
    anchor=n
    names=n+1
    compiled=[]
    for x,y,z,par in clauses:
        d={0:anchor,3:x,5:y,6:z}
        for p in (1,2,4,7):
            d[p]=names
            names+=1
        compiled.extend((d[u],d[v],s^(par and 3 in (u,v))) for u,v,s in cube)
    return names, compiled

for A in ([(0,1,2,0),(1,2,3,1)],[(0,1,2,0),(0,1,2,1)]):
    nn,R=reduce_cube(4,A)
    sat=max(sum((((s>>a)^(s>>b)^(s>>c))&1)==d for a,b,c,d in A) for s in range(16))
    assert opt(nn,R)[0]==10*len(A)+2*sat

def target(n,E,K):
    pref={}
    P=[[] for _ in range(n)]
    N=2*len(E)*K
    for e,(u,v,s) in enumerate(E):
        assert 0<=u<n and 0<=v<n and u!=v and s in (0,1)
        for j in range(K):
            a=2*(e*K+j)
            pref[a,a+1]=e,j
            P[u].append(a)
            P[v].append(a+s)
    cliques=P+[[u^1 for u in S] for S in P]
    edges=set(pref)
    for S in cliques:
        Z=set(combinations(sorted(S),2))
        assert not (Z&pref.keys())
        edges.update(Z)
    return N, sorted(edges), pref, P, cliques

def verify_layout(N,Q,lines):
    L=[-1]*N
    R=[-1]*N
    wid=[-1]*N
    h=0
    for wire,S in enumerate(lines):
        for k,v in enumerate(S):
            assert wid[v]==-1
            wid[v]=wire
            if k:
                L[v]=h
                R[S[k-1]]=h
                h+=1
    assert all(x>=0 for x in wid)
    req=[[] for _ in range(h)]
    for u in range(N):
        if L[u]>=0 and R[u]>=0:
            req[L[u]].append(R[u])
    for u,v in Q:
        if wid[u]==wid[v]:
            if not ((R[u]>=0 and R[u]==L[v]) or (R[v]>=0 and R[v]==L[u])):
                return None
        else:
            for x,y in ((u,v),(v,u)):
                if L[x]>=0 and R[y]>=0:
                    req[L[x]].append(R[y])
    alive=set(range(h))
    order=[]
    while alive:
        z=next((k for k in alive if not any(j in alive for j in req[k])),None)
        if z is None:
            return None
        alive.remove(z)
        order.append(z)
    pos={k:h-1-i for i,k in enumerate(order)}
    for u,v in Q:
        if wid[u]!=wid[v]:
            assert max(pos.get(L[u],-1),pos.get(L[v],-1))<min(pos.get(R[u],h),pos.get(R[v],h))
    return pos

def check_good(n,E,K,lines,cliques,pref):
    H={tuple(sorted((u,v))) for S in lines for u,v in zip(S,S[1:])}
    bad=H-pref.keys()
    assert all(sum(u in S and v in S for u,v in H)<=1 for S in map(set,cliques))
    assert len(bad)<=2*n
    bd={u for x in bad for u in x}
    tainted={e for e in H&pref.keys() if any(x in bd for x in e)}
    assert len(tainted)<=2*len(bad)
    clean=H-bad-tainted
    early=set(S[0] for S in lines if len(S)>1)
    byv=[]
    for S in cliques[:n]:
        flags={u in early for e in clean for u in e if u in S}
        assert len(flags)<=1
        byv.append(next(iter(flags)) if flags else False)
    for e in clean:
        i,_=pref[e]
        u,v,s=E[i]
        assert (byv[u]^byv[v])==s
    assert len(clean)<=K*opt(n,E)[0]

def brute_small(n,E,K):
    N,Q,pref,P,cliques=target(n,E,K)
    best,_=opt(n,E)
    count=maximum=0
    for take in range(1<<len(Q)):
        a=[[] for _ in range(N)]
        chosen=[]
        for z,(u,v) in enumerate(Q):
            if (take>>z)&1:
                a[u].append(v)
                a[v].append(u)
                chosen.append((u,v))
        if max(map(len,a))>2:
            continue
        done=set()
        base=[]
        for i in range(N):
            if len(a[i])<=1 and i not in done:
                S=[i]
                done.add(i)
                while True:
                    Nbr=[v for v in a[S[-1]] if v not in done]
                    if not Nbr:
                        break
                    assert len(Nbr)<=1
                    S.append(Nbr[0])
                    done.add(S[-1])
                base.append(S)
        if len(done)<N:
            continue
        for turns in product((0,1),repeat=sum(len(S)>1 for S in base)):
            it=iter(turns)
            lines=[S[::-1] if len(S)>1 and next(it) else S for S in base]
            if verify_layout(N,Q,lines) is None:
                continue
            count+=1
            maximum=max(maximum,len(chosen))
            check_good(n,E,K,lines,cliques,pref)
    assert K*best<=maximum<=K*best+6*n
    return count

num=0
num+=brute_small(2,[(0,1,1)],3)
num+=brute_small(2,[(0,1,0),(0,1,1)],1)
num+=brute_small(3,[(0,1,1),(0,2,1),(1,2,1)],1)
num+=brute_small(3,[(0,1,0),(1,2,1)],2)
assert num>100

def constructive(n,E,K):
    N,Q,pref,P,cliques=target(n,E,K)
    v,bits=opt(n,E)
    lines=[]
    for (a,b),(e,i) in pref.items():
        u,w,d=E[e]
        stat=(bits>>u)&1
        if ((((bits>>u)^(bits>>w))&1)==d):
            lines.append([b,a] if stat else [a,b])
        else:
            lines.extend(([a],[b]))
    assert len(lines)==N-K*v
    assert verify_layout(N,Q,lines) is not None

constructive(3,[(0,1,1),(0,2,1),(1,2,1)],8)
constructive(4,[(0,1,0),(0,1,1),(2,3,0),(1,3,0),(0,3,1)],7)

def expander(q):
    ans=[]
    for x in range(q):
        for y in range(q):
            u=q*x+y
            for x2,y2 in ((x+2*y,y),(x+2*y+1,y),(x,y+2*x),(x,y+2*x+1)):
                v=q*(x2%q)+(y2%q)
                if u!=v:
                    ans.append((u,v))
    return ans

for q in (2,3,4):
    G=expander(q)
    M=q*q
    deg=Counter(u for e in G for u in e)
    assert max(deg.values())<=8
    for w in range(1,1<<M):
        if w.bit_count()<=M//2:
            boundary=sum((((w>>u)^(w>>v))&1) for u,v in G)
            assert 3*boundary>w.bit_count()

def split(n,E):
    degree=Counter(u for x,y,s in E for u in (x,y))
    at=0
    C,M={},[]
    for u in range(n):
        d=degree[u]
        assert d
        q=isqrt(d-1)+1
        assert d<=q*q<=2*d
        C[u]=iter(range(at,at+d))
        for x,y in expander(q):
            M.extend([(at+x,at+y,0)]*3)
        at+=q*q
    W=[(next(C[u]),next(C[v]),s) for u,v,s in E]
    assert at<=4*len(E) and len(M)<=48*len(E)
    assert max(Counter(u for x,y,_ in W+M for u in (x,y)).values())<=25
    return at,W+M,len(M)

for E in ([(0,1,1),(0,2,1),(1,2,1)],[(0,1,0),(0,1,1),(1,2,0)],[(0,1,1),(0,2,1),(0,3,0),(0,4,1)]):
    n=1+max(max(u,v) for u,v,s in E)
    nn,W,base=split(n,E)
    assert opt(nn,W)[0]==base+opt(n,E)[0]

D=F(1,16)
K=2048
Y=20+2*D+768
G=1-4*D-F(384,K)
assert Y==F(6305,8) and G==F(9,16)
assert G/Y==F(9,12610) and G/Y>F(1,1500)
assert 2*25*K-1==102399
assert F(21,20)>F(49,48)
print("PASS cube tables and two composed source instances; %d exact wire schedules; expansion/majority and gap constants"%num)

"""Small empty-set incidence census in SRG(99,14,1,2). No optional dependencies."""
from itertools import combinations,permutations
from math import comb

def edges(n):return tuple(combinations(range(n),2))
def pairs(u):return tuple(combinations([i for i in range(u.bit_length()) if (u>>i)&1],2))
def rows(n,H):
    r=[0]*n
    for j,(a,b) in enumerate(edges(n)):
        if H>>j&1:r[a]|=1<<b;r[b]|=1<<a
    return tuple(r)
def valid(n,H):
    r=rows(n,H)
    return all((r[a]&r[b]).bit_count()<=2-((r[a]>>b)&1) for a,b in edges(n))
def hosts(n):
    ee=edges(n); idx={p:i for i,p in enumerate(ee)}
    seen=set()
    for h in range(1<<len(ee)):
        if h in seen or not valid(n,h):continue
        for perm in permutations(range(n)):
            seen.add(sum(1<<idx[tuple(sorted((perm[a],perm[b])))] for i,(a,b) in enumerate(ee) if (h>>i)&1))
        yield h
def pairbud(n,h):
    r=rows(n,h)
    return tuple(2-((r[a]>>b)&1)-(r[a]&r[b]).bit_count() for a,b in edges(n))
def legal(n,h,R):
    r=rows(n,h);ee=edges(n);cap=pairbud(n,h)
    if any(((r[a]&R).bit_count())>2-((R>>a)&1) for a in range(n)):return False
    return all(cap[i]>0 for i,(a,b) in enumerate(ee) if (R>>a)&(R>>b)&1)
def signature(n,h,R,own=None):
    r=rows(n,h)
    remote=[(r[a]&R).bit_count() for a in range(n) if a!=own and not ((R>>a)&1)]
    assert max(remote,default=0)<=2
    b=R.bit_count(); t=sum(1 for a,b in pairs(R)if r[a]>>b&1)
    return b,t,tuple(remote.count(c)for c in range(3))
def census(n,h):
    """Yield (subset mask, population) vectors in numeric mask order, including zero entries."""
    r=rows(n,h); ee=edges(n); idx={p:i for i,p in enumerate(ee)}
    P=list(pairbud(n,h)); cnt=[0]*(1<<n)
    allowed=[legal(n,h,u) for u in range(1<<n)]
    hi=sorted((u for u in range(1<<n) if allowed[u] and u.bit_count()>=3),key=lambda u:(-u.bit_count(),u))
    inds=[[idx[p] for p in pairs(u)] for u in hi]
    def go(at):
        if at==len(hi):
            s=[14-row.bit_count() for row in r]
            for i,(a,b) in enumerate(ee):
                mask=(1<<a)|(1<<b);cnt[mask]=P[i]
                if P[i] and not allowed[mask]:return
                s[a]-=P[i];s[b]-=P[i]
            for u in hi:
                if cnt[u]:
                    for a in range(n):
                        if (u>>a)&1:s[a]-=cnt[u]
            if min(s,default=0)<0:return
            for a in range(n):cnt[1<<a]=s[a]
            cnt[0]=99-n-sum(cnt[1:])
            if cnt[0]>=0:yield tuple(cnt)
            return
        u=hi[at];v=inds[at];old=min(P[i] for i in v)
        for k in range(old+1):
            cnt[u]=k
            yield from go(at+1)
            if k<old:
                for i in v:P[i]-=1
        for i in v:P[i]+=old
        cnt[u]=0
    yield from go(0)
def shapes(n,h):
    ee=edges(n); r=rows(n,h); w=c=0
    for tr in combinations(range(n),3):
        f=sum((r[a]>>b)&1 for a,b in combinations(tr,2))
        w+=f==2
    for sq in combinations(range(n),4):
        u=sum(1<<a for a in sq)
        c+=all((r[a]&u).bit_count()==2 for a in sq)
    return h.bit_count(),w,c
def allrows(n):
    for h in hosts(n):
        for cnt in census(n,h):yield h,cnt

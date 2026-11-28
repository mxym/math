#!/usr/bin/env python3
from collections import defaultdict,deque
from functools import lru_cache
from itertools import product
from random import Random

def reach(adj,source):
    seen={source};todo=[source]
    while todo:
        for x in adj[todo.pop()]:
            if x not in seen:seen.add(x);todo.append(x)
    return seen
def paths_from(out,s,goal):
    pred={s:None};todo=deque([s])
    while todo:
        v=todo.popleft()
        if goal(v):
            rev=[]
            while pred[v] is not None:
                v,e=pred[v];rev.append(e)
            return tuple(reversed(rev))
        for t,e in out(v):
            if t not in pred:
                pred[t]=(v,e);todo.append(t)
    return None
def fixture(N,E,final):
    f=[[] for z in range(N)];r=[[] for z in range(N)]
    for i,(p,a,q) in enumerate(E):
        f[p].append(q);r[q].append(p)
    good=reach(f,0);R=set()
    for q in final:R|=reach(r,q)
    good&=R; final=set(final)&good
    if not good:return None
    E=[(p,a,q) for p,a,q in E if p in good and q in good]
    nxt=[defaultdict(list) for z in range(N)]
    for i,(p,a,q) in enumerate(E):nxt[p][a].append((q,i))
    def one(p):
        for es in nxt[p].values():
            yield from es
    def sync(v):
        for a in nxt[v[0]]:
            if all(a in nxt[p] for p in v):
                for step in product(*(nxt[p][a] for p in v)):
                    yield tuple(q for q,i in step),tuple(i for q,i in step)
    for s in good:
        def paired(st):
            for (p,q),(i,j) in sync(st[:2]):
                yield (p,q,st[2] or i!=j),(i,j)
        uv=paths_from(paired,(s,s,False),lambda t:t==(s,s,True))
        if uv is not None:
            u,v=tuple(zip(*uv))
            l=paths_from(one,0,lambda p:p==s)
            r=paths_from(one,s,lambda p:p in final)
            a=l+u+v+r;b=l+v+u+r
            assert a!=b and sorted(a)==sorted(b)
            assert [E[i][1] for i in a]==[E[i][1] for i in b]
            return 'exp',0,0
    full={p:reach(f,p) for p in good}
    rep={p:min(q for q in good if q in full[p] and p in full[q]) for p in good}
    W={(rep[p],rep[q]):0 for p,a,q in E if rep[p]!=rep[q]}
    for p,q in product(good,repeat=2):
        if rep[p]!=rep[q] and paths_from(sync,(p,p,q),lambda v:v==(p,q,q)) is not None:
            W[rep[p],rep[q]]=1
    level={q:0 for q in rep.values()}
    for _ in level:
        for (p,q),w in W.items():level[q]=max(level[q],level[p]+w)
    L={p:level[rep[p]] for p in good}
    d=max(L.values())
    @lru_cache(None)
    def paths(p,s,j):
        if not s:return ((p,()),)
        ans=[]
        for q,i in nxt[p].get(s[0],()):
            if j<0 or L[q]==j:
                ans.extend((end,(i,)+ow) for end,ow in paths(q,s[1:],j))
        return tuple(ans)
    saw=0;bound=0
    for n in range(6):
        for w in product(range(2),repeat=n):
            seen=set();raw=set()
            choices=[(q,u) for q,u in paths(0,w,-1) if q in final]
            bound=max(bound,len(choices))
            for q,u in choices:
                mult=tuple(sorted(u))
                assert mult not in raw;raw.add(mult)
                counters=[0]*(d+1);tags=[];start=0;old=0;part=[]
                for i in u:
                    x,a,y=E[i];j=L[x];counters[j]+=1
                    if L[y]!=j:
                        spells=tuple(E[k][1] for k in part)
                        peers=sorted(e for end,e in paths(old,spells,j) if end==x)
                        tags.append((i,peers.index(tuple(part))+1))
                        part=[];old=y
                    else:part.append(i)
                spells=tuple(E[k][1] for k in part)
                peers=sorted(e for end,e in paths(old,spells,L[q]) if end==q)
                signature=(tuple(counters[:-1]),tuple(tags),q,peers.index(tuple(part))+1)
                assert signature not in seen;seen.add(signature);saw+=1
    return d,saw,bound
def main():
    rng=Random(78132)
    exp=poly=records=dmax=bound=0
    for j in range(220):
        n=3+(j%3)
        # A backbone guarantees the small fixtures are useful.
        E=[(p,rng.randrange(2),p+1) for p in range(n-1)]
        E+= [(rng.randrange(n),rng.randrange(2),rng.randrange(n))
             for _ in range(2+j%10)]
        result=fixture(n,E,{n-1})
        if result[0]=='exp':exp+=1
        else:
            d,c,b=result;poly+=1;records+=c;dmax=max(dmax,d);bound=max(bound,b)
    chains=0
    for d in range(1,5):
        E=[(i,0,i) for i in range(d+1)]+[(i,0,i+1) for i in range(d)]
        observed=fixture(d+1,E,{d})
        assert observed[0]==d
        chains+=1
    print("random polynomial / exponential fixtures / resolved accepted paths / max random degree / max finite slice / exact chain degrees:",
          poly,exp,records,dmax,bound,chains)
if __name__=='__main__':main()

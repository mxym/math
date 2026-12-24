"""All normalized real C8 x three cube frames, and the saturated alternating colors.
No assertion of graph realization; only relabelings and necessary contacts are used.
"""
from itertools import permutations, product, combinations
from collections import Counter
P=list(permutations(range(4)))
index={p:i for i,p in enumerate(P)}
mul=[[index[tuple(a[b[k]] for k in range(4))] for b in P] for a in P]
inv=[next(j for j in range(24) if mul[i][j]==0) for i in range(24)]
four=[i for i,p in enumerate(P) if len({0,p[0],p[p[0]],p[p[p[0]]]})==4]
def matches(w):
    p,q,r,s=w; a={}
    for (i,j),(u,v) in zip(((0,1),(0,2),(1,2)),((0,q),(0,r),(p,s))):
        a[i,j]=u,v;a[j,i]=inv[u],inv[v]
    return a
def orbit(w):
    a=matches(w); out=set()
    for i,j,k in permutations(range(3)):
        for f in (0,1):
            U,V=a[i,j][f],a[i,k][f]
            z=(mul[inv[V]][mul[a[j,k][f]][U]],mul[inv[U]][a[i,j][1-f]],
               mul[inv[V]][a[i,k][1-f]],mul[inv[V]][mul[a[j,k][1-f]][U]])
            for g in range(24):
                out.add(tuple(mul[g][mul[x][inv[g]]] for x in z))
    return out
def phases(w):
    adj=[set() for i in range(24)]
    for (i,j),perms in matches(w).items():
        if i>j:continue
        for s,m in enumerate(perms):
            for x,y in enumerate(P[m]):
                v,t=8*i+4*s+x,8*j+4*s+y;adj[v].add(t);adj[t].add(v)
    assert all(len(row)==2 for row in adj)
    seen=set();cycles=[]
    for v in range(24):
        if v in seen:continue
        par={v:0};queue=[v]
        for x in queue:
            for t in sorted(adj[x]):
                if t not in par:par[t]=1-par[x];queue.append(t)
                elif par[t]==par[x]:return
        seen.update(par);cycles.append(tuple(frozenset(x for x in par if par[x]==s) for s in (0,1)))
    for parts in product(*cycles):
        U=set().union(*parts);record=[]
        for i in range(3):
            S={x-8*i for x in U if x//8==i}
            if len(S)!=4:break
            positive={x for x in S if x<4};negative={x-4 for x in S if x>=4}
            assert len(positive)==len(negative)==2
            record.append(4-len(positive & negative))
        else:yield tuple(sorted(record))
def main():
    dom={(p,q,r,mul[p][s]) for p,q,r,s in product(range(24),four,four,four)}
    assert len(dom)==5184
    todo=dom.copy();reps=[]
    while todo:
        w=min(todo);o=orbit(w);assert w==min(o) and o<=todo
        todo-=o;reps.append((w,len(o)))
    assert len(reps)==36 and sum(x[1] for x in reps)==5184
    h=Counter();out=[]
    for w,n in reps:
        row=Counter(phases(w))
        if row:out.append((w,n,row));h.update(row)
    assert len(out)==6 and all(sum(row.values())==8 for w,n,row in out)
    assert sum(h.values())==48 and min(sum(v<=3 for v in a) for a in h)==2
    for w,n,row in out: print(w,n,sorted(row.items()))
    print("aggregate",sorted(h.items()),"PASS")
if __name__=="__main__":main()

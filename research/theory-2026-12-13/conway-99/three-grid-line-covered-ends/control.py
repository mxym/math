from register import atlas
from itertools import product,combinations,combinations_with_replacement
from pathlib import Path
if not __debug__:raise RuntimeError('enable assertions')
data=Path('controls.dat').read_text().splitlines()
assert len(data)==16
for t,line in enumerate(data):
    js=(1,2)if t//8 else (1,0)
    G,M,A=atlas(js,((t>>2)&1,(t>>1)&1),(0,t&1))
    V=range(47)
    adj=list(map(int,line.split()))
    assert len(adj)==47 and all(0<=v<1<<47 for v in adj)
    assert all(a==a&b for a,b in zip(A,adj))
    L=[{i for i in V if v>>i&1}for v in adj]
    for i in V:
        assert i not in L[i] and all((j in L[i])==(i in L[j])for j in V)
    for g in G:
        assert len(set(g))==len(g)==9
        for i,x in enumerate(g):
            assert L[x]&set(g)=={y for j,y in enumerate(g)if j!=i and (j//3==i//3 or j%3==i%3)}
        for x in set(V)-set(g):assert len(L[x]&set(g))==1
    D={(x,y):14-len(L[x])if x==y else 2-len(L[x]&L[y])-int(x in L[y])for x,y in product(V,repeat=2)}
    assert min(D.values())>=0
    def legal(S,zero=True):
        if zero and any(not D[x,y]for x,y in product(S,repeat=2)):return
        targets=[]
        for g in G:
            a=S&set(g)
            if len(a)>1:return
            if a:continue
            opts=[x for x in g if not zero or D[x,x]and all(D[x,y]for y in S)]
            if not opts:return
            targets.append(opts)
        if not targets:
            yield tuple(sorted(S));return
        for x in min(targets,key=len):yield from legal(S|{x},zero)
    T=list(legal(set()))
    assert len(T)==len(set(T))
    missing={(x,y)for x,y in combinations_with_replacement(V,2)if D[x,y]}
    for s in T:missing.difference_update(combinations_with_replacement(s,2))
    assert missing
    p=min(missing)
    R=next(legal(set(p),False))
    assert any(not D[i,j]for i,j in product(R,repeat=2))
    print(t,'retained',len(T),'missing',len(missing),'example',p,D[p],'relaxed witness',R)


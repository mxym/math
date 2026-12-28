from itertools import combinations
K=range(3)
def charts(x):
    if x==2:
        n=10; double=[(0,1),(0,2)]; mates=[(0,3),(4,5),(6,7),(8,9)]
    else:
        n=9;double=[(0,1),(0,2),(1,2)];mates=[(3,4),(5,6),(7,8)]
    P=set(combinations(range(n),2))-set(mates)-set(double)
    full={e for e in P if e[0]in K}
    shapes=[g for g in combinations(range(n),3)if g[0]in K and set(combinations(g,2))<=P]
    E={g:frozenset(combinations(g,2)) for g in shapes}
    N={e:[g for g in shapes if e in E[g]]for e in full}
    rows=[]
    def rec(required,avail,S):
        if not required:
            rows.append(sorted(sum(1<<i for i in g)for g in double+S));return
        e=min(required)
        for g in N[e]:
            if E[g]<=avail:rec(required-E[g],avail-E[g],S+[g])
    rec(full,P,[]);return rows
if __name__=='__main__':
 for x in [2,3]:
    F=charts(x);print('# x',x,'boards',len(F))
    for f in F:assert all(sum(g>>i&1 for g in f)==5 for i in K);print(len(f),*f)

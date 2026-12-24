"""Necessary q=3 frame words for a four-star of Fano translations, no true 337."""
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

def field(b):
    return sum(1<<j for j in b)
def run():
    D={(p,q,r,mul[p][s]) for p,q,r,s in product(range(24),four,four,four)}
    reps=[]
    while D:
        w=min(D);o=orbit(w);assert o<=D; D-=o;reps.append(w)
    assert len(reps)==36
    local=[field(c) for c in combinations(range(8),3) if 1<=(field(c)&15).bit_count()<=2]
    own=[field(x for x in range(8) if x//4!=i//4 and x%4!=i%4) for i in range(8)]
    R=range(24); sign=[1 if i%8<4 else -1 for i in R]
    seen=Counter();out=Counter()
    for w in reps:
        links=[[0]*8 for _ in range(3)]
        for (i,j),perms in matches(w).items():
            for k,v in enumerate(perms):
                for a,b in enumerate(P[v]):
                    links[i][4*k+a] |= 1<<(8*j+4*k+b)
        nb=sum(links,[])
        tr=[{g:sum(nb[a+8*i] for a in range(8) if (g>>a)&1)
             for g in local} for i in range(3)]
        # For a single cube its cross matching partners are distinct in each of
        # the two other cubes, so the preceding sum equals bitwise union.
        for a in local:
            for b in local:
                if tr[0][a]&(b<<8):continue
                partial=a+(b<<8); forb=tr[0][a]|tr[1][b]
                for c in local:
                    if forb&(c<<16):continue
                    bs=(a,b,c); mask=partial+(c<<16);seen['cross']+=1
                    q=[];perm=[];sum_e=0
                    for v in R:
                        bit=(mask>>v)&1; inside=(own[v%8]&bs[v//8]).bit_count()
                        cross=(nb[v]&mask).bit_count()
                        q.append(3-inside if bit else 1+inside-cross)
                        perm.append(sign[v]*(1-2*bit));sum_e+=bit*inside
                    if min(q)<0:continue
                    seen['necessary']+=1
                    zero=[v for v in R if q[v]==0]
                    assert zero # ensures all Fano k are the same, when 337 absent
                    for eps in (1,-1):
                        if any(eps*perm[v]>0 for v in zero):continue
                        xp=3+sum((g&15).bit_count() for g in bs)
                        if eps<0:xp=15-xp
                        if xp not in (6,7):continue
                        if any(sum((mask>>v)&1 if v//8!=i else 1-((mask>>v)&1)
                                   for v in zero)>3 for i in range(3)):continue
                        three=[v for v in R if q[v]>=3]
                        if any(eps*perm[v]!= (1 if xp==6 else -1) for v in three):continue
                        assert sum_e%2==0
                        out[(17+sum_e//2,xp,len(three))]+=1
    assert seen=={'cross':25260,'necessary':10295}
    assert out=={(20,6,3):1,(20,6,4):4,(20,6,5):33,(20,6,6):56,(22,7,1):108}
    print('normalized frames',len(reps),'named local choices',len(local),'coverage',seen,'retained',out)
run()

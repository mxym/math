from functools import lru_cache
from itertools import permutations
from random import Random

def perm(A):
    n=len(A)
    return sum(all(p[j] in A[j] for j in range(n)) for p in permutations(range(n)))

def fast(A):
    n=len(A)
    masks=[sum(1<<e for e in row) for row in A]
    @lru_cache(None)
    def rec(X,Y):
        if not X:
            return 1
        chosen=0
        opts=0
        best=n+1
        for a in range(n):
            if (X>>a)&1:
                here=masks[a]&Y
                b=here.bit_count()
                if b==0:
                    return 0
                if b<best:
                    chosen=a; opts=here; best=b
        total=0
        while opts:
            z=opts&-opts; opts-=z
            total+=rec(X^(1<<chosen),Y^z)
        return total
    return rec((1<<n)-1,(1<<n)-1)

def gadget(A):
    n=len(A)
    G=[[],[]]
    links=[]
    def V(s):
        x=len(G[s])
        G[s].append(set())
        return s,x
    def E(x,y):
        (f,i),(g,j)=x,y
        assert f!=g
        links.append((i,j) if f==0 else (j,i))
        G[f][i].add(j); G[g][j].add(i)
    port={}
    for side in range(2):
        for v in range(n):
            N=sorted(A[v]) if side==0 else [p for p in range(n) if v in A[p]]
            assert N
            path=[V(side^(j%2)) for j in range(2*len(N)-1)]
            for x,y in zip(path,path[1:]):
                E(x,y)
            for i,w in enumerate(N):
                port[side,v,w]=path[2*i]
    for i in range(n):
        for j in A[i]:
            E(port[0,i,j],port[1,j,i])
    assert len(G[0])==len(G[1])
    assert max(len(row) for rows in G for row in rows)<=3
    start=len(G[0])
    H=[set() for _ in range(start+len(links))]
    for k,(i,j) in enumerate(links):
        H[i].add(start+k)
        H[start+k].update([start+k,j])
    assert all(len(H[i]&H[j])<2 for i in range(len(H)) for j in range(i))
    return G[0],H

rng=Random(1675)
panels=verts_deg=verts_sub=total=0
for n in range(2,6):
    for z in range(20):
        if z in (0,1):
            A=[set(range(n)) for i in range(n)]
        else:
            A=[{v for v in range(n) if v==i or rng.randrange(2)==0} for i in range(n)]
        M=perm(A)
        B,C=gadget(A)
        assert fast(B)==fast(C)==M
        panels+=1; verts_deg+=2*len(B); verts_sub+=2*len(C); total+=M
print("matching panels / degree-three vertices / subdivision vertices / original matchings:",panels,verts_deg,verts_sub,total)

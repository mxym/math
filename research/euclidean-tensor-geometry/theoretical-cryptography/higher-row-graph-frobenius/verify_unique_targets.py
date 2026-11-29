"""Build row-pair witnesses and test target terms by exact integer enumeration."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations
from random import Random

def edge_components(n, edges):
    inc=[[] for _ in range(n)]
    for i,(u,v) in enumerate(edges):
        inc[u].append(i); inc[v].append(i)
    done=set()
    for w in range(n):
        if not inc[w] or w in done:
            continue
        stack=[w]; vs={w}; es=set()
        while stack:
            u=stack.pop()
            for i in inc[u]:
                es.add(i)
                a,b=edges[i]; v=a if b==u else b
                if v not in vs:
                    vs.add(v); stack.append(v)
        done.update(vs)
        yield vs, sorted(es), inc

def multicolor(n, edges, m):
    used=[set() for _ in range(n)]
    answer=[None for _ in edges]
    def visit(i):
        if i==len(edges):
            return True
        u,v=edges[i]
        for c in range(m):
            if c in used[u] or c in used[v]:
                continue
            answer[i]=c
            used[u].add(c); used[v].add(c)
            if visit(i+1):
                return True
            used[u].remove(c); used[v].remove(c)
        return False
    assert visit(0)
    return answer

def unique_target(n, m, triples, q):
    """A triple is the oriented main-term endpoint pair and its exponent, with paired rows implicit."""
    cap=[0]*(m*n)
    rows=[]
    for u,r,v,s,a in triples:
        assert u!=v and r!=s and a>=1
        U,V=m*u+r,m*v+s; UU,VV=m*u+s,m*v+r
        assert len({U,V,UU,VV})==4
        cap[U]+=a; cap[V]+=a
        rows.append((U,V,UU,VV,a))
    assert max(cap,default=0)<q
    @lru_cache(None)
    def solve(k,target):
        if k==len(rows):
            return not any(target)
        u,v,x,y,a=rows[k]
        ans=0
        for swap in range(a+1):
            r=list(target)
            r[u]-=a-swap; r[v]-=a-swap
            r[x]-=swap; r[y]-=swap
            if min(r)>=0:
                ans+=solve(k+1,tuple(r))
        return ans
    assert solve(0,tuple(cap))==1,(n,m,q,triples,cap)

def assignments(n, edges, m):
    """No exceptional all-simple cubic components allowed in this fixture generator."""
    C=multicolor(n,edges,m)
    out=[None]*len(edges)
    for V,I,inc in edge_components(n,edges):
        saturated=all(len(inc[v])==m for v in V)
        repeat=next((e for e,count in Counter(edges[i] for i in I).items() if count>1),None)
        v=None
        if saturated and repeat:
            u,v=repeat
            x,y=[C[i] for i in I if edges[i]==repeat][:2]
            order=[x,y]+[e for e in range(m) if e not in {x,y}]
        elif saturated:
            assert m>=4
            v=edges[I[0]][1]
            N={edges[i][0] for i in inc[v]}
            W=V-N-{v}
            outs=[(a,b) for a,b in (edges[i] for i in I) if a in W and b in W]
            blocks=[s for s,_,_ in edge_components(n,outs)]
            blocks += [{w} for w in W-set().union(*blocks)]
            vcolor={edges[i][0]:C[i] for i in inc[v]}
            banned=[]
            for B in blocks:
                ls=[(u,C[i]) for i in I for u,w in [edges[i]] if u in N and w in B]
                assert len(ls)%m==0
                if len(ls)==m and len({u for u,_ in ls})==m:
                    banned.append(dict((vcolor[u],c) for u,c in ls))
            for t in permutations(range(1,m)):
                order=[0,*t]
                pred={order[j]:order[j-1] for j in range(m)}
                if pred not in banned:
                    break
            else:
                raise AssertionError(banned)
        else:
            order=list(range(m))
        plus={order[j]:order[(j+1)%m] for j in range(m)}
        minus={b:a for a,b in plus.items()}
        for i in I:
            u,w=edges[i]; c=C[i]
            out[i]=(u,c,w,(minus if w==v else plus)[c])
    return out

def full_whisker(n,m,core,colors,q):
    assert all(colors[u]!=colors[v] for u,v,a in core if a)
    Q=q-1
    triples=[(u,colors[u],v,colors[v],a) for u,v,a in core if a]
    for v,r in enumerate(colors):
        for c in range(m):
            if c!=r:
                triples.append((v,c,n+v,(c+1)%m,Q))
    unique_target(2*n,m,triples,q)

def main():
    rng=Random(19499)
    panels=0
    controls=0
    for m in (3,4,5):
        for _ in range(60):
            a,b=rng.randrange(1,4),rng.randrange(1,4)
            n=a+b; values=[0]*n; E=Counter()
            for _ in range(14):
                u,v=rng.randrange(a),rng.randrange(a,n)
                if values[u]<m and values[v]<m and E[u,v]<m-1:
                    E[u,v]+=1; values[u]+=1; values[v]+=1
            if m==3 and any(all(len(inc[u])==m for u in V) and len({list(E.elements())[i] for i in I})==len(I)
                            for V,I,inc in edge_components(n,list(E.elements()))):
                continue
            es=list(E.elements())
            A=assignments(n,es,m)
            for q in (2,3,4):
                unique_target(n,m,[(*t,q-1) for t in A],q)
                panels+=1
    simple=[(u,v) for u in range(4) for v in range(4,8)]
    A=assignments(8,simple,4)
    unique_target(8,4,[(*t,1) for t in A],2); controls+=1
    # Move a four-cycle with +/-1 in the simple saturated cube case.
    E=Counter((u,v) for u in range(3) for v in range(3,6))
    for uv,s in (((0,3),1),((1,4),1),((0,4),-1),((1,3),-1)):E[uv]+=s
    A=assignments(6,list(E.elements()),3)
    for q in (2,3):
        unique_target(6,3,[(*t,q-1) for t in A],q);controls+=1
    wh=0
    for m in (3,4,5):
        for q in (2,3,4,5,7):
            Q=q-1; a=Q//2
            core=[(0,1,Q-a),(1,2,a),(0,2,a)]
            full_whisker(3,m,core,[0,1,2],q);wh+=1
            full_whisker(4,m,[(0,1,Q),(2,3,Q)],[0,1,0,1],q);wh+=1
    print(f"bipartite raw integer target tests: {panels} panels; {controls} saturated simple/reweighted controls")
    print(f"whisker raw integer target tests: {wh} panels (including odd-cycle half-integer optima)")

if __name__=="__main__":
    main()

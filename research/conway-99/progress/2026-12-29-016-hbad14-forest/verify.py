"""Exact high/complete-blind projection. Python standard library only."""
import itertools as I
from collections import Counter
from pathlib import Path
ROWS=[53,77,83,106,154,166,169,212]
def mother():
    deck=[sum(1<<(8+j)for j in range(8)if r>>j&1)for r in ROWS]+[sum(1<<i for i,r in enumerate(ROWS)if r>>j&1)for j in range(8)]
    defs=[[p for p in I.combinations(range(off,off+8),2) if (deck[p[0]]&deck[p[1]]).bit_count()==1]for off in (0,8)]
    assert [len(v)for v in defs]==[8,8]
    assert all(sorted((deck[i]&deck[j]).bit_count()for j in range(i//8*8,i//8*8+8)if j!=i)==[1,1,2,2,2,2,2]for i in range(16))
    allow={}
    for a,b in I.product(*defs):
        ss=a+b;m=sum(1<<u for u in ss); d={u:(deck[u]&m).bit_count()for u in ss}
        if max(d.values())<=1:allow[a,b]=(ss,d)
    out=Counter();off=Counter();forests=Counter()
    for perm in I.permutations(defs[1]):
        p=list(zip(defs[0],perm))
        if any(x not in allow for x in p):continue
        b=[allow[x]for x in p]
        pairs=Counter((u,v)for ss,_ in b for u in ss[:2] for v in ss[2:])
        if any(w>2-((deck[u]>>v)&1)for(u,v),w in pairs.items()):continue
        hv=[0]*16;jv=[0]*16
        for ss,d in b:
            for i,v in enumerate(ss):
                hv[v]+=1-d[v];jv[v]+=d[ss[i^1]]
        # The independently derived single-anchor pair quota bounds hv[v] by one.
        if max(hv)>1:continue
        assert sum(hv)+sum(jv)==32 and sum(hv)%2==0 and min(jv)>=0
        out[sum(hv)]+=1
        blocks=[sum(1<<x for x in ss)for ss,_ in b]
        graph=[{j for j in range(8)if i!=j and (blocks[i]&blocks[j]).bit_count()==2}for i in range(8)]
        visited=set(); comps=0
        for i in range(8):
            if i in visited:continue
            comps+=1;stack=[i];visited.add(i)
            for x in stack:
                new=graph[x]-visited;visited.update(new);stack.extend(new)
        if sum(map(len,graph))//2+comps==8:forests[sum(hv)]+=1
        if sum(hv)==16:
            H=[sum(1<<x for x in b[j][0])for j in(0,1,2,3,4,5,7,6)]
            assert all((H[i]&H[j]).bit_count()==(2 if (i-j)%8 in(1,7)else 0)for i in range(8)for j in range(i))
            assert all(sum((deck[v]&h).bit_count()for v in range(16)if h>>v&1)==2 for h in H)
            P=[next(v for v in range(8)if H[i]&H[i-1]&1<<v)for i in range(8)]
            N=[next(v for v in range(8,16)if H[i]&H[i-1]&1<<v)for i in range(8)]
            ds={tuple(j for j in range(8)if deck[P[i]]>>N[(i+j)%8]&1)for i in range(8)}
            assert len(ds)==1
            off.update(ds)
    assert out=={0:52,2:184,4:336,6:344,8:486,10:248,12:136,14:32,16:2}
    print('PASS all 40320 high pairings, 1820 necessary boards:',sorted(out.items()))
    assert off == {(1,2,4,6):1,(2,3,5,7):1}

    assert forests=={0:50,2:184,4:336,6:344,8:486,10:248,12:136,14:32}
    print("PASS conflict forest: 1816 labelled candidates, h=",sorted(forests.items()))

if __name__=="__main__":mother()

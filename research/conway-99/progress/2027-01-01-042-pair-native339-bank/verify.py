"""All 12-vertex matched two-hexagon roofs. Zhang, Yongxian."""
from itertools import permutations,combinations,product
from collections import Counter
from functools import lru_cache
from math import comb
def run():
 di=[tuple((c+s*i)%6 for i in range(6)) for c in range(6) for s in (-1,1)]
 def inv(p):return tuple(p.index(i) for i in range(6))
 def orbit(p):
    return {tuple(s[q[t[i]]] for i in range(6)) for q in (p,inv(p)) for s in di for t in di}
 all12=4095;C0=63
 bits=lambda t:[i for i in range(12) if t>>i&1]
 pc=int.bit_count
 def graphs(p):
    return [1<<((i-1)%6)|1<<((i+1)%6)|1<<(6+p[i]) for i in range(6)]+[1<<(6+(i-1)%6)|1<<(6+(i+1)%6)|1<<p.index(i) for i in range(6)]
 def six(N,B):
    if not all(pc(N[i]&B)==2 for i in bits(B)):return False
    v=B&-B
    for _ in range(6):
        u=v
        for i in bits(v):u|=N[i]&B
        v=u
    return v==B
 ps=list(permutations(range(6)));done=set();pr=Counter(); hs=Counter();table=Counter();maxi=Counter()
 for p in ps:
    if p in done:continue
    o=orbit(p);done|=o;N=graphs(p);J=range(12)
    assert all(pc(N[i]&N[j])<=2-int(N[i]>>j&1) for i,j in combinations(J,2))
    cuts=[b for b in range(1,4096,2) if pc(b)==6 and six(N,b) and six(N,4095^b)]
    hs[len(cuts)]+=len(o);col={}
    for a in range(4096):
        vs=bits(a)
        if len(vs)!=4 or pc(a&63)!=2:continue
        if any(pc(N[i]&a)>1 for i in vs): continue
        if any(pc(N[i]&N[j])+1>2-int(N[i]>>j&1) for i,j in combinations(vs,2)):continue
        if any(pc(N[i]&a)>2 for i in J if not(a>>i&1)):continue
        col[a]=sum(pc(N[i]&a) for i in vs)//2
    profile=Counter()
    for c in col:
      for d in col:
        e=4095^c^d
        if c>=d or c&d or d>=e or e not in col:continue
        cs=(c,d,e); types=range(3)
        ns=sum(all(pc(A&t)==2 for t in cs) for A in cuts); assert ns>=1
        for mask in range(8):
            edges=[(i,j) for (i,j),k in zip(combinations(types,2),range(3)) if mask>>k&1]
            dp=[sum(i in pair for pair in edges) for i in types]
            if any(col[t]<dp[i] for i,t in enumerate(cs)):continue
            bad=False
            for i,j in edges:
                if any(pc(N[v]&cs[i])>1 for v in bits(cs[j])) or any(pc(N[v]&cs[j])>1 for v in bits(cs[i])):bad=True
            if bad:continue
            if len(edges)==3 and any(any(pc(N[v]&t)!=1 for t in cs) for v in J):continue
            if len(edges)==3:
                pris=0
                for i,j in combinations(range(3),2):
                    for u,v in combinations(bits(cs[i]),2):
                        if v in bits(N[u]):
                            x,=bits(N[u]&cs[j]);y,=bits(N[v]&cs[j]);pris+=bool(N[x]&(1<<y))
                pr[ns,pris]+=1
            profile[len(edges),ns]+=1;maxi[len(edges)]=max(maxi[len(edges)],ns)
    table[len(cuts),max(ns for (es,ns),c in profile.items()) if profile else 0]+=len(o)
    pass
 assert len(done)==720
 assert hs=={1:408,2:288,4:24} and dict(maxi)=={0:4,1:2,2:2,3:2}
 assert set(pr)=={(1,0),(1,2),(1,6),(2,2)}
 for e in range(4):
    assert 3*18<=51+e or e<3
    if e<3:assert 51+e<54
 print('PASS all 720 matchings, uncolored (decompositions:counts)',dict(hs))
 print('PASS colored local maxima by positive edges',dict(maxi),'; literal (splits,prisms)',sorted(pr))
if __name__=='__main__':run()

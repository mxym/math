from fractions import Fraction
from itertools import combinations
from math import prod

def canon(labels):
    d={};return tuple(d.setdefault(x,len(d)) for x in labels)
def parts(n):
    P=[(0,)]
    for _ in range(1,n):
        P=[p+(j,) for p in P for j in range(2+max(p))]
    return P
def meet(p,q):return canon(zip(p,q))
def join(p,q):
    n=len(p); c=list(range(n))
    for i,j in combinations(range(n),2):
        if p[i]==p[j] or q[i]==q[j]:
            a,b=c[i],c[j]
            c=[a if x==b else x for x in c]
    return canon(c)
def rank(P):return len(P)-len(set(P))
def proj_counts(P,w):
    g=[0]*(1+max(P))
    for p,v in zip(P,w):g[p]+=v
    return tuple(g)
def height_S(P,w):
    a=proj_counts(P,w)
    return Fraction(prod(x**x for x in a),prod(x**x for x in w))
def eval_max(P,w,t,mult=1):
    return {r:height_S(r,w)/Fraction(t)**(rank(r)*mult) for r in P}
def winners(H):
    m=max(H.values())
    return [P for P,v in H.items() if v==m]

tables=[
    (1,1),(3,2),(3,1,0),(5,2,1),(1,1,1),(0,3,2,1),
    (9,1,5,2),(1,1,1,1),(2,9,1,0,2),(0,1,0,1,1),(4,3,2,1,1),(1,1,1,1,1)
]
arcs=0; joint=0; shifts=0
for w in tables:
    Ps=parts(len(w))
    probs=[1,2,3,4,6,8,12,16,24,32,64]
    mode=[eval_max(Ps,w,t) for t in probs]
    best=[winners(H) for H in mode]
    for j,ww in enumerate(best):
        for p in ww:
            for q in ww:
                assert meet(p,q) in ww and join(p,q) in ww
                arcs+=1
        for i in range(j):
            for low in best[i]:
                for high in ww:
                    assert meet(low,high)==high
                    joint+=1
        if max(mode[j].values())==1:continue
        M=ww[0]
        for p in ww[1:]:M=meet(M,p)
        pair=next((a,b) for a,b in combinations(range(len(w)),2) if w[a] and w[b] and M[a]==M[b])
        a,b=pair
        refs=[min(qs,key=rank) for qs in best[:j+1]]
        for m in (2,4,8,16,32,64,128):
            good=True
            for direction in (1,-1):
                wn=[m*x for x in w];wn[a]+=direction;wn[b]-=direction
                for i,ref in enumerate(refs):
                    assert proj_counts(ref,wn)==tuple(m*x for x in proj_counts(ref,w))
                    output=eval_max(Ps,wn,probs[i],m)
                    if max(output.values())!=output[ref]:good=False;break
                if not good:break
            if good:break
        assert good
        shifts+=1
print("active meet-join panels / all cross-level memberships / two-sided entropy-face moves:",arcs,joint,shifts)

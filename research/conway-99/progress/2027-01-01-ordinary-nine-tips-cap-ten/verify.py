"""Labelled ordinary-star census, with one marked block."""
from itertools import combinations
from math import comb
from collections import Counter
if not __debug__:raise RuntimeError("assertions required")
def census(j):
    mates=[{2*i,2*i+1} for i in range(j)]
    choices=[set(b) for b in combinations(range(9),4) if not any(m<=set(b) for m in mates)]
    mark={}
    for i,B in enumerate(choices):
        mark.setdefault(sum(v<2*j for v in B),[]).append(i)
    edges=list(combinations(range(9),2))
    W=[sum(1<<k for k,pair in enumerate(edges)if set(pair)<=v)for v in choices]
    near=[sum(1<<i for i,b in enumerate(choices) if len(a&b)<=2) for a in choices]
    packs=Counter()
    def walk(mask,used,shared,labels,blocks,factor,triple=0):
        d=len(blocks)
        if d>=9:
            packs[d,labels.bit_count(),used.bit_count()-d,shared.bit_count()+2*triple.bit_count()]+=factor
            if d==11:return
        while mask.bit_count()+d>=9 and mask:
            i=mask.bit_length()-1
            mask^=1<<i
            new=W[i]
            both=shared|(used&new)
            if new&~both and all(t&~both for t in blocks):
                walk(mask&near[i],used|new,both,labels|V[i],blocks+[new],factor,triple|(shared&new))
    V=[sum(1<<x for x in b)for b in choices]
    for group in mark.values():
        i=group[-1]
        walk(near[i],W[i],0,V[i],[W[i]],len(group))
    assert all(t%d==0 for (d,u,s,P),t in packs.items())
    return len(choices),{(d,u,s,P):t//d for (d,u,s,P),t in sorted(packs.items())}
expected={
 3:{(9,21):(1200,27),(9,22):(26784,24),(9,23):(55728,22),
    (9,24):(38736,21),(10,23):(144,31)},
 4:{(9,23):(96,22)}}
for j in (3,4):
    n,stats=census(j)
    assert n=={3:66,4:48}[j]
    grouped={}
    for (m,k,s,p),t in stats.items():
        assert k==9 and (m!=10 or p==31)
        count,low=grouped.get((m,s),(0,1000))
        grouped[m,s]=count+t,min(low,p)
    assert grouped==expected[j]
    print('mate groups',j,'blocks',n,'(lines,full): (count,min collisions)',grouped)
print('PASS: nine tips allow at most ten ordinary lines')

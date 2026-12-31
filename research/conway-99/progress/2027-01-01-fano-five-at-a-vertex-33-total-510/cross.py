"""Independent enumeration of every labeled six-axis overlap multigraph."""
from itertools import permutations,combinations
from collections import Counter
from math import prod
if not __debug__:raise RuntimeError('enable assertions')
V=range(6)
E=list(combinations(V,2))
pi=list(permutations(range(6)))
terms=[(-1 if sum(p[i]>p[j] for i,j in E)%2 else 1,[tuple(sorted((i,p[i])))for i in V])for p in pi if all(p[i]!=i for i in V)]
def det(tags):
    return sum(sign*prod(1<<tags[e] for e in es)for sign,es in terms)%7
powers={e:3**a for a,e in enumerate(E)}
orbs={}
totals=Counter()
def check(u,h,code):
    assert u in (0,2,4)
    if code not in orbs:
        tags={e:(code//powers[e])%3 for e in E}
        ok=det(tags)in (0,1,2,4)
        totals[u,h,False]+=1
        if ok:totals[u,h,True]+=1
        for p in pi:
            z=sum(powers[tuple(sorted((p[i],p[j])))]*v for (i,j),v in tags.items())
            if z in orbs:assert orbs[z]==(u,h,ok)
            orbs[z]=(u,h,ok)
    assert orbs[code][:2]==(u,h)
    assert code not in done
    done.add(code)
done=set()
d=[0]*6;g=[set()for i in V]
def rec(r,n,h,code):
    if n>12 or n+2*(15-r)<10:return
    if r==15:
        for i,j in E:
            L=g[i]&g[j]
            if len(L)>1 or (L and j in g[i]):return
        check(24-2*n,h,code)
        return
    i,j=E[r]
    for z in range(min(2,4-d[i],4-d[j])+1):
        d[i]+=z;d[j]+=z
        if z==2:g[i].add(j);g[j].add(i)
        rec(r+1,n+z,h+(z==2),code+z*3**r)
        if z==2:g[i].remove(j);g[j].remove(i)
        d[i]-=z;d[j]-=z
rec(0,0,0,0)
assert set(orbs)==done
assert len(done)==83178 and sum(ok for u,h,ok in orbs.values())==56148
for u in (0,2,4):
    print('u',u,'(all, determinant survivors) by h:',[(totals[u,h,False],totals[u,h,True])for h in range(1+(12-u//2)//2)])
print('PASS: independent 83178 labeled overlap graphs, 56148 survive the determinant rule.')

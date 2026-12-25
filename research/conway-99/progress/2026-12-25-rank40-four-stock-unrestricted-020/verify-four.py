"""Finite census for the rank-40 020 split graph. Standard Python 3."""
from collections import Counter
from itertools import combinations, product

def dot(x,y):
    return sum(u*v*w for u,v,w in zip(x,y,(1,1,1,3)))%7
def neg(x): return tuple(-a%7 for a in x)
def sr(x): return (x+3)%7-3
q=(0,0,0,3)
assert dot(q,q)==20%7
v=[x for x in product(range(7),repeat=4) if x<neg(x) and dot(x,x)==13%7 and dot(q,x)==0]
assert len(v)==28
A={x:{y for y in v if y!=x and abs(sr(dot(x,y))) in (2,3)} for x in v}
allcl=[]
def bron(c,p,e):
    if not(p or e):
        allcl.append(c)
        return
    u=max(p|e,key=lambda t:len(A[t]&p))
    for w in sorted(p-A[u]):
        bron(c+(w,),p&A[w],e&A[w]);p.remove(w);e.add(w)
bron((),set(v),set())
assert Counter(map(len,allcl))=={3:28,4:56}
patterns=Counter()
for c in allcl:
    if len(c)!=4: continue
    b=sum(abs(sr(dot(x,y)))==3 for x,y in combinations(c,2))
    patterns[b]+=1
    if b: continue
    t=[c[0]]+[y if sr(dot(y,c[0]))==-2 else neg(y) for y in c[1:]]
    assert all(sr(dot(x,y))==-2 for x,y in combinations(t,2))
    assert all(sum(x[j] for x in t)%7==0 for j in range(4))
    other={x for z in v for x in (z,neg(z)) if sum(sr(dot(y,x)) for y in t)==7}
    assert other==set(map(neg,t))
assert patterns=={0:14,4:42}
print("PASS: 28 rays; maximal cliques 28 triples + 56 fours; all 14 pure fours switch to -2; 14 exact inverse fibers")

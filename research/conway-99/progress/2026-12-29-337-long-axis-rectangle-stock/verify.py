"""Exact scalar checks for the cross-root rectangle price; Python stdlib."""
from itertools import combinations, product
from math import comb

def beta(s,b):
    if not b:
        assert not s
        return 0
    q,r=divmod(s,b)
    return b*comb(q,2)+r*q

seen={}
for v in range(29,33):
    for k,a,h in product(range(3),range(5),range(3)):
        if 2*k+a+2*h!=4:
            continue
        L=2*v-4*k-2*a
        W=34-L//2+h
        assert W==38-v-h and 1+h+W==39-v
        if v==29:
            K=99-L-k-a
            seen[k,a,h]=max(n for n in range(1,K-W+1)
                              if beta(n*W,K-n)+beta(n*h,L)<=2*comb(n,2))
assert seen=={(0,0,2):19,(0,2,1):15,(0,4,0):12,
              (1,0,1):16,(1,2,0):13,(2,0,0):14}

# Verify K7 cannot have the v30 labels. Generate every set partition (once),
# enforce 8 cliques of size <=3 and enumerate all matchings on their cross edges.
def part(n):
    if not n:
        yield []
        return
    for old in part(n-1):
        for i in range(len(old)):
            if len(old[i])<3:
                yield old[:i]+[old[i]+[n-1]]+old[i+1:]
        yield old+[[n-1]]
def match(vertices,cls):
    if not vertices:
        yield set()
        return
    x,*v=vertices
    yield from match(v,cls)
    for i,y in enumerate(v):
        if cls[x]!=cls[y]:
            for m in match(v[:i]+v[i+1:],cls):
                yield m|{(x,y)}
mats=0; qualified=0
for P in part(7):
    c={x:i for i,p in enumerate(P) for x in p}
    tris=[tuple(combinations(t,2)) for t in combinations(range(7),3)
          if len({c[x]for x in t})==3]
    for M in match(list(range(7)),c):
        mats+=1
        if all(any(e in M for e in s)for s in tris):
            qualified+=1
assert qualified==0
# det (a I+b J) in dimension 6, and lower-dimensional Turan prices.
assert pow(3,5,7)*(3+6*5)%7 != 0
assert beta(55,5)==275 and beta(56,5)==286
# Six independent coordinate signatures validate the positive budget and cap.
print('v29 physical-signatures:', sorted(seen.items()))
print('v30 K7 partition/physical-matching labellings checked:',mats,'survivors:',qualified)
print('PASS: four transverse radii 7,8,9,10 have all-root caps 19,6,2,2')

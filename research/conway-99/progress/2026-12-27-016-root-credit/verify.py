from collections import Counter
from itertools import combinations, product

R=(53,77,83,106,154,166,169,212)
C=tuple(sum(((r>>j)&1)<<i for i,r in enumerate(R)) for j in range(8))
def pairs(X):
    return [pq for pq in combinations(range(8),2) if (X[pq[0]]&X[pq[1]]).bit_count()==1]
pc,nc=pairs(R),pairs(C)
assert len(pc)==len(nc)==8
assert all(sum(p in pq for pq in pc)==sum(p in pq for pq in nc)==2 for p in range(8))
hist=Counter()
for a,b in product(pc,nc):
    edges={(p,q) for p in a for q in b if (R[p]>>q)&1}
    ds=[[sum(x[i]==v for x in edges) for v in side] for i,side in enumerate((a,b))]
    if max(max(x) for x in ds)>1: continue
    assert len(edges) in (1,2)
    hits={(p,q) for p in a for q in b if (p,q) not in edges and
          any(p==x or q==y for x,y in edges)}
    assert len(hits)==2
    assert all(sum(x[i]==v for x in hits)==1 for i,side in enumerate((a,b)) for v in side)
    hist[len(edges)]+=1
assert hist=={1:16,2:32}
# Every two co-oriented opposite carriers of a nonedge share at most one tip:
# no228, no026, no230 leave positive one, two or four, with the root nonedge
# embedded across sign classes. In a four-pair the common crossing graph is
# one edge, a two-star or a square (no 2K2 or P4).
shape=Counter()
for mask in range(16):
    e={(i,j) for i,j in product(range(2),repeat=2) if (mask>>(i*2+j))&1}
    d=[sum(x[i]==v for x in e) for i in (0,1) for v in (0,1)]
    if not(len(e)==1 or (len(e)==2 and max(d)==2) or len(e)==4):continue
    for p,q in product(range(2),repeat=2):
        if (p,q) in e:continue
        assert int((p,1-q) in e)+int((1-p,q) in e)<=1
        shape[len(e)]+=1
assert shape=={1:12,2:8}
# h: credited common caps (per carrier); k: cap-tip occurrences, z: mixed
# four-site zero contacts; v: zero-tip contacts. The integral slot check is
# a relaxation, not an extension search. Repeated tips count multiplicity.
models=0; attained=Counter()
for t,s in product(range(3),range(6)):
    rep=int(t==2)
    for h,k,z,v in product(range(2*t+1),range(4*t+1),range(s*t+1),range(s*t+1)):
        if z+v>s*t or not h<=k<=2*h or k>4+rep:continue
        if 8*t>k+20-4*s+rep+s*t+z-v:continue
        assert h+z+2*(2-t)>=max(0,s-2)
        if s==5 and t==2:
            # All tips not at a cap belong to a full wing; no spare duplicate.
            if 8*t>k+s*t+z-v:continue
            assert z>=1+v
        if t==2 and z==0 and h==max(0,s-2) and s>=2:
            assert v<=1
        models+=1
        if t==2 and z==0:attained[s,h,v]+=1
assert models and not any(s==5 for s,h,v in attained)
for s,a,b in product(range(6),range(3),range(3)):
    if (a and a+s>2) or (b and b+s>2):continue
    assert a+b<=2*max(0,2-s)
    if a+b==2*max(0,2-s):assert a==b==max(0,2-s)
for n0,n1,n2,n3,n4 in product(range(43),range(43),[0],[0],[0]):
    # saturated possible multiplicities from zero slack (not graph witnesses)
    if 2*n0+n1!=42: continue
    for n4 in range(43):
        n3=84-2*n4; n2=n4+n0-42
        if n2>=0:
            assert n0+n1+n2+n3+n4==84 and n1+2*n2+3*n3+4*n4==210
print("PASS: H diagrams",dict(hist),"; four-pair opposite-root embeddings",dict(shape),"; relaxed slot tuples",models)
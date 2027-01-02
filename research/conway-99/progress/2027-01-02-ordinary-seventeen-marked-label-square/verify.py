"""Zhang, Yongxian. Four marked five-sites must carry a cycle of repeated labels."""
from pathlib import Path
from itertools import combinations, permutations, product
from hashlib import sha256
import json
import runpy
import sys

here = Path(__file__).resolve().parent
old = Path(sys.argv[2]) if len(sys.argv) > 2 else here.parent / "2027-01-02-ordinary-seventeen-four-marked-fives"
assert sha256((old/"verify.py").read_bytes()).hexdigest() == "dcd8f1de547ace0fb1f808c04a35935c96b595e7970e7b87d982133e8c802489"
domain = runpy.run_path(str(old/"verify.py"))["domain"]
rules = json.loads((here/"prices.json").read_text())
sites = range(4)
edges = list(combinations(sites,2))

def canonical(H):
    return min(tuple(sorted(tuple(sorted((p[a],p[b]))) for a,b in H))
               for p in permutations(sites))

def cycle(H):
    arcs = {v for a,b in H for v in ((a,b),(b,a))}
    return any(all((p[i-1],p[i]) in arcs for i in sites) for p in permutations(sites))

def setup(H):
    # Each repeated label is a singleton class. Order the rest by root, then unused.
    groups = list(H)+[(i,) for i in sites]
    size = [1]*len(H)+[5-sum(i in arc for arc in H) for i in sites]
    if sum(size)<17:
        groups.append(())
        size.append(17-sum(size))
    masks = []
    k = 0
    for a in size:
        masks.append(((1<<a)-1)<<k)
        k += a
    assert k == 17
    roots = [sum(b for b,g in zip(masks,groups) if i in g) for i in sites]
    assert all(b.bit_count()==5 for b in roots)
    return size, masks, roots

def vector(x, counts, hits):
    m,d,e = x
    q = 9-d
    v = [1,m,m*m,e,m*e,m*m*e,q*q,e*q,m*q,q,0]
    for h in hits:
        v.extend([h,e*h,e*m*h,e*q*h])
    v.extend(hits[i]*hits[j] for i,j in edges)
    for i,a in enumerate(counts):
        v.extend([a,e*a,q*a,m*a,e*m*a])
        v.extend(e*a*h for h in hits)
        for b in counts[:i+1]:
            v.extend([a*b,e*a*b])
    return v

def test(H, pairs):
    size, masks, roots = setup(H)
    total = [99,272,816,5,0,0,93,45,0,23,0] + [14,-6,-20,2]*4 + [2]*6
    for i,a in enumerate(size):
        total.extend([16*a,0,0,48*a,0])
        total.extend(-4*(b&masks[i]).bit_count() for b in roots)
        for j,b in enumerate(size[:i+1]):
            total.extend([2*a*b+14*a*(i==j),0])
    assert all(type(c) is int and 0<=i<len(total) and i!=10 for i,c in pairs)
    def value(v):
        assert len(v)==len(total)
        return sum(v[i]*c for i,c in pairs)
    rhs = value(total)
    def counts(q):return tuple((q&mask).bit_count() for mask in masks)
    for b in roots:
        rhs -= value(vector((5,10,1),counts(b),(0,)*4))
    assert rhs<0
    columns = set()
    for x in domain:
        m,d,e = x
        if x==(5,10,1) or (e<0 and m==0):continue
        inside = e*(m+6-d)
        assert inside in (0,1)
        for labels in combinations(range(17),m):
            q = sum(1<<a for a in labels)
            overlaps = [(q&b).bit_count() for b in roots]
            if e==1:
                if max(overlaps)>1 or inside and (q & ((1<<len(H))-1)):continue
                flags = product(*[(0,) if t or inside else (0,1) for t in overlaps])
            else:
                if max(overlaps)>2:continue
                flags = [tuple(int(t==2) for t in overlaps)]
            for h in flags:
                if inside and any(h):continue
                if any(h[i] and h[j] and (e==1 or not (q>>a&1)) for a,(i,j) in enumerate(H)):continue
                if e<0 and not inside and any((q>>a&1) and not (h[i] or h[j]) for a,(i,j) in enumerate(H)):continue
                columns.add((x,counts(q),h))
    assert columns and min(value(vector(*item)) for item in columns)>=0
    print("H",H,"columns",len(columns),"strict target",rhs)
    return len(columns)

graphs = sorted({canonical(H) for k in range(3,7) for H in combinations(edges,k)},key=lambda h:(len(h),h))
bad = [H for H in graphs if not cycle(H)]
assert len(graphs)==7 and len(bad)==len(rules)==4
assert [test(H,r) for H,r in zip(bad,rules)] == [233,233,234,481]
print("PASS every (5,23) cut forces a repeated-label square on the four marked roots")

"""Zhang, Yongxian. Empty sites of a (5,23) coherent seventeen: root and flip certificates."""
from itertools import combinations, permutations, product
from pathlib import Path
from hashlib import sha256
import sys, json

here=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'2027-01-02-ordinary-seventeen-triply-covered'
assert sha256((src/'geometry.py').read_bytes()).hexdigest()=='365ab5a63c6ea23b2f1c2ae0f3be4e7b159f94152276857c0eb319544b1014c3'
assert sha256((src/'marks.json').read_bytes()).hexdigest()=='566791e5287c6791ff37165c52124b8dbaa736a47d4fed9dc3501902f84f7b35'
sys.path.insert(0,str(src.resolve()))
from geometry import data, total as totals, glob, row, tar, dot
def get(cut):
    batches,=[s for b,s,_,_ in json.loads((src/'marks.json').read_text()) if tuple(b)==cut]
    sites,flags=data(cut)
    sites=set(sites)
    for batch in batches:
        drop=set()
        for x,c in batch:
            x=tuple(x)
            assert x in sites and x not in drop and all(type(i) is int for i in c)
            goal=tuple(u-v for u,v in zip(totals(cut),glob(x),strict=True))+tar(cut,x)
            assert dot(c,goal)<0
            assert all(dot(c,glob(y)+row(x,y,h,l))>=0 for y in sites for h,l in flags(x,y))
            drop.add(x)
        sites-=drop
    return sites
domain=get((5,23))
again={r:get((3,4*r-5)) for r in (5,6)}
assert {(d,e) for m,d,e in domain if not m and e>0}=={(5,1),(6,1)}
assert all(m for m,d,e in get((7,23)))
assert all(m<=2 for m,d,e in domain if e==-1 and m+6==d and (m,d-1,e) in again[6])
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

def diagram(H):
    size, masks, roots = setup(H)
    total = [99,272,816,5,0,0,93,45,0,23,0] + [14,-6,-20,2]*4 + [2]*6
    for i,a in enumerate(size):
        total.extend([16*a,0,0,48*a,0])
        total.extend(-4*(b&masks[i]).bit_count() for b in roots)
        for j,b in enumerate(size[:i+1]):
            total.extend([2*a*b+14*a*(i==j),0])
    def counts(q):return tuple((q&mask).bit_count() for mask in masks)
    for b in roots:
        total=[a-v for a,v in zip(total,vector((5,10,1),counts(b),(0,)*4),strict=True)]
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
    return masks,roots,total,columns

def audit(H,case,r,a):
    masks,roots,total,columns=case
    key=f'{len(H)}-{r}-'+''.join(map(str,a))
    p=rules[key]
    assert ((0,r,1),(0,)*len(masks),a) in columns
    z=vector((0,r,1),(0,)*len(masks),a)
    rhs=[u-v for u,v in zip(total,z,strict=True)]
    s=sum(a)
    rhs.extend([14-s,14-2*r-s,-5*s,3*(9-r)+5+s])
    rhs.extend(2-i for i in a)
    rhs.extend(-sum(a[i]*(b&mask).bit_count() for i,b in enumerate(roots)) for mask in masks)
    assert all(type(i) is int and 0<=i<len(rhs) and type(v) is int for i,v in p)
    def val(x):
        assert len(x)==len(rhs)
        return sum(x[i]*v for i,v in p)
    gap=-val(rhs)
    assert gap>0
    num=0
    for x,c,h in columns:
        m,d,e=x
        for t in (0,1):
            if (m,d+t*e,e) not in again[r]:continue
            if dot(h,a)>2-t:continue
            col=vector(x,c,h)+[t*w for w in (1,e,e*m,e*(9-d),*h,*[e*v for v in c])]
            assert val(col)>=0
            num+=1
    print(key,num,gap)
    return key

graphs=sorted({canonical(H) for k in range(4,7) for H in combinations(edges,k) if cycle(H)},key=len)
assert list(map(len,graphs))==[4,5,6]
used=set()
for H in graphs:
    case=diagram(H)
    sym=[p for p in permutations(sites) if set(tuple(sorted((p[i],p[j]))) for i,j in H)==set(H)]
    used.add(audit(H,case,5,(0,)*4))
    for a in product((0,1),repeat=4):
        if not any(a) or any(a[i]*a[j] for i,j in H):continue
        if a==min(tuple(a[i] for i in p) for p in sym):used.add(audit(H,case,6,a))
    assert max(sum(a) for a in product((0,1),repeat=4) if not any(a[i]*a[j] for i,j in H))<=2
    if len(H)>4:assert 6+(6-len(H))<8
assert len(used)==9 and used==set(rules)

# A possible second empty station is now known to miss both z and all four roots.
H=graphs[0]
masks,roots,total,columns=diagram(H)
holes=[ij for ij in edges if ij not in H]
pairs=json.loads((here/'second.json').read_text())
def evaluate(v):
    assert len(v)==224
    return sum(v[j]*a for j,a in pairs)
assert all(type(j) is int and 0<=j<224 and type(a) is int for j,a in pairs)
z=vector((0,6,1),(0,)*len(masks),(0,)*4)
rhs=[u-v for u,v in zip(total,z,strict=True)]+[14,2,0,14]+[2]*4+[0]*len(masks)+[1,1,1]
assert evaluate(rhs)<0 and evaluate([0]*223+[-1])>=0
count=0
for x,c,h in columns:
    m,d,e=x
    for t in (0,1):
        if (m,d+t*e,e) not in again[6]:continue
        if t and not any(h) and m+6==d:continue
        if not m and (x!=(0,6,1) or any(h) or t):continue
        col=vector(x,c,h)+[t*w for w in (1,e,e*m,e*(9-d),*h,*[e*v for v in c])]
        col+=[t*h[a]*h[b] for a,b in holes]+[int(not m)]
        assert evaluate(col)>=0
        count+=1
assert count==683
print("second empty",count,-evaluate(rhs))
print("PASS at most one site is empty")
print("PASS an empty site forces a bare label square, with one tip over each diagonal")

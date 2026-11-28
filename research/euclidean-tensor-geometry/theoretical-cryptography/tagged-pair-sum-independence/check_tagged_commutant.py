"""Exact commutants versus independently supplied probability-product cuts."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

def transpose(a): return list(map(list, zip(*a)))
def mul(a,b): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def eye(d): return [[Q(i==j) for j in range(d)] for i in range(d)]
def flat(a): return [x for row in a for x in row]
def rref_add(basis, row):
    row=list(map(Q,row))
    for p,v in sorted(basis.items()):
        if row[p]:
            z=row[p];row=[x-z*y for x,y in zip(row,v)]
    pivot=next((i for i,x in enumerate(row) if x),None)
    if pivot is None:return
    z=row[pivot];row=[x/z for x in row]
    for p,v in list(basis.items()):
        if v[pivot]:
            z=v[pivot];basis[p]=[x-z*y for x,y in zip(v,row)]
    basis[pivot]=row
def inverse(a):
    d=len(a);bas={}
    for row,iv in zip(a,eye(d)):rref_add(bas,row+iv)
    assert sorted(bas)==list(range(d))
    return [bas[i][d:] for i in range(d)]
def nullspace(rows,n):
    bas={}
    for row in rows:rref_add(bas,row)
    fans=[]
    for free in sorted(set(range(n))-set(bas)):
        v=[Q(0)]*n;v[free]=Q(1)
        for p,w in bas.items():v[p]=-w[free]
        fans.append(v)
    return fans
def family(laws,d):
    all_b=[]; ds=[]; nc=Q(1,len(laws))
    g=[[Q(0)]*d for _ in range(d)]
    for law in laws:
        b=defaultdict(lambda:[[Q(0)]*d for _ in range(d)])
        for (x,px),(y,py) in combinations(law,2):
            diff=tuple(a-b for a,b in zip(x,y));addon=tuple(a+b for a,b in zip(x,y))
            ds.append(diff);m=b[addon]
            for i in range(d):
                for j in range(d):
                    q=px*py*diff[i]*diff[j];m[i][j]+=q;g[i][j]+=nc*q
        all_b.extend(b.values())
    gi=inverse(g)
    gens=[mul(b,gi) for b in all_b]
    def equations():
        for a in gens:
            for i in range(d):
                for j in range(d):
                    row=[Q(0)]*(d*d)
                    for k in range(d):
                        row[i*d+k]+=a[k][j]
                        row[k*d+j]-=a[i][k]
                    yield row
    ns=[ [v[i*d:(i+1)*d] for i in range(d)] for v in nullspace(equations(),d*d)]
    groups=defaultdict(list)
    for v in set(ds):
        k=next(i for i,w in enumerate(v) if w);sig=[]
        for a in ns:
            av=[sum(x*y for x,y in zip(row,v)) for row in a];q=av[k]/v[k]
            if any(x!=q*y for x,y in zip(av,v)):break
            sig.append(q)
        else:groups[tuple(sig)].append(v)
    return ns,list(groups.values()),len(all_b)

def independent(law,inds):
    d=len(law[0][0]);others=sorted(set(range(d))-set(inds))
    a=defaultdict(Q);b=defaultdict(Q);p={}
    for x,w in law:
        u=tuple(x[j] for j in inds);v=tuple(x[j] for j in others)
        p[u,v]=w;a[u]+=w;b[v]+=w
    return all(p.get((u,v),0)==ma*mb for u,ma in a.items() for v,mb in b.items())

def mix(laws,d,rng):
    M=[[1 if i==j else (rng.randrange(-3,4) if i>j else 0) for j in range(d)] for i in range(d)]
    perm=list(range(d));rng.shuffle(perm);M=[M[j] for j in perm]
    shift=[[Q(rng.randrange(-2,3),3) for _ in range(d)] for _ in laws]
    out=[[(tuple(sum(s*t for s,t in zip(row,x))+u for row,u in zip(M,v)),w)
          for x,w in law] for law,v in zip(laws,shift)]
    return out,M

def rectangle_law(d,blocks,rng,alphabet=None,random_weights=True):
    ww=[]
    for ids in blocks:
        opts=list(product(*(range(alphabet[j]) if alphabet else range(2) for j in ids)))
        ws=[rng.randrange(1,18) if random_weights else 1 for _ in opts]
        ww.append([(x,Q(w,sum(ws))) for x,w in zip(opts,ws)])
    out=[]
    for atoms in product(*ww):
        v=[0]*d;p=Q(1)
        for ids,(a,b) in zip(blocks,atoms):
            for j,xx in zip(ids,a):v[j]=xx
            p*=b
        out.append((tuple(v),p))
    return out

def main():
    rng=Random(7539827); count=cuts=gens=blocks_verified=0
    for d in range(2,6):
        for _ in range(8):
            kinds=[]; one=rectangle_law(d,[[i] for i in range(d)],rng,random_weights=False)
            for t in range(2):
                split=defaultdict(list)
                for i in range(d):split[rng.randrange(d)].append(i)
                alph=[(1 if rng.randrange(4)==0 else 2) for i in range(d)]
                kinds.append(rectangle_law(d,list(split.values()),rng,alph))
            orig=[one]+kinds; laws,M=mix(orig,d,rng);mi=inverse(M)
            ns, result, n=family(laws,d)
            cm=[]
            for vs in result:
                unmix=[[sum(q*r for q,r in zip(row,v)) for row in mi] for v in vs]
                ids={i for v in unmix for i,x in enumerate(v) if x}
                bas={}
                for v in unmix:rref_add(bas,v)
                assert len(bas)==len(ids);cm.append(ids)
            assert len(ns)==len(cm)
            assert sorted(j for c in cm for j in c)==list(range(d))
            for mask in range(1<<d):
                s=[j for j in range(d) if mask>>j&1]
                reference=all(independent(c,s) for c in orig)
                assert reference==all((not m.intersection(s)) or m.issubset(s) for m in cm)
                cuts+=1
            count+=1;gens+=n;blocks_verified+=len(cm)
    # Neither conditional law here spans the whole model, but their pooled span does.
    laws=[[((0,0),Q(1,2)),((1,0),Q(1,2))],[((0,0),Q(1,3)),((0,3),Q(2,3))]]
    laws,M=mix(laws,2,rng)
    rr, gg, nn=family(laws,2)
    assert len(rr)==len(gg)==2 and nn==2
    print("tagged tables / checked cuts / pair-sum matrices / finest blocks; singular-only:",
          count,cuts,gens,blocks_verified,len(gg))
main()

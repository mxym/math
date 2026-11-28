"""Independent exact character, square-class, and pairing checks."""
from collections import Counter
from itertools import combinations, product

# Abstract cubic Heisenberg normal form: A^i B^j C^k.
def hmul(a,b):
    i,j,k=a
    x,y,z=b
    return ((i+x)%3,(j+y)%3,(k+z+j*x)%3)
H=tuple(product(range(3),repeat=3))
I=(0,0,0)
assert all(hmul(hmul(a,b),c)==hmul(a,hmul(b,c)) for a,b,c in product(H,repeat=3))
assert all(hmul(hmul(h,h),h)==I for h in H)
assert {hmul(a,b) for a,b in product(H,repeat=2)}==set(H)
quotient={h[:2] for h in H}
assert len(quotient)==9 and len([h for h in H if h[:2]==(0,0)])==3

def roota(k):
    return ((1,0),(0,1),(-1,-1))[k%3]
def add(u,v):
    return (u[0]+v[0],u[1]+v[1])

chars=[]
for a,b in product(range(3),repeat=2):
    chars.append(tuple(roota(a*i+b*j) for i,j,k in H))
assert len(set(chars))==9
for kappa in (1,2):
    # On a basis indexed by t, generator A is diagonal z^(kappa*t);
    # B sends t -> t-1 and the central element is z^kappa.
    ch=[]
    for i,j,k in H:
        v=(0,0)
        for t in range(3):
            target=(t-j)%3
            if target==t:
                v=add(v,roota(kappa*(i*target+k)))
        ch.append(v)
    chars.append(tuple(ch))
assert len(set(chars))==11 and [h[0] for h in chars]==[(1,0)]*9+[(3,0)]*2
ch15=tuple((sum(X[i][0] for X in chars),sum(X[i][1] for X in chars)) for i in range(27))
ch6=tuple(add(chars[-1][i],chars[-2][i]) for i in range(27))
assert ch15==tuple((0 if i or j else 15 if k==0 else 6,0) for i,j,k in H)
assert ch6==tuple((0 if i or j else 6 if k==0 else -3,0) for i,j,k in H)
assert all(all(v==(0,0) or chi[i]==(1,0) for i,v in enumerate(ch15)) for chi in chars[:9])
print("cubic group/trace fixture: 19683 associativity triples, 9 linear + 2 cubic characters")

def square_class(z):
    p=2
    r=set()
    while p*p<=z:
        e=0
        while z%p==0:
            z//=p; e^=1
        if e: r.add(p)
        p+=1
    if z>1: r.add(z)
    return frozenset(r)

classes=[square_class(q) for q in (3,13,5,31,7,57)]
support={frozenset()}
for i,v in enumerate(classes,1):
    assert v and 2 not in v and v not in support
    support |= {u^v for u in support}
    assert len(support)==2**i
assert len(support)==64 and all(2 not in x for x in support)
print("quadratic determinant classes: 64 distinct parity vectors; no nontrivial 2-power conductor part")

# Test maximal isotropic sizes directly in all small alternating matrices.
seen=Counter()
for p,maxdim in ((2,4),(3,4),(5,3)):
    for n in range(maxdim+1):
        vset=tuple(product(range(p),repeat=n))
        pos=tuple(combinations(range(n),2))
        zero=(0,)*n
        for es in product(range(p),repeat=len(pos)):
            M=[[0]*n for _ in range(n)]
            for (i,j),e in zip(pos,es):
                M[i][j]=e; M[j][i]=(-e)%p
            cov={x:tuple(sum(a*b for a,b in zip(row,x))%p for row in M) for x in vset}
            def pair(x,y): return sum(a*b for a,b in zip(cov[x],y))%p
            radical={x for x in vset if cov[x]==zero}
            B=[]
            sub={zero}
            for x in vset:
                if x in sub or any(pair(x,y) for y in B): continue
                B.append(x)
                sub={tuple((a+t*b)%p for a,b in zip(u,x)) for u,t in product(sub,range(p))}
            orth={x for x in vset if not any(pair(x,y) for y in B)}
            assert sub==orth and radical<=sub
            assert len(sub)**2==len(vset)*len(radical)
            seen[p]+=1
assert seen=={2:76,3:761,5:132}
print("alternating pairing tables: 969 forms (76/761/132), all maximal isotropic identities exact")

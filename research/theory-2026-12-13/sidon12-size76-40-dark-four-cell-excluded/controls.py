"""Independent local checks in one coordinate system for the dimension-five proof."""
from itertools import combinations, product
from collections import Counter
from functools import reduce
from operator import xor
def dot(a,b):return (a&b).bit_count()%2
def bits(S):return sum(1<<t for t in S)
def planes(S):
    return sorted({tuple(sorted((x,y,x^y))) for x,y in combinations(S,2)if x and y})
def polar_support(Q):
    M=[sum((((Q>>t)^(Q>>(t^b))^(Q>>b))&1)*b for b in (1,2,4,8,16))for t in range(32)]
    return set(M)
A=[set(x for x in range(32)if not x&e)for e in (4,8,16)]
D=[[(set(U),bits(t for t in range(32)if not any(dot(t,u)for u in U)))for U in planes(S)]for S in A]
assert all(len(d)==35 for d in D)
def Qs(a,b,c):
    # Shared mixed coefficients; e_i has bit i+2, r_i has integer mask i+1.
    va=[bits(t for t in range(32)if dot(t,4<<i) and dot(t,i+1)^(a>>i&1))for i in range(3)]
    return [va[i-1]^va[i-2]^bits(t for t in range(32)if dot(t,z)^(h*int(t%4==3)))for i,(z,h)in enumerate(zip(b,c))]
# Generate every degree-1/2 polynomial with zero constant in five variables.
basis=(1,2,4,8,16)
mono=[bits(t for t in range(32) if t&m==m)for m in range(1,32)if m.bit_count() in (1,2)]
universe=[0]
for h in mono:universe.extend([q^h for q in universe])
assert len(universe)==len(set(universe))==32768
options=[set() for i in range(3)]
for q in universe:
    if q.bit_count()!=12:continue
    # Classify the mixed entries of the polar form directly.
    supp=polar_support(q)
    if supp not in A:continue
    i=A.index(supp)
    def B(x,y):return ((q>>x)^(q>>y)^(q>>(x^y)))&1
    if any(B(x,y)for x,y in combinations((4,8,16),2)):continue
    if any(B(4<<j,h)!=int(i!=j and bool((j+1)&h)) for h in (1,2)for j in range(3)):continue
    options[i].add(q)
literal={(u,v,u^v)for u,v in product(*options[:2])if u^v in options[2]}
print('all 15-coefficient polynomials, normal shape sizes, literal triples',len(universe),list(map(len,options)),len(literal))
normal=set()
rows=Counter()
survivors=[]
for a in range(8):
    for b0,b1,c0,c1 in product(range(4),range(4),range(2),range(2)):
        Q=Qs(a,(b0,b1,b0^b1),(c0,c1,c0^c1))
        assert not reduce(xor,Q)
        if any(q.bit_count()!=12 for q in Q):continue
        assert list(map(polar_support,Q))==A
        normal.add(tuple(Q))
        rows[a,'Q']+=1
        bright=((1<<32)-1)^(Q[0]|Q[1]|Q[2])
        assert bright.bit_count()==14
        counts=Counter(t%4 for t in range(32)if bright>>t&1)
        assert sorted(counts.values())==([2,4,4,4]if a.bit_count()%2 else [2,2,2,8])
        allowed=[[v for v in d if not v[1]&q]for d,q in zip(D,Q)]
        assert all(len(s)==6 for s in allowed)
        for t in product(*allowed):
            rows[a,'planes']+=1
            (u,x),(v,y),(w,z)=t
            if u&v or v&w or u&w:continue
            rows[a,'disjoint']+=1
            if (x^y^z)&bright!=bright:continue
            rows[a,'parity']+=1
            assert a==0
            survivors.append((Q,t))
assert literal==normal
print('a, quadratic triples, minority triples, disjoint, odd cover')
for a in range(8):
    print(f'{a:03b}'[::-1],*(rows[a,k] for k in ('Q','planes','disjoint','parity')))
if survivors:
    Q,t=survivors[0]
    print('an a=000 parity witness only; Q masks then plane triples',Q,*[sorted(u)for u,x in t])
# Separate test of the matching obstruction in dimension four.
def linear(cols):
    return [reduce(xor,(c for i,c in enumerate(cols) if x>>i&1),0)for x in range(16)]
def GL(cols=(),S=frozenset({0})):
    if len(cols)==4:yield linear(cols);return
    for x in range(1,16):
        if x not in S:yield from GL(cols+(x,),S|{x^y for y in S})
P=list(map(set,planes(range(16))))
tot=cnt=0
from hashlib import sha256
digest=sha256()
ordered=[]
valid=[]
cross=Counter()
for T in GL():
    tot+=1
    cols=tuple(T[i] for i in (1,2,4,8))
    assert sorted(T)==list(range(16))
    ordered.append(cols)
    digest.update(bytes(cols))
    if any(T[T[x]]^T[x]^x for x in (1,2,4,8)):continue
    cnt+=1
    valid.append(cols)
    for U in P:
        V={T[x]for x in U}
        cross[len(U&V)]+=1
assert tot==20160 and len(P)==35 and cnt and not cross[1]
assert len(ordered)==len(set(ordered))==15*14*12*8 and ordered==sorted(ordered)
print('all ordered column bytes SHA256',digest.hexdigest())
print('all polynomial maps, four columns each',valid)
print('GL4 maps, T satisfying polynomial, intersection counts (nonzero vectors)',tot,cnt,sorted(cross.items()))

# The two samples in the previous paper are in aggregate dimension SIX,
# not in dimension five. Keep their actual placements in the quotient F.
good=[[0,1,4,5,48,50,56,58,32,35,44,47],[0,1,16,17,60,62,28,30,40,43,24,27],[2,3,22,23,15,13,39,37,9,10,53,54]]
bad=[[0,1,2,3,16,20,24,28,32,37,42,47],[0,1,2,3,4,20,36,52,8,25,42,59],[0,1,2,3,16,4,56,44,32,53,10,31]]
def Walsh(P):return [sum(1-2*dot(t,x)for x in P)for t in range(64)]
def prod(H):return Counter(x*y*z for x,y,z in zip(*map(Walsh,H)))
assert prod(good)=={0:36,-64:27,1728:1}
assert prod(bad)[64]>0
assert all([v//4%2 for v in Walsh(x)]==[v//4%2 for v in Walsh(y)]for x,y in zip(good,bad))
C=[[x>>2 for x in p[::2]]for p in good]
assert all(len(set(c))==6 for c in C)
assert sum(not(x^y^z) for x,y,z in product(*C))==6
assert all(not(x^y^z) for x,y,z in zip(*C))
match=[{c[j]^c[j+1] for j in (0,2,4)}for c in C]
assert all(len(p)==3 for p in match)and all(not(a&b)for a,b in combinations(match,2))
print('prior full-support phase controls, good and bad',sorted(prod(good).items()),sorted(prod(bad).items()))
print('good matching plane directions',*[sorted(p)for p in match])


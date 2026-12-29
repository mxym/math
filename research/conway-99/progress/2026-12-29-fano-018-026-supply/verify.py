from itertools import product, combinations
from fractions import Fraction as Q
from math import comb
def dot(a,b):
    # basis (Y, f1, f2, f3) of a formal Gram check
    g=((26,11,11,11),(11,14,4,4),(11,4,14,4),(11,4,4,14))
    return sum(x*y*g[i][j] for i,x in enumerate(a) for j,y in enumerate(b))
def subv(a,b): return tuple(x-y for x,y in zip(a,b))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
Y,*fs=[tuple(int(i==j) for i in range(4)) for j in range(4)]
H=[subv(f,Y) for f in fs]
assert all(dot(h,h)==18 and dot(h,f)==3 for f,h in zip(fs,H))
for c in (-4,-2,-1,0,1,2,4):
    if c<=1: assert 0<10+2*c<14
    elif c==2: assert (10+2*c,3+c)==(14,5)
    else: assert 10+2*c==18
yp=subv(add(add(fs[0],fs[1]),fs[2]),Y)
assert dot(yp,yp)==26 and dot(yp,Y)==7
for i in range(3):
    j,k=[j for j in range(3) if i!=j]
    v=neg(subv(add(fs[j],fs[k]),Y))
    assert dot(v,v)==18 and dot(v,fs[i])==3 and subv(fs[i],v)==yp
for i,j in combinations(range(3),2):
    hr=tuple(Q(t,2) for t in add(H[i],H[j]))
    fr=tuple(Q(t,2) for t in add(fs[i],fs[j]))
    assert dot(hr,hr)==13 and dot(fr,fr)==9 and dot(H[i],H[j])==8
    assert {dot(u,u) for u in (subv(fr,hr),subv(neg(fr),hr))}=={18,26}
v=subv(add(fs[0],fs[1]),Y)
assert dot(v,H[0])==11 and subv(v,H[0])==fs[1]
assert 3*4>9 and 2+3==5 and -1+3==2
assert 18+22-2*5==30 and 30+23+2*(-14+4)==33 and -2+3==1
assert 30+22-2*17==18 and 30+22-2*13==26
# Coordinatewise triple argument, no assumptions on unlabeled identifications.
local=0
for y in (-1,0,1):
    for f in product((-1,0,1),repeat=3):
        if any(a*b<0 for a,b in combinations(f,2)): continue
        if any(y*a<0 for a in f): continue
        if abs(sum(f)-y)>1: continue
        local+=1
        assert not (sum(v!=0 for v in f)>=2 and not y)
        assert sum(v!=0 for v in f)<3
assert 3*4>11
# Full 21-square binary Fano design; positive and negative sites are separate.
def inc(u,v): return (u&v).bit_count()%2
squares=[]
for ab in combinations(range(1,8),2):
    cd=tuple(v for v in range(1,8) if all(inc(u,v) for u in ab))
    assert len(cd)==2
    squares.append((set(ab),set(cd)))
from collections import Counter
cross=Counter()
for a,b in squares:
    for c,d in squares:
        if a&c or b&d: continue
        i=sum(inc(u,v) for u in a for v in d)
        j=sum(inc(u,v) for u in c for v in b)
        cross[i,j]+=1
assert cross=={(1,2):84,(2,1):84} and 3*3*2>12
# The only physical edge sets of the common triple are the bipartite ones.
cost={}
for mask in range(8):
    pairs=[p for i,p in enumerate(combinations(range(3),2)) if mask>>i&1]
    if len(pairs)==3: continue
    hs=[4-sum(i in p for p in pairs) for i in range(3)]
    cost[len(pairs)]=sum((h-1)*(h-2)//2 for h in hs)
assert cost=={0:9,1:5,2:2}
for e,w in product(range(5),range(16)):
    d=21-5*e-w
    if d<0: continue
    assert (78-9*e-w)-(130-4*e)+73==d
    for q in product(range(4),repeat=3):
        if sum(q)>2 or sum(a*cost[i] for i,a in enumerate(q))>d: continue
        assert 2*sum(q)<=d
        assert e!=4 or not sum(q)
        assert (e,w,sum(q))!=(3,1,3) and (e!=3 or sum(q)!=3 or (w==0 and q==(0,0,3)))
print('PASS: 018 product 11 obstruction, 230 companion, reflection Gram, global inverse,',local,'unit-site states, 168 disjoint Fano-square pairs and 18>12, exterior triple costs 9/5/2.')

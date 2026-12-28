from itertools import combinations,product
from fractions import Fraction as F
from collections import Counter
M=[x for x in product(range(3),repeat=3)if max(a+b for a,b in combinations(x,2))<=2]
assert len(M)==11
# Independently recover v, inclusive weights, and mixed mate pairs from the
# six colored tips plus eight physically distinct blind tips via the unmatched
# per-color counts; all possible double-visible matchings are generated.
col=[0,0,1,1,2,2]
def gen(rem,pairs):
    if not rem:
        v=tuple(sum({col[a],col[b]}==set(range(3))-{i} for a,b in pairs)for i in range(3))
        unmatched=set(range(6))-{i for q in pairs for i in q}
        t=tuple(sum(col[j]==i for j in unmatched)for i in range(3))
        return {(v,t)}
    a,*rest=rem
    out=gen(rest,pairs)
    for b in rest:
        if col[b]!=col[a]:out|=gen([z for z in rest if z!=b],pairs+[(a,b)])
    return out
pairs=gen(list(range(6)),[])
assert pairs=={(v,tuple(2-sum(v)+x for x in v))for v in M}
def vals(v):
    s=sum(v); g=sum(x*(2-s+x)for x in v)
    return 12*s//(1+s),12*g//(1+s)
def side(A):
    w=tuple(sum(A[i][c]for i in range(3)if i!=r)for r,c in product(range(3),repeat=2))
    p,g=map(sum,zip(*(vals(v)for v in A)))
    return (w,tuple(w[3*c+r]for r,c in product(range(3),repeat=2)),p,g)
tabs=[side(A)for A in product(M,repeat=3)]
cost=(0,9,14,14,14,14)
hist=Counter();eq=set()
for r,_,p0,g0 in tabs:
    for _,c,p1,g1 in tabs:
        w=tuple(i+j for i,j in zip(r,c))
        if max(w)>5:hist['skip']+=1;continue
        l=sum(cost[i]for i in w);p=p0+p1;g=g0+g1
        assert 30*l+7*g>=64*p
        if p and 30*l+7*g==64*p:eq.add((l,g,p))
        hist['keep']+=1
assert hist=={'skip':147963,'keep':1623598}
for i in range(6):assert F(cost[i],14)>=F(i,5)
for pi in range(1387):
    Q0,Q1,Q2=3696-pi,16632+3*pi,4158-3*pi
    assert 9*Q0+Q1-F(128,35)*Q2==F(173448,5)+F(174,35)*pi
print('PASS',hist,'nonzero joint equalities (L,G,P)',sorted(eq))

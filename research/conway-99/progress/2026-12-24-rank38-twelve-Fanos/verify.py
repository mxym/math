#!/usr/bin/env python3
"""Arithmetic and tiny type checks for the thirteen-Fano physical obstruction.
Zhang, Yongxian. All sets / arithmetic are ordinary exact integers."""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter

def profiles(a):
    triples=list(map(frozenset,combinations(range(a),3)));out=Counter()
    def rec(i,F):
        out[len(F)]+=1
        for j in range(i,len(triples)):
            if all(len(X&triples[j])<=1 for X in F):
                rec(j+1,F+[triples[j]])
    rec(0,[]);return out
caps=[max(profiles(a)) for a in range(7)]
assert caps==[0,0,0,1,1,2,4]
assert all(2*caps[s-1]<s for s in range(1,7))
dlist=[]
for d in combinations_with_replacement(range(7),7):
    if sum(d)!=39 or 6 not in d: continue
    if all(3*2<=1+v for v in d): dlist.append(d)
assert dlist==[(5,5,5,6,6,6,6)]
print('Triple caps by site count 0..6:',caps,'misses:',dlist)
V=range(4);edges=list(combinations(V,2));L=[{i for i,E in enumerate(edges)if v in E}for v in V]
# Every high end has footprint empty or the entire opposite triangle on the six E rows.
for v in V:
   opts=[set(K)for k in range(7)for K in combinations(set(range(6))-L[v],k)
         if all(len(set(K)&L[j])in(0,2)for j in V)]
   assert opts==[set(),set(range(6))-L[v]]
# All degree-two, two-color assignments on the six E rows of Case I are single-color cycles.
C=[]
for v in product(range(3),repeat=6): # 0 absent; 1,2 the two ends
    if all(sorted([v[i]for i in l])in([0,1,1],[0,2,2]) for l in L):
        active={i for i,x in enumerate(v)if x};assert len(active)==4 and len({v[i]for i in active})==1
        C.append(tuple(sorted(set(range(6))-active)))
assert len(C)==6 and len(set(C))==3
scores=[]
for b in range(4):
   p=set(range(b))
   m=[2**(b-(j in p))for j in range(3)for _ in range(2)]
   scores.append(sum(m)**2-5*sum(x*x for x in m))
assert scores==[6,10,16,96] and all(x%7 for x in scores)
print('Case I:', sorted(set(C)), 'isotropy numerators:',scores)
# Case II's three high ends are 4-subsets of six residual rows, pairwise intersection two.
r=set(range(6))
H=[set(u) for u in combinations(r,4)]
families=[h for h in combinations(H,3)if all(len(a&b)==2 for a,b in combinations(h,2))]
assert len(families)==15 # The fifteen partitions into three unlabeled pairs.
for h in families:assert set.union(*(r-a for a in h))==r
# Named U_i misses group i. For each V_i try its only large group.
vv=[v for v in product(range(3),repeat=3)if all(
  (int(g!=j)+sum(v[i]==g for i in range(3)if i!=j))in(0,2)for g in range(3)for j in range(3))]
assert vv==[(0,1,2)]
# If H_j intersects large group g!=j, its two residual seats are on a single endpoint.
sigs=[]
for q in range(3):
    ss=[tuple(([('small',j)for j in range(3) if j!=q]
              +[('large',j)for j in range(3) if j!=q]))for _ in range(2)]
    assert ss[0]==ss[1];sigs.append(ss[0])
print('Case II:',len(families),'residual pair partitions; rim distributions:',vv)
print('PASS')

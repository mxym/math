from fractions import Fraction as F
from functools import reduce
from math import gcd,lcm
# Every rooted unlabeled tree is a multiset of smaller rooted trees.
T=[()]; n=[1]; groups=[0,1]
def emit(i,left):
 if left==0:yield ();return
 for j in range(i,len(n)):
  if n[j]>left:break
  for rem in emit(j,left-n[j]):yield(j,)+rem
for k in range(2,9):
 z=list(emit(0,k-1));T+=z;n+=[k]*len(z);groups.append(len(z))
assert groups[1:]==[1,1,2,4,9,20,48,115]
ratio=[];crit=set()
def weights(i,v):
 yield v
 for j in T[i]:yield from weights(j,v*ratio[j])
for i,cs in enumerate(T):
 if any(ratio[c] is None for c in cs):ratio.append(None);continue
 den=2-sum((ratio[c]for c in cs),F());ratio.append(1/den if den>0 else None)
 if den!=0:continue
 v=list(weights(i,F(1)));d=lcm(*(x.denominator for x in v));vv=[int(d*x)for x in v];g=reduce(gcd,vv);v=tuple(sorted(x//g for x in vv));crit.add((len(v),v))
# Critical cycles are handled separately: a proper cycle-containing connected
# supergraph has spectral radius >2, and a cycle's primitive weights are all 1.
for k in range(3,9):crit.add((k,(1,)*k))
e=[v for k,v in crit if sum(v)%9==0]
assert e==[(1,1,2,2,2,3,3,4)]
assert sum(e[0])==18 and sum(x%2 for x in e[0])==4
assert 16-16//9==15 and 17-17//9==16
print('PASS',sum(groups),'rooted trees through 8, plus all cycles; unique eligible weights',e[0],'; four distinct odd labels')

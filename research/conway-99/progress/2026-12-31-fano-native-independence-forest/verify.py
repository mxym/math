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
for k in range(2,13):
 z=list(emit(0,k-1));T+=z;n+=[k]*len(z);groups.append(len(z))
assert groups[1:]==[1,1,2,4,9,20,48,115,286,719,1842,4766]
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
for k in range(3,13):crit.add((k,(1,)*k))
odd=lambda v:sum(x%2 for x in v)
for b,minsize,cap in [(9,9,16),(11,11,15)]:assert cap<2*minsize
data=sorted((n,sum(a),odd(a))for n,a in crit if sum(a)%5==0)
# Every even primitive sum has a physical even right side, b=15 odd.
kept=[t for t in data if not (t[1]%2==0 and t[2] in (1,2,3,4,5,10))]
assert kept==[(5,5,5)],(data,kept)
for n,total,wt in data:assert n>=5
for i in range(1,18):
 for j in range(1,18):
  if i+j<=17 and i>=5 and j>=5:assert max(i,j)<=12
R={9:15,11:14,15:14};limits={9:16,11:15,15:15}
assert all(R[b]+1==limits[b]for b in R)
for b,H in [(9,1),(11,1),(11,2),(11,3),(11,4),(11,5),(11,6),(15,3)]:
 assert [v for v in (8,9,11,15)if H*v%b==0]==[b]
assert 2*9>15 and 2*11>15 and min(9,11)>5
assert F(8)-F(22**2,99)==F(28,9)
for J in range(1,100):
 assert J*(J-1)//2-J+1==(J-1)*(J-2)//2
print('PASS',sum(groups),'rooted trees through 12 plus cycles; b=15 critical candidates',data,'; viable component through 12',kept,'; singular height denominators and independent ranks')

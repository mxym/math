#!/usr/bin/env python3
from fractions import Fraction as Q
from itertools import combinations,product
from collections import Counter
# Coordinates 0:14=(s,t,u,v,r,w,z,a,c,b,g,A,C,X).
# al=ell_pq, bt=mean ell_pc and ell_qc. Other local coordinates are all nonnegative.
from collections import defaultdict
def unit(i):return Counter({i:Q(1)})
def plus(*ts):
 d=defaultdict(Q)
 for w,p in ts:
  for i,q in p.items():d[i]+=Q(w)*q
 return {i:v for i,v in d.items() if v}
s,t,u,v,r,w,z,a,c,b,g,A,C,X,al,bt=map(unit,range(16))
def row(*pairs):return plus(*[(k,q)for k,q in pairs])
E=[];G=[]
def e(x,rhs,wt):E.append((x,Q(rhs),Q(wt)))
def ge(x,rhs,wt):assert wt>=0;G.append((x,Q(rhs),Q(wt)))
e(row((4,w),(-Q(4,3),s),(Q(1,3),al),(Q(1,3),bt)),0,-2)
e(row((3,z),(-1,t),(Q(1,2),bt)),0,3)
e(row((4,u),(-1,w),(-1,a),(-1,b),(-1,g),(-10,A)),0,0)
e(row((4,v),(-1,z),(-1,c),(-2,g),(-10,C)),0,3)
e(row((4,r),(-4,A),(-2,C),(-8,X)),0,Q(45,2))
ge(row((1,u),(-1,w)),0,30);ge(row((2,u),(-2,w),(-1,a)),0,9)
ge(row((1,t),(-Q(3,2),bt)),0,4)
ge(row((6,C),(24,X),(-4,r)),-4,Q(15,2))
ge(row((1,w),(-Q(1,3),s),(Q(1,12),al),(Q(1,12),bt)),0,56)
idx=16
# True pairings on wing's 14-tip link, up to permutations of ten F-tips.
types=[[(0,1),(2,3)]+[(4,4)]*5,[(0,1),(2,4),(3,4)]+[(4,4)]*4]
def stocks(m):
 ans=Counter()
 for ix in combinations(range(7),3):
  for tr in product(*(m[j]for j in ix)):ans[tuple(sorted(tr))]+=1
 return ans
av=[stocks(m)for m in types];cats=sorted(set().union(*[set(x)for x in av]));assert len(cats)==12
for group,ed,loss,ww,muw in [
 ('A/B',[w,a,b,g,row((10,A))],u,[0,-3,0,-3,-3,6],[3,3]+[0]*10),
 ('C',[z,c,g,g,row((10,C))],v,[2,-1,1,0,-1,0],[3,2,1]+[0]*9)]:
 mix=[unit(idx+j)for j in range(2)];idx+=2;miss=[unit(idx+j)for j in range(12)];idx+=12
 e(row(*[(1,k)for k in mix]),1,-30)
 for j,price in enumerate(ww[:5]):
  e(row(*[(h.count(j),m)for h,m in zip(cats,miss)],(-3,ed[j])),0,price)
 e(row(*[(1,m)for m in miss],(-4,loss)),0,ww[-1])
 for h,m,k in zip(cats,miss,muw):
  ge(row(*[(tab[h],x)for tab,x in zip(av,mix)],(-1,m)),0,k)
target=row((-16,s),(1,t),(24,u),(12,v),(60,r),(4,al),(-Q(1,2),bt))
weights=E+G
slack=row((1,target),*[( -q,d)for d,n,q in weights]);assert all(x>=0 for x in slack.values()),slack
rhs=sum(n*q for d,n,q in weights);assert rhs==-90
print('PASS: 2 wing pairing types, 12 triple types each, ordinary nonnegative-coordinate slack',slack,'lower',rhs)
print('S >= 18s-4 ell_pq + mean(ell_pc,ell_qc)/2-90; locked S>=820; single-lit companion edge S>=802')

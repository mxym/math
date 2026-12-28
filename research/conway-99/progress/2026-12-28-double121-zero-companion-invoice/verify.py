"""Exact, standard-library-only zero-product unit-receipt audit."""
from pathlib import Path
from itertools import product,combinations
from collections import Counter
from math import comb
import os,runpy
os.chdir(Path(__file__).resolve().parent)
R=runpy.run_path('rect28.py');B=R['g'];A=R['A'];f=R['f'];ids=R['ids']
square=Counter()
for i,j in combinations(range(8),2):
 for k,h in combinations(range(8,16),2):
  if not all(A[u]>>v&1 for u,v in product((i,j),(k,h))):continue
  mask=sum(1<<x for x in (i,j,k,h))
  square[tuple(sum(not(mask>>u&1) and not(A[u]&mask) for u in range(start,start+8)) for start in (0,8))]+=1
assert square=={(2,2):20}
cnt=Counter();distr=Counter();cross=Counter()
for p,q in B['orbs']:
 for b in B['boards'](p,q,(0,)):
  cnt['raw']+=1
  if not R['unit'](b):continue
  cnt['unit']+=1;Y=R['ty'](b)
  P=[i for i in ids(A[p])if Y[i]==1];N=[i for i in ids(A[q])if Y[i]==-1]
  distr[tuple(sorted((len(P),len(N))))]+=1
  for x,y in product(P,N):
   if not A[x]>>y&1:continue
   cnt['squares']+=1
   for j in (2,3):
    for c in R['labelled'](y,x,j):
     cnt['role pairs']+=1
     T=R['ty'](c);F=tuple(-v-w-h for v,w,h in zip(T,Y,f))
     assert F[x]==1 and F[y]==-1 and sum(x*y for x,y in zip(F,f))==2-j
     cross[j,max(map(abs,F))]+=1
     assert not R['prospective'](F)
assert cnt=={'raw':21,'unit':10,'squares':16,'role pairs':472}
assert distr=={(1,2):4,(2,2):6}
assert cross=={(3,2):209,(2,2):128,(3,1):71,(2,1):64}
# For a charged point two distinct ordinary sets already share that point with the same sign.
for d in (1,2):assert 2*(7-d)-(10-d)>=2
# Fixed charge-one norm-23 unit axis: six minority stations, 17 majority.
def bal(n,k,fun):
 q,r=divmod(k,n);return (n-r)*fun(q)+r*fun(q+1)
c123=[]
for e in range(16):
 v=36+2*e
 if bal(17,v,lambda d:comb(d,2))>30-e:continue
 c123.append((e,v,bal(17,v,lambda d:d*(6-d))-12*e))
assert c123==[(0,36,138),(1,38,128)]
assert [0,0,1]+[min(4*e//3,29-5*e)for e in (3,4,5)]==[0,0,1,4,5,4]
print('PASS ordinary square profiles',dict(square),'zero roles',dict(cnt),'degree pairs',dict(distr),'reciprocal certified impossibilities',dict(cross),'123 capacities',c123)

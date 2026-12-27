from itertools import combinations
from collections import Counter
R=(53,77,83,106,154,166,169,212)
NN=[{8+j for j in range(8)if r>>j&1} for r in R]+[{i for i in range(8)if R[i]>>j&1}for j in range(8)]
QS=[set([a,b,*sorted(NN[a]&NN[b])]) for a,b in combinations(range(8),2)if len(NN[a]&NN[b])==2]
def snap(q):
 d={v for v in range(16)if v not in q and not NN[v]&q}
 w=set(range(16))-q-d
 assert len(d)==4 and len(w)==8
 return d,w
E3=[]
for p in range(8):
 for u in NN[p]:
  xx=sum(1<<i for i,q in enumerate(QS)if p in q and u in q)
  if xx.bit_count()==3:E3.append(xx)
assert len(E3)==16
best=999;hist=Counter();num=0;ways=[];scoreHist=Counter()
for M in range(1<<20):
 forced=0
 for e in E3:
  k=(M&e).bit_count()
  if k==3:break
  if k==2:forced|=e & ~M
 else:
  n=M.bit_count();a=forced.bit_count()
  cost=300-3*n+5*a
  scoreHist[cost]+=1
  if cost<best:best=cost;ways=[];hist=Counter()
  if cost==best:hist[n,a]+=1;ways.append(M)
  num+=1
print('PASS',len(QS),len(E3),num,best,hist,ways[:3],min(scoreHist))
assert num==206056 and best==276 and ways==[657100] and hist=={(8,0):1}
from fractions import Fraction as F
from math import ceil
den=47191771998979443581191013631658697246145092974035828063576328177248
alpha=F(5079397557057110918121084132864315923150201573675936841811602319242347,den)
beta=F(14748874990805204549966476154329572547068847619696922315490127918455,den)
# The new supporting line by itself suffices; intersecting the old line cannot weaken it.
base={}
for u in range(162):
 d=ceil(alpha+u*beta);q=max(4*d,ceil(F(23*(d-u),5)))
 base[u]=(16*d+q-2079-2*u,16*d+q-2079-u)
assert min(x[0]for x in base.values())==140
assert [u for u,(d,a)in base.items()if d==140]==[1,4]
assert min(x[1]for x in base.values())==141 and base[0]==(146,146)
assert 16*141+ceil(F(23*141,5))-2079==826
print('PASS: both-support T_clean>=140, T_any>=141; no-228 T>=146; D=141 gives >=826.')

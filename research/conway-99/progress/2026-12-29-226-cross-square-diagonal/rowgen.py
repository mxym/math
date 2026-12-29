from itertools import combinations,product
from collections import Counter
import json
def mat(x):return x^1
pairs=[(a,b)for a,b in combinations(range(14),2)if mat(a)!=b]
ix={e:15+i for i,e in enumerate(pairs)}
def mk(z,E):
 return sum(1<<(1+v)for v in z)+sum(1<<ix[tuple(sorted(e))]for e in E)
def gen():
 for ms in range(5):
  for ori in product(range(2),repeat=4):
   cells=[4+2*i for i in range(5)if i!=ms];X=[a+b for a,b in zip(cells,ori)]
   EV=[mat(x)for x in X];O=[4+2*ms,5+2*ms];U=[*EV,*O]
   base=((0,3),(2,1))
   for c in (0,1):
    inv={}
    for L in combinations([(i,j)for i,j in combinations(U,2)if mat(i)!=j],4+c):
     deg=tuple(sum(v in e for e in L)for v in U)
     inv.setdefault(deg,[]).append(L)
    for a,b in (product(U,repeat=2)if c else [(-1,-1)]):
     ds=tuple(1+(v in O)+(v==a)+(v==b)for v in U)
     for fs in inv.get(ds,[]):
      n=mk([1,3,*X],[*base,*([(0,2)]if c else []),*((0,j)for j in U if j!=a),*((2,j)for j in U if j!=b),*fs])
      assert n.bit_count()==24;yield (c,ms,*ori,a,b,sigma(fs,U),n)
def sigma(L,U):return sum(1<<j for j,pair in enumerate(combinations(U,2))if pair in L)

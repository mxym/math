from itertools import product,combinations_with_replacement,combinations
from collections import Counter
from math import comb
def dot(a,b):return sum(x*y for x,y in zip(a,b))%7
V=[v for v in product(range(7),repeat=3)if dot(v,v)==1 and next(i for i in v if i)<=3]
assert len(V)==21 and all(dot(a,b)not in(1,6)for a,b in combinations(V,2))
E=[sum(1<<j for j,b in enumerate(V)if dot(a,b)in(3,4))for a in V]
def cliques(c,x):
 yield c
 while x:
  m=x&-x;i=m.bit_length()-1;x^=m;yield from cliques(c+(i,),x&E[i])
assert Counter(map(len,cliques((),(1<<21)-1)))=={0:1,1:21,2:84,3:84}
def possible(ns,s):
 for t in product(*(range(-n,n+1)for n in ns)):
  k=sum(map(abs,t))
  v=56*k-6*sum(x*x for x in t)+20*sum((s if(i,j)==(1,2)else 1)*t[i]*t[j]for i,j in combinations(range(len(t)),2))
  if (k%2 and v<50)or(not k%2 and v!=0 and v<56):return False
 return True
for k,sg,head,end in [(1,1,8,[(8,)]),(2,1,7,[(1,6)]),(3,1,8,[(1,1,6),(2,2,4)]),(3,-1,5,[(1,1,3),(1,2,2)])]:
 T=[v for v in combinations_with_replacement(range(1,9),k)if possible(v,sg)]
 assert max(map(sum,T))==head and [v for v in T if sum(v)==head]==end
assert (88+128-2*80)//4==14 and (40-80-80+128)//4==2
assert 56*8-6*(1+1+36)+20*(1-6-6)==0
assert (8*50-12*comb(8,2))//4==16
print('PASS: 21 square norm-one projective points, 84 edges, 84 triangles, no 4-clique; 8-sign profiles and exact physical Fano charges.')

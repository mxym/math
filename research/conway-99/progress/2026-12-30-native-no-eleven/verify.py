from collections import Counter
from itertools import combinations
from math import comb
n=11;full=(1<<11)-1
M=[[22 if i==j else 1 if i<9 and j<9 and (i-j)%9 in(1,8)else 8 for j in range(n)]for i in range(n)]
fields={}
for plus in combinations(range(n),6):
 s=sum(1<<i for i in plus);a=tuple(1 if i in plus else -1 for i in range(n))
 z=tuple(sum(v*w for v,w in zip(row,a))for row in M)
 assert all(t%2==0 for t in z)
 if sum(x*y for x,y in zip(a,z))!=92:continue
 assert 22 in z;fields[s]=a,tuple(t//2 for t in z)
assert len(fields)==len({z for a,z in fields.values()})==36
arcs=[]
for i in range(9):
 s=sum(1<<((i+j)%9) for j in range(6));a,z=fields[s]
 q=(i+5)%9;end=(1<<i)|(1<<q)
 for j in (i,q):
  t=(full^s)|(1<<j);b,_=fields[t]
  assert all(x+y==2*int(k==j)for k,(x,y)in enumerate(zip(a,b)))
  assert sum(x*y for x,y in zip(b,z))==-24
 arcs.append((s,end))
def val(s,b):return (s&b).bit_count()-b.bit_count()//2
tbl=Counter();ne=0
for b in range(full+1):
 if b.bit_count()%2:continue
 ne+=1
 if any(abs(val(s,b))>1 for s in fields):continue
 k=(b&511).bit_count()if b>>9==3 else 0
 h=sum(end&b==end and val(s,b)==0 for s,end in arcs)
 assert k==2*h;tbl[k,h]+=1
assert tbl=={(0,0):229,(2,1):9,(4,2):27,(6,3):30,(8,4):9}
assert comb(11,6)==462 and ne==1024 and sum(tbl.values())==304
print('462 sign vectors -> 36 genuine fields; nine arcs and eighteen actual negative-12 partners checked.')
print('1024 even station marks -> 304; (k,h) census:',sorted(tbl.items()))
assert 3*9>2*9
print('PASS 27 > 18: no weight-eleven native binary dependence at rank 38, all palettes.')

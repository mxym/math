"""Exact six-source rectangles. No input/enumeration table is trusted."""
from itertools import combinations,product
from collections import Counter
from math import comb
if not __debug__:raise RuntimeError('assertions required')
values=(-4,-2,-1,1,2,4)
assert {tuple(sorted(t))for t in product(values,repeat=3)if sum(t)==10}=={(2,4,4)}
assert {tuple(sorted(t))for t in product(values,repeat=3)if sum(t)==8}=={(2,2,4)}
C=range(6);pairs=list(combinations(C,2))
blocks=[]
for val in combinations(range(9),4):
 M=[[int(3*i+j in val)for j in range(3)]for i in range(3)]
 if list(map(sum,M))==list(map(sum,zip(*M)))==[2,1,1]:blocks.append(M)

hi=Counter()
for M in blocks:
 triples={frozenset(range(3)),frozenset(range(3,6))}
 for g,B in enumerate((M,list(zip(*M)))):
  for i,j in combinations(range(3),2):
   for l in range(3):
    if int(i==1)+B[i][l]+B[j][l]==1:
     triples.add(frozenset((3*g+i,3*g+j,3*(1-g)+l)))

 heavy=({frozenset((1,2)),frozenset((4,5))}|{frozenset((i,3+j))for i in range(3)for j in range(3)if M[i][j]})
 s=len(triples)//2
 for ak in range(7):
  for aa in combinations(C,ak):
   A=frozenset(aa);O=set(C)-A
   if any(h<=A for h in heavy):continue
   cross=[t-A for t in triples if t&A];outs=[t for t in triples if not t&A];op=list(combinations(O,2))
   v=next(k for k in range(len(O)+1)if any(all(t&set(vs)for t in cross)for vs in combinations(O,k)))
   e=next(k for k in range(len(op)+1)if any(all(any(set(u)<=t for u in es)for t in outs)for es in combinations(op,k)))
   assert v+e<=s
   hi[s,ak,v+e-s]+=1
print('PASS marked packet prices (size, number of anchors, signed cost surplus):',sorted(hi.items()))
def tau(n,k):
 q,r=divmod(n,k);return k*comb(q,2)+r*q
def cut(F):
 # At most five light anchors, at least seven, or exactly six.
 a=(18*tau(F,5)-F*(36-F)+26)//27
 b=tau(F-6,10)+F-12 if F>=6 else 10**6
 c=tau(F-7,10)+F-9 if F>=7 else 10**6
 return max(0,min(a,b,c),tau(F,10))
assert [(f,cut(f))for f in [27,28,29,54]]==[(27,27),(28,30),(29,33),(54,133)]
assert all(1801*t+13104*f<399873 or t<cut(f) for f in range(56) for t in range(1,27))
print('PASS second entry T>=27; F=27/28/29/54 force',*[cut(f) for f in [27,28,29,54]])

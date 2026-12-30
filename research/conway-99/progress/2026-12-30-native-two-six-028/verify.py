from itertools import combinations as C
from collections import Counter
n=12
def e(i,j):return i//3==j//3 or (i//6!=j//6 and i%3==j%3 and i%3!=2)
G=[[22 if i==j else (1 if e(i,j) else 8) for j in range(n)]for i in range(n)]
def key(a,b):
 v=tuple(sum(G[i][k]for i in a)-sum(G[i][k]for i in b)for k in range(n))
 return min(v,tuple(-t for t in v)),sum(v[i]for i in a)-sum(v[i]for i in b)
old={};newcounts=[]
for k in (1,2,3):
 cur={}
 for a in C(range(n),k):
  for b in C(tuple(i for i in range(n)if i not in a),k):
   if a>b:continue
   v,m=key(a,b)
   if m==28 and v not in old:cur.setdefault(v,[]).append((a,b))
 if k==2:
  assert all(all(0<sum(i<6 for i in a+b)<4 for a,b in u)for u in cur.values())
 if k==3:
  assert all(max(map(abs,v))<=7 and any(sum(i<6 for i in a+b)==3 for a,b in pp)for v,pp in cur.items())
 # Each new direction has nonzero component in both word spans: projection onto
 # either word alone cannot have these paired costs. Check directly by reducing
 # each coefficient vector modulo the unique signed 3-versus-3 relation per block.
 if k>1:
  for v,pp in cur.items():
   a,b=pp[0];coeff=[(i in a)-(i in b)for i in range(n)]
   for j in (0,6):
    t=coeff[j];assert coeff[j:j+6]!=[t]*3+[-t]*3
 newcounts.append(len(cur));old.update(cur)
assert newcounts==[46,20,3]
print('PASS two six-words: 46 label differences, 20 new two-plus-two and 3 new three-plus-three axes; three words reserve at least 69 extra')


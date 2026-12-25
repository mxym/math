"""Whole (2,2,4) theta graph; exact two-dimensional cell sums and Gram moments."""
from itertools import product,combinations,combinations_with_replacement
from collections import Counter
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
X=list(combinations(range(7),2))
E={}
for w,p in (((1,0),(0,2,1)),((0,1),(0,3,1)),((-1,-1),(0,4,5,6,1))):
 for i,(a,b)in enumerate(zip(p,p[1:])):E[tuple(sorted((a,b)))]=tuple(x*(-1)**i for x in w)
def gs(G,v):return tuple(dot(cl,v)for cl in G)
def psd(x):a,b,c=x;return a>=0 and c>=0 and a*c>=b*b
def cells(G,t):
 w=E.get(t,(0,0)); target=gs(G,w); V=[]
 # Both basis vectors have occurrences with both signs. Every field's value is <=2 everywhere.
 for z in product(range(-2,3),repeat=2):
  good=True
  for e,f in E.items():
   y=dot(z,f)
   if e==t:
    good&=(0<=y<=2)
   elif set(e)&set(t):
    good&=((-4<=y<=0) if t in E else y==0)
   else:
    good&=(-3<=y<=1)
   if not good:break
  if good:V.append(z)
 Q=set()
 for C in combinations_with_replacement(V,4):
  if tuple(map(sum,zip(*C)))!=target:continue
  Q.add(tuple(sum(z[i]*z[j]for z in C)for i,j in ((0,0),(0,1),(1,1))))
 return Q
d=Counter()
for u,v,s in product(range(1,5),repeat=3):
 a,c=2*u,2*v;b=s-u-v
 if a*c<=b*b:continue
 d['Gram']+=1;G=((a,b),(b,c)); Q=[cells(G,t)for t in X]
 if any(not q for q in Q):continue
 d['all tiles']+=1; target=(7*a,7*b,7*c);sumsets={(0,0,0)}
 for q in sorted(Q,key=len):
  sumsets={r for f in sumsets for h in q if psd(sub(target,(r:=add(f,h))))}
 if target in sumsets:d['complete']+=1
assert d['Gram']==61 and d['complete']==0
print('PASS theta(2,2,4):',dict(d))

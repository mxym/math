from itertools import product
from functools import lru_cache
from collections import Counter
def dot(v,w):return sum(x*y for x,y in zip(v,w))%7
X=[z for z in product(range(7),repeat=5)if dot(z,z)==1 and next(t for t in z if t)<=3];x=(1,0,0,0,0);print('rays',len(X))
for typ,required in [(1,18),(3,16)]:
 y=next(z for z in X if z!=x and z[0]==typ);P=[z for z in X if all(dot(z,w) in (2,5)for w in (x,y))];n=len(P)
 edges={t:[sum(1<<j for j,v in enumerate(P)if dot(v,w)in t and v!=w)for w in P] for t in [(2,5),(1,2,3,4,5,6)]};A=edges[(2,5)];K=edges[(1,2,3,4,5,6)]
 @lru_cache(None)
 def clique(S,t):
  if t<2:return t==0 or bool(S)
  while S.bit_count()>=t:
   b=S&-S;S^=b
   if clique(S&K[b.bit_length()-1],t-1):return True
  return False
 for use in (False,):
  cnt=Counter()
  @lru_cache(None)
  def visit(S,h):
   t=required-4*h;cnt[h]+=1
   if S.bit_count()<t:return False
   if use and not clique(S,t):return False
   if h==3:return True
   R=S;n1=0
   while n1+R.bit_count()>=t and R:
    b=R&-R;R^=b
    if visit(S&A[b.bit_length()-1],h+1):
     n1+=1
     if n1==t:return True
   return False
  assert not visit((1<<n)-1,0);print(typ,required,n,'excluded',cnt,flush=True)

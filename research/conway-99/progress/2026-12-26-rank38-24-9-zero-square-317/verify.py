from itertools import combinations, permutations, product
from functools import lru_cache
from math import comb
from collections import Counter
bits=lambda a:a.bit_count()
pairs=list(combinations(range(6),2))
index={p:i for i,p in enumerate(pairs)}
def permgrid(e):
 return [[sum(1<<p[i] for i in range(6)if m>>i&1)for m in range(64)]for p in permutations(range(6))if not e or set(p[:2])=={0,1}]
def uniqspec(shape):
 e=shape!='one'; group=permgrid(e); size={'one':(3,3),'path':(4,3,3),'disjoint':(3,3,3,3)}[shape]
 subset={k:[i for i in range(64)if bits(i)==k]for k in (3,4)}
 def sort(a):
  if shape=='one':return tuple(sorted(a))
  if shape=='path':return (a[0],*sorted(a[1:]))
  return tuple(sorted((tuple(sorted(a[:2])),tuple(sorted(a[2:])))))
 live=set()
 for a in product(*(subset[k] for k in size)):
  tag=sort(a)
  if tag in live:continue
  orbit=[sort([p[i]for i in a])for p in group];live.update(orbit)
  yield a
def one(shape):
 e=shape!='one'; edges={'one':((0,1),),'disjoint':((0,1),(2,3)),'path':((0,1),(0,2))}[shape]
 hist=Counter();best=-1;mx=None
 for a in uniqspec(shape):
  n=6+len(a);B=[set()for i in range(n)]
  def edge(i,j):B[i].add(j);B[j].add(i)
  if e:edge(0,1)
  for i,m in enumerate(a):
   for j in range(6):
    if m>>j&1:edge(6+i,j)
  for i,j in edges:edge(6+i,6+j)
  if any(len(B[i]&B[j])>2-int(j in B[i])for i,j in combinations(range(n),2)):continue
  t=sum(len(B[i]&B[j])for i,j in combinations(range(n),2)if j in B[i])//3
  c=sum(comb(len(B[i]&B[j]),2)for i,j in combinations(range(n),2))//2
  base=3*t+c
  req=tuple(6+e*(j<2)-sum(m>>j&1 for m in a)for j in range(6))
  count=[len(B[i]&B[j]) for i,j in pairs]
  cap=tuple(2-(e and j==1)-k for (i,j),k in zip(pairs,count))
  @lru_cache(None)
  def dp(i,rem):
   if not rem:return (0,())
   if len(rem)==1:return (0,())if rem==(0,)else (-999,())
   ix=[index[(i,j)]for j in range(i+1,6)]
   scores=[]
   for nums in product(*(range(1+min(cap[k],v))for k,v in zip(ix,rem[1:]))):
    if sum(nums)!=rem[0]:continue
    q,used=dp(i+1,tuple(v-x for v,x in zip(rem[1:],nums)))
    if q<0:continue
    inc=sum(comb(count[k]+x,2)-comb(count[k],2)+3*(e and k==0)*x for k,x in zip(ix,nums))
    scores.append((q+inc,nums+used))
   return max(scores,default=(-999,()))
  obj,used=dp(0,req);dp.cache_clear()
  if obj<0:continue
  val={'one':690,'disjoint':698,'path':694}[shape]+base+obj;hist[val]+=1
  if val>best:best=val;mx=a,used,base,obj
 print(shape,best,mx,'hist',sorted(hist.items()),flush=True)
 assert best=={'one':702,'path':-1,'disjoint':721}[shape]
for sh in ['one','path','disjoint']:one(sh)

# Pair overlap coefficient and integral degree checks; 0<=a<=8+s.
from math import comb
for s in range(3):
 for q in range(min(2*s,8)+1):
  for HF in range(49-s):
   for a in range(9+s):
    # H_F-g is supported on 20-s nonedges and the a edges.
    g=max(0,HF-(20-s+a))
    cf=2+s
    wt=463+8*s-10*q+HF
    ev=2079-84*35+comb(35,2)+11*(91+s-q)-wt+3*(13+a)+28+g-cf
    assert ev>=317+3*s-q+2*a>=317
    assert ev==272+3*s-q-HF+3*(13+a)+28+g-cf
assert 2*702==1404 and 2*721-317==1125
print("PASS: 702 and 721 zero-square caps; paired common zeros >=317 squares; K24 <= 1404(S-E)+1125E.")


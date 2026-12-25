from itertools import combinations
from collections import Counter
def det(H,S):
 a=[[3 if i==j else 1+(H[i]>>j&1) for j in S]for i in S];d=1
 for k in range(len(S)):
  p=next((i for i in range(k,len(S))if a[i][k]),None)
  if p is None:return 0
  if p!=k:a[k],a[p]=a[p],a[k];d=-d
  z=a[k][k];d=d*z%7
  for i in range(k+1,len(S)):
   v=a[i][k]*pow(z,-1,7)%7
   for j in range(k,len(S)):a[i][j]=(a[i][j]-v*a[k][j])%7
 return d
def graphs():
 G=[()];n0=[];six=[]
 for n in range(7):
  nxt=[]
  rows=[S+(n,)for k in range(4,n+1)for S in combinations(range(n),k)]
  for H in G:
   for x in range(1<<n):
    if any(x>>i&1 and u&x for i,u in enumerate(H)):continue
    t=tuple(u+((x>>i&1)<<n)for i,u in enumerate(H))+(x,)
    if all(det(t,s)in((0,1,2,4)if len(s)==5 else (0,))for s in rows):nxt.append(t)
  n0.append(len(nxt));G=nxt
  if n==5:six=nxt
 assert n0==[1,2,7,41,158,105,0]
 d=Counter()
 for H in six:
  components=[];left=set(range(6))
  while left:
   todo={next(iter(left))};got=set()
   while todo:
    i=todo.pop();got.add(i);todo|={v for v in left-got if H[i]>>v&1}
   left-=got;components.append(tuple(sorted(H[i].bit_count()for i in got)))
  d[tuple(sorted(components))]+=1
 assert d=={((2,2,2,2,2,2),):60,((1,1),(2,2,2,2)):45}
 print('PASS labelled triangle-free Gram graph totals 1..7:',n0,'; at 6: C6=60, C4+K2=45; physical 018 demands 6 or 8.')
def hats():
 a=[53,77,83,106,154,166,169,212];z=Counter()
 for r,s in combinations(a,2):
  h=r&s
  if h.bit_count()!=2:continue
  q=255^(r|s);v=[u for u in a if u&q==q]
  assert q.bit_count()==len(v)==2
  z[sum((u&h).bit_count()for u in v)]+=1
 assert z=={1:8,2:12}
 print('PASS actual 016 cross-hat ledger:',dict(z))
graphs();hats()

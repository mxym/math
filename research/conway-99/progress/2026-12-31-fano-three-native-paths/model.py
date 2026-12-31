from itertools import combinations,product
from collections import Counter
from functools import lru_cache
def census(j,ks,tri=0):
 out=[]
 for m in range(1<<j):
  z=0
  for M in range(1<<j):
   if M&m!=m:continue
   k=M.bit_count()
   if k==0:y=99
   elif k==1:y=22
   elif k==2:y=ks[list(combinations(range(j),2)).index(tuple(i for i in range(j)if M>>i&1))]
   elif k==3:y=tri
   else:raise ValueError
   z+=(-1)**(k-m.bit_count())*y
  out.append(z)
 return tuple(out)
def stars(ns):
 K=len(ns);j=(K-1).bit_length()
 @lru_cache(None)
 def mates(sig):
  try:i=next(i for i,x in enumerate(sig)if x)
  except StopIteration:return True
  v=list(sig);v[i]-=1
  for h,x in enumerate(v):
   if x and not(i&h):
    v[h]-=1
    if mates(tuple(v)):return True
    v[h]+=1
  return False
 for b in range(K):
  if not ns[b]:continue
  choices=sorted((a for a in range(1,K)if not(a&b)and ns[a]),key=lambda a:-a.bit_count());v=[0]*K;r=[4*int(not(b>>i&1))for i in range(j)]
  def rec(d,rem):
   if d==len(choices):
    if any(r)or rem>ns[0]-(b==0):return
    v[0]=rem
    if mates(tuple(v)):yield (b,tuple(v))
    return
   a=choices[d];ii=[i for i in range(j)if a>>i&1]
   for q in range(min(rem,ns[a]-(a==b),*(r[i]for i in ii))+1):
    for i in ii:r[i]-=q
    v[a]=q;yield from rec(d+1,rem-q)
    for i in ii:r[i]+=q
  yield from rec(0,14)
def model(j,ks,tri,F):
 ns=census(j,ks,tri); assert min(ns)>=0
 cells=[i for i,v in enumerate(ns)if v]; root=list(stars(ns));K=len(ns)
 data={};rhs={}
 def row(n,r):rhs[n]=r;data[n]=[]
 for i in cells:row(('cell',i),ns[i]); row(('AR',i),0);row(('AW',i),0)
 for i,h in combinations(cells,2):
  if not(i&h):row(('edge',i,h),0)
 for i in cells:
  for h in cells:
   if h>=i:row(('codeg',i,h),2*ns[i]*ns[h]+12*(i==h)*ns[i])
 row(('t',),14*F);row(('w',),15*F)
 for i in range(j):row(('tr',i),2*F)
 for base,v in root:
  for t in (0,min(7,F)):
   for w in ((0,F-t)if not base else (0,)):
    for name in rhs:
     tag=name[0]
     if tag=='cell':z=int(base==name[1])
     elif tag=='AR':i=name[1];z=t*v[i]-(2*F+2*t-2*w)*(i==base)
     elif tag=='AW':i=name[1];z=w*v[i]-3*(F-t-w)*(i==base)
     elif tag=='edge':i,h=name[1:];z=(base==i)*v[h]-(base==h)*v[i]
     elif tag=='codeg':i,h=name[1:];z=v[i]*v[h]+(base==i)*v[h]
     elif tag=='t': z=t
     elif tag=='w': z=w
     else:z=t*(base>>name[1]&1)
     data[name].append(z)
 return list(rhs),list(rhs.values()),list(data.values()),len(root)

"""Integer ordinary-pencil inventory. Zhang, Yongxian."""
from itertools import combinations,product
from math import comb
from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys
if not __debug__: raise ValueError('enable exact assertions')
cache=lru_cache(None)
def ceil(a,b):return -((-a)//b)
rows=[43,86,89,101,149,172,178,202]
def A(i,j):
 if j<i:i,j=j,i
 return rows[j-8]>>i&1 if i<8<=j else 0
P=[]
for i,j in combinations(range(8),2):
 b=[q for q in range(8,16)if A(i,q)and A(j,q)]
 if len(b)!=2:continue
 S={i,j,*b}
 blind=[v for v in range(16)if v not in S and all(not A(v,u)for u in S)]
 assert len(blind)==4
 for x,y in product((v for v in blind if v<8),(v for v in blind if v>=8)):
  P.append((x,y,tuple((1 if v<8 else -1)*(1 if v in S else -1 if v in (x,y)else 0)for v in range(16))))
assert len(P)==80
def possible(g,h):
 a=[i for i in range(16)if g[i] and g[i]==h[i]]
 b=[i for i in range(16)if g[i] and g[i]==-h[i]]
 small=not b and len(a)<=2 and len(set(g[i]for i in a))==len(a)
 rect=(max(Counter(g[i]for i in a).values(),default=0)<=2 and max(Counter(g[i]for i in b).values(),default=0)<=1 and
  all(A(i,j)==(g[i]!=g[j])for i,j in combinations(a,2))and all(not A(i,j)for i,j in product(a,b)))
 return small or rect,rect and(len(b)<2 or A(*b))
allow=[0]*80;near=[0]*80
for i,(_,_,g)in enumerate(P):
 for j,(_,_,h)in enumerate(P[:i]):
  a,b=possible(g,h)
  if a:allow[i]|=1<<j;allow[j]|=1<<i
  if b:near[i]|=1<<j;near[j]|=1<<i
def run(pool):
 count=[];edge=[]
 def visit(p,t,k,e):
  if len(count)==k:count.append(0);edge.append(0)
  count[k]+=1;edge[k]=max(edge[k],e)
  while p:
   v=p&-p;p-=v;i=v.bit_length()-1;visit(p&allow[i],t|v,k+1,e+(t&near[i]).bit_count())
 visit(pool,0,0,0);return count,edge
cnt,u=run(sum(1<<i for i,(x,y,g)in enumerate(P)if A(x,y)));c,_=run((1<<80)-1)
assert cnt==[1,48,740,4424,10752,10976,5096,1216,144] and c==[1,80,1988,19064,73576,112872,69232,17256,1592]
assert u==[0,0,1,3,6,10,15,19,24]
print('all',c,'adjacent',cnt,'neighbor edges',u,flush=True)
@cache
def E(l):
 mx=min(8,l-1)
 dp={0:0}
 for _ in range(l):
  nd={}
  for s,v in dp.items():
   for d in range(mx+1):
    k=s+d;z=v+d*d-u[d]
    if z<nd.get(k,10**9):nd[k]=z
  dp=nd
 return max(e for e in range(l*mx//2+1)if dp[2*e]<=l*e)
@cache
def Z(r,q):
 if q==0:
  assert r==0
  return 0
 if q==1:return E(r+1)
 return max(E(d+1)+Z(r-d,q-1)for d in range(1,r-q+2))
@cache
def prof(d,room):
 if not d:return [(0,0)]
 a=set()
 for r in range(min(room-1,d-1)+1):
  R=room-r
  for q in range(int(r>0),min(d-r,r)+1):
   s=d-r-q
   if 16*s>R*(s+15):continue
   B=max(0,ceil(128*s*s-R*(128*s+4*comb(s,2)),12*R),ceil((16*d-14*r)**2-R*(4*d*d+252*d-196*r),24*R))
   a.add((Z(r,q),B))
 front=[];small=10**9
 for z,b in sorted(a,key=lambda p:(-p[0],p[1])):
  if b<small:front.append((z,b));small=b
 return front
def hcap(f):
 if f<2:return 0
 for h in range(min(4*f,f*f//4),-1,-1):
  t,v=divmod(2*h,f)
  if f*comb(t,2)+t*v<=2*(comb(f,2)-h):return h
def minprice(j,f,no26):
 dim=j if f>=3 or f==2 and no26 else ceil(484*j,484+25*(j-1))
 a=[]
 for d in range(142):
  i=max(0,2*ceil(189950-13620*(141-d),6550));s=124*d-14454-2*i
  for z,b in prof(d,44-dim):
   a.append((12906*i+76022*(141-d)+70*(max(b,s-z-3*f)+comb(f,2)-(0 if no26 else hcap(f)))+29806*(54-f),d,i,z,b))
 return min(a)
general={1:44,2:35,3:18,4:12,5:11,6:9,7:8,8:8,9:7,10:6,12:6}
nocap={j:8 if j==1 else 6 if j==2 else 4 if j<5 else 3 if j<10 else 2 for j in general}
out=[]
for j in general:
 line=[j]
 for absent,fmax in [(False,general[j]),(True,nocap[j])]:
  (v,d,i,z,b),f=min((minprice(j,f,absent),f)for f in range(fmax+1))
  bill=13929579*j-6954955+v
  line.extend([bill,ceil(bill,86754 if absent else 6508),f,d,i,z,b])
 out.append(line);print(*line,flush=True)
assert out[0][1:3]==[8264202,1270]and out[0][8:10]==[9292628,108]
assert [x[2]for x in out]==[1270,3449,5664,7831,9976,12126,14271,16411,18556,20701,24982]
assert [x[9]for x in out]==[108,269,430,591,752,912,1073,1233,1394,1555,1876]
print('PASS original physical funnels and derived integer thresholds')


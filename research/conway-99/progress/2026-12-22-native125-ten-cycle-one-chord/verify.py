#!/usr/bin/env python3
"""Conway 99 graph: the terminal six-family ten-cycle has at most one chord on each shore.
Pure integer reconstruction; no optimizer, no external data."""
import itertools as it, collections
def baseline(tu,tv):
 g=[set() for i in range(20)]
 def ed(i,j):g[i].add(j);g[j].add(i)
 for i in range(10):
  ed(2*i,2*i+1)
  for s in (0,1):ed(2*i+s,2*((i+2)%10)+(s^((tu,tv)[i%2] if i>=8 else 0)))
 return g,ed

def extensions(shape,C):
 g,ed=baseline(*shape);cc=[(2*i,(2*i+4)%10) for i in range(5) if C[i]]  # even parity rungs, i=0..4
 def newok(E):
  for a,b in E:
   if len(g[a]&g[b])>1:return False
   for x in g[a]-{b}:
    if len(g[b]&g[x])>2-(x in g[b]):return False
   for x in g[b]-{a}:
    if len(g[a]&g[x])>2-(x in g[a]):return False
  return True
 mp=list(it.product(range(2),repeat=2))
 def goch(i):
  if i==len(cc):
   dl=[[len(g[2*j+x])-3 for x in range(2)] for j in range(10)]
   def god(i):
    if i==5:
     yield [e.copy() for e in g];return
    a=2*i;b=(a+5)%10
    for m in it.combinations(mp,sum(dl[a])):
     if [sum(x==k for x,y in m) for k in range(2)]!=dl[a] or [sum(y==k for x,y in m) for k in range(2)]!=dl[b]:continue
     E=[(2*a+x,2*b+y) for x,y in m]
     for e in E:ed(*e)
     if newok(E):yield from god(i+1)
     for x,y in E:g[x].remove(y);g[y].remove(x)
   yield from god(0);return
  a,b=cc[i]; c,d=(a+5)%10,(b+5)%10
  for ma,mb in it.product(it.combinations(mp,C[a//2]),repeat=2):
   E=[(2*a+x,2*b+y) for x,y in ma]+[(2*c+x,2*d+y) for x,y in mb]
   for e in E:ed(*e)
   if newok(E):yield from goch(i+1)
   for x,y in E:g[x].remove(y);g[y].remove(x)
 yield from goch(0)

def roots(g):
 r=[];req=[[2-int(j in g[i])-len(g[i]&g[j]) if i!=j else 14-len(g[i]) for j in range(20)] for i in range(20)]
 if min(map(min,req))<0:return None
 for i,N in enumerate(g):
  a=[0]*10;r0=i//2;a[r0]=1
  for j in range(r0,r0+10):
   k=j%10;a[(k+1)%10]=3*(r0==k)-int(2*k in N)-int(2*k+1 in N)-a[k]
  if a[r0]!=1 or max(a)>1 or min(a)<-1:return None
  r.append(a)
 for i in range(20):
  for j in g[i]:
   if i//2!=j//2 and any(x==y==1 for x,y in zip(r[i],r[j])): return None
 return req,r
def local(g):return roots(g)!=None
from functools import lru_cache
@lru_cache(maxsize=4)
def addperms(sh):
 g,_=baseline(*sh);out=[]
 for di,s in it.product((-1,1),range(10)):
  j=[(s+di*i)%10 for i in range(10)]
  sh2=sh[::(1 if not s%2 else -1)];gg,_=baseline(*sh2)
  for f0,f1 in it.product(range(2),repeat=2):
   f=[f0,f1]
   for i in range(8):
    flip=next(k for k in range(2) if 2*(i+2)+k in g[2*i]);flip2=next(k for k in range(2) if 2*j[i+2]+k in gg[2*j[i]])
    f.append(f[i]^flip^flip2)
   perm=[2*j[i//2]+((i%2)^f[i//2]) for i in range(20)]
   assert all(perm[b] in gg[perm[a]] for a in range(20) for b in g[a]);out.append((sh2,perm))
 return out
def key(sh,g):
 base,_=baseline(*sh);ext=[(x,y) for x in range(20) for y in g[x]-base[x] if x<y]
 return min((sx,tuple(sorted(tuple(sorted((pr[x],pr[y]))) for x,y in ext))) for sx,pr in addperms(sh))
def C_lst(w):
 cc=[]
 for a in it.product(range(3),repeat=5):
  if sum(a)!=w:continue
  if min(tuple(a[(i*s+j)%5] for i in range(5)) for j in range(5) for s in (-1,1))==a:cc.append(a)
 return cc
def allgs(w):
 o=set();raw=0
 for sh in [(0,0),(0,1),(1,1)]:
  for c in C_lst(w):
   for g in extensions(sh,c):
    if local(g):
     raw+=1;o.add(key(sh,g))
 return raw,sorted(o)
def rebuild(k):
 sh,e=k;g,ed=baseline(*sh)
 for a,b in e:ed(a,b)
 return g

D={}
for a in it.product((-1,0,1),repeat=10):
 d=tuple(-a[i]-a[(i+1)%10] for i in range(10))
 if min(d)>=0 and all(-1<=a[i]-d[(i+1)%10]<=0 and -1<=a[i]-d[(i-2)%10]<=0 for i in range(10)):
  D.setdefault(d,[]).append(a)
assert sum(map(len,D.values()))==101
assert all(sum(d[::2])==sum(d[1::2])<=3 and d.count(2)<=1 and (sum(d[::2])!=3 or 1 not in a) and (sum(d[::2]) or not any(a)) for d,ls in D.items() for a in ls)

def check(g,cert):
 req,r=roots(g);cols=[]
 def options(side):
  ix=[k for k in range(20) if k//2%2==side]
  for bits in range(1024):
   pts=tuple(x for i,x in enumerate(ix) if bits>>i&1);q=set(pts)
   if any(req[x][y]==0 for x,y in it.combinations(pts,2)) or any(len(q&g[x])>1 for x in pts):continue
   yield pts,tuple(sum(x//2==j for x in pts) for j in range(side,10,2))
 for (I,l),(J,m) in it.product(options(0),options(1)):
  if sum(l)!=sum(m):continue
  d=sum(zip(l,m),())
  if d not in D or any(req[i][j]==0 for i in I for j in J):continue
  S=set(I+J)
  if any(len(g[x]&S)>1 for x in S):continue
  for a in D[d]:
   if any(a[p]==r[x][p]==1 for x in S for p in range(10)):continue
   for p in range(10):
    v=sum(r[x][p]==1 for x in S);z=sum(r[x][p]==-1 for x in S);sh=-4*a[p]-2
    if max(v,z+sh)+max(z,v-sh)>v+z+14-len(S):break
   else:cols.append((sum(1<<x for x in S),a,d))
 def has(s,x):return (s>>x)&1
 mult=dict(cert);assert len(mult)==len(cert);tot=[0]*len(cols);rhs=0;ri=-1
 def add(b,co,ineq=False):
  nonlocal ri,rhs
  ri+=1
  if ri not in mult:return
  k=mult.pop(ri);assert not ineq or k>=0;rhs+=k*b
  for n,(s,a,d) in enumerate(cols):tot[n]+=k*co(s,a,d)
 add(79,lambda s,a,d:1)
 for i in range(10):
  for sign,n in [(1,7),(-1,18)]:
   add(n-sum(r[x][i]==sign for x in range(20)),lambda s,a,d:a[i]==sign)
  add(req[2*i][2*i]+req[2*i+1][2*i+1],lambda s,a,d:d[i])
  add(req[2*i][2*i+1],lambda s,a,d:d[i]*(d[i]-1)//2)
  for j in range(i):add(sum(req[x][y] for x in (2*i,2*i+1) for y in (2*j,2*j+1)),lambda s,a,d:d[i]*d[j])
  for j in range(10):
   add(-4*(r[2*i][j]+r[2*i+1][j])-4-sum(r[y][j] for x in (2*i,2*i+1) for y in g[x]),lambda s,a,d:d[i]*a[j])
  for j in range(i+1):
   v=25
   for k in range(i,j,-1):v=4+7*(r[2*k-2][i]+r[2*k-1][i])-v
   add(v-sum(x[i]*x[j] for x in r),lambda s,a,d:a[i]*a[j])
 for x in range(20):
  add(req[x][x],lambda s,a,d:has(s,x))
  for y in range(x):add(req[x][y],lambda s,a,d:has(s,x)*has(s,y))
  for j in range(10):add(-4*r[x][j]-2-sum(r[y][j] for y in g[x]),lambda s,a,d:has(s,x)*a[j])
 for x,y,z in it.combinations(range(20),3):
  mask=(1<<x)|(1<<y)|(1<<z)
  if any(s&mask==mask for s,a,d in cols):add(1-len(g[x]&g[y]&g[z]),lambda s,a,d:s&mask==mask,True)
 assert len(cols)>0 and not mult and rhs<0 and min(tot)>=0
 return len(cols),len(cert)
CERT={"2:0":[[36,-1]],"2:1":[[36,-1]],"2:2":[[57,3],[79,1],[91,4],[142,-1],[143,3],[170,1],[187,2],[236,2],[249,-2],[258,-2],[287,2],[289,1],[313,4],[336,-1],[352,3],[361,1],[373,1],[379,2],[386,1],[416,-4],[447,1],[453,1],[455,1],[469,4],[481,-3],[507,1],[520,2],[541,1],[567,2],[584,-1],[606,1],[626,4],[642,-3],[643,1],[686,1],[699,2],[820,3]],"2:3":[[19,-1],[93,1],[211,-1],[238,1],[249,-1],[258,-1],[286,1],[361,-1],[380,1],[389,-1],[409,-1],[429,1],[460,-1],[470,1],[495,1],[568,1],[597,1],[605,1],[606,-1],[616,-1]],"2:4":[[31,-18],[50,-16],[91,18],[93,41],[118,14],[144,-37],[145,30],[146,-9],[175,-1],[199,43],[201,16],[203,10],[205,36],[234,34],[236,39],[238,12],[246,18],[247,-31],[251,-39],[270,1],[284,-36],[288,-24],[289,16],[317,2],[321,-34],[323,52],[368,5],[374,-10],[380,18],[389,26],[401,41],[407,-13],[411,-12],[416,39],[433,6],[455,-37],[460,4],[470,43],[478,-9],[484,-12],[487,23],[495,13],[496,-10],[510,25],[521,18],[527,4],[532,10],[548,43],[568,49],[597,41],[613,34],[626,-34],[627,5],[635,39],[649,4],[748,15],[796,5],[891,32],[925,36]],"2:5":[[36,-1]],"2:6":[[36,-1]],"2:7":[[91,1],[170,1],[281,1],[612,1]],"2:8":[[91,1],[170,1],[267,1],[642,1]],"2:9":[[1,3],[19,-5],[50,-3],[70,3],[99,-5],[116,7],[143,6],[145,4],[146,-3],[148,3],[170,3],[180,-12],[200,-3],[203,4],[205,3],[232,5],[234,3],[236,7],[239,-4],[250,3],[251,-1],[263,2],[289,-6],[300,4],[379,4],[389,3],[401,6],[416,7],[476,-1],[484,-4],[487,6],[488,-3],[495,4],[496,-3],[505,1],[513,3],[521,7],[533,-3],[548,7],[554,-1],[561,3],[567,6],[597,6],[605,7],[612,-3],[626,-3],[635,7],[842,4],[950,6]],"2:10":[[36,-1]],"2:11":[[36,-1]],"2:12":[[143,1],[236,1],[392,1],[481,1]],"2:13":[[143,1],[236,1],[392,1],[481,1]],"2:14":[[31,-8],[33,2],[55,-52],[70,24],[91,12],[96,2],[112,4],[117,-2],[145,25],[169,-4],[172,15],[175,-10],[180,-36],[201,11],[203,10],[205,2],[232,15],[234,8],[236,16],[238,10],[249,-16],[263,16],[272,-27],[274,-9],[284,16],[321,-8],[352,1],[373,10],[407,-10],[409,-26],[433,20],[460,10],[469,1],[476,-19],[478,-1],[484,-10],[495,16],[496,-10],[521,16],[531,-10],[554,5],[561,10],[567,9],[575,10],[582,-4],[597,18],[613,8],[626,-8],[627,2],[862,20],[975,16]],"3:0":[[91,1],[107,-1],[131,-1],[142,-1],[201,1],[244,1],[281,1]],"3:1":[[82,-1],[114,-1],[115,-1],[170,1],[234,1],[263,1],[612,1]],"3:2":[[101,1],[142,-1],[201,1],[244,1],[476,-1]]}
def main():
 nc=nr=0
 for w,sizes in [(2,(48,15)),(3,(16,3)),(4,(0,0))]:
  raw,keys=allgs(w);assert (raw,len(keys))==sizes
  for i,k in enumerate(keys):
   a,b=check(rebuild(k),CERT[f'{w}:{i}']);nc+=a;nr+=b
  print('w',w,'locally surviving placements before final orbit quotient',raw,'classes',len(keys))
 print('PASS exterior columns',nc,'nonzero multipliers',nr)

def check_completions():
 from collections import defaultdict
 def iso(H,K):
  if sorted(map(len,H.values()))!=sorted(map(len,K.values())):return
  bins=sorted(set(map(len,H.values())))
  l=[[x for x in sorted(H) if len(H[x])==k] for k in bins];r=[[x for x in sorted(K) if len(K[x])==k] for k in bins]
  for z in it.product(*(it.permutations(o) for o in r)):
   f=dict(zip(it.chain(*l),it.chain(*z)))
   if all({f[y] for y in H[x]}==K[f[x]] for x in H):yield f
 out=[]
 for twist in (0,1):
  E=[(2*i,2*i+1) for i in range(5)]+[(2*i+k,2*((i+1)%5)+(k^(twist if i==4 else 0))) for i in range(5) for k in (0,1)]
  G={x:{y for e in E if x in e for y in e if y!=x} for x in range(10)}
  F=[K for K in it.combinations(E,5) if len(set(it.chain(*K)))==10 and all(sum(y in G[x] for x in a for y in b) in (0,2) for a,b in it.combinations(K,2))]
  assert len(F)==1
  for end in (4,5):
   r=(0,end);H={x:G[x]-set(r) for x in G if x not in r}
   reach={next(iter(H))}
   for _ in H:reach |= set.union(*(H[x] for x in reach))
   assert reach==set(H)
   for h,labels in out:
    if next(iso(H,h),None)!=None:break
   else:h=H;labels=set();out.append((h,labels))
   for f in iso(H,h):
    labels.add(tuple(sorted(tuple(sorted(f[y] for y in G[k])) for k in r)))
 assert len(out)==4 and [len(S) for h,S in out]==[1,2,2,1]
 for h,S in out:
  for a,b in it.combinations(S,2):
   assert any(len({*i,*j})>=4 and any(y not in h[x] and h[x]&h[y] for x,y in it.combinations(set(i)&set(j),2)) for i in a for j in b)
 assert len({((-1+i)%5,(2+i)%5) for i in range(5)})==5
 assert [d for d in D if d[0]==2]==[(2,0,0,1,0,0,0,1,0,0)]
 print('PASS complete and punctured ten-blocks, unique rung system and schedule')

if __name__=='__main__':main();check_completions()
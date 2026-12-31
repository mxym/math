from itertools import product
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
@lru_cache(None)
def mult(s,cap):
 if s<0 or s>sum(cap):return []
 if not cap:return [()]
 return [(a,)+x for a in range(max(0,s-sum(cap[1:])),min(s,cap[0])+1)for x in mult(s-a,cap[1:])]
def make(b,k=4):
 # labels W+/-, X+/-, U+/-, V+/-, R(hf,hg), Z(Pf,Pg)
 u=8-k # k4: u4; k3:u5. ell=4. All private sites active
 R=[(4,1,1,-1,-1),(4,-1,-1,-1,-1),(k,1,-1,-1,-1),(k,-1,1,-1,-1),(u,1,0,-1,1),(u,-1,0,-1,1),(u,0,1,1,-1),(u,0,-1,1,-1)]
 p=15-3*u-b
 for i,j in product((0,1),repeat=2):
  n=((b,7-b),(7-b,55-sum(a[0]for a in R[:8])-14+b))[i][j]
  if n:R.append((n,0,0,i,j))
 for i,j in product((2,3),repeat=2):
  n=((28+p,8-p),(8-p,p))[i-2][j-2]
  if n:R.append((n,0,0,i,j))
 assert sum(x[0]for x in R)==99
 return R
def stars(b,k):
 R=make(b,k);nr=len(R);rr=[i for i,z in enumerate(R)if i>=8 and z[3]<2];zz=[i for i,z in enumerate(R)if z[3]>=2];K=[[i for i in rr if R[i][3+s]==0]for s in (0,1)]
 for i,(n,f,g,h,hg)in enumerate(R):
  Z=(i in zz);bd=10 if Z else 6
  cap=[z[0]-(i==j) for j,z in enumerate(R)]
  pool=defaultdict(list)
  for zzs in mult(14-bd,tuple(cap[j]for j in zz)):
   pp=tuple(sum(v*(R[j][s+3]==3)for j,v in zip(zz,zzs))for s in (0,1))
   if any((x and y!=2)or(t==0 and y not in(3,4))or(t==1 and y>1)or (t>=2 and y>(2 if t==2 else 0))for x,t,y in ((f,h,pp[0]),(g,hg,pp[1]))):continue
   pool[pp].append(zzs)
  ff=(h,h) if not f else ((0,4)if f==1 else(4,0));gg=(hg,hg)if not g else ((0,4)if g==1 else(4,0))
  out=[]
  mxw=4 if i in (0,1)else (1 if k==4 else 3);mxx=4 if i in (2,3)else (1 if k==4 else 3)
  for a,bb,c,d in product(range(mxw+1),range(mxw+1),range(mxx+1),range(mxx+1)):
   v=(a,bb,c,d,ff[0]-a-c,ff[1]-bb-d,gg[0]-a-d,gg[1]-bb-c)
   if min(v)<0 or sum(v)>bd or any(x>y for x,y in zip(v,cap)):continue
   if i in (0,1):
    if c+d or (k==4 and a+bb!=3) or (k==3 and a+bb<2):continue
   if i in (2,3):
    if a+bb or (k==4 and c+d!=3) or(k==3 and c+d not in (2,3)):continue
   if 4<=i<8 and ((k==4 and a+bb!=1)or c+d!=1):continue
   for rr0 in mult(bd-sum(v),tuple(cap[j]for j in rr)):
    vt=v+rr0
    yy=(int(h==3)-int(h==0)-int(f==1),int(hg==3)-int(hg==0)-int(g==1))
    pp=tuple(sum(vt[j]for j in K[s])+(ff,gg)[s][0]-2-4*yy[s] for s in (0,1))
    for z in pool.get(pp,()):out.append(vt+z)
  yield out

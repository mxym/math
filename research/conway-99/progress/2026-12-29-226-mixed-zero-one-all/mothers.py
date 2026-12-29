from rootrow import *
from collections import Counter
from itertools import permutations as per
from itertools import combinations as C
def maps(nr,n):
 best=None;gs=[]
 for p in P:
  near=pts(nr[p]);zz=sorted(x for x in near if x not in H and not neg0>>x&1);omit=[i for i in near if (neg0>>i&1) and nr[i]&nr[p]&neg0]
  for h in per(H):
   for u in per(zz):
    for o in per(omit):
     z=h+u;v=z+tuple(pts(nr[i]&nr[p])[0]for i in z)+o
     assert len(v)==14 and len(set(v))==14
     key={p:30,**{i:j for j,i in enumerate(v)}}
     for i in range(28):
      if i not in key:
       a,b=sorted(key[w]for w in pts(nr[i]&nr[p]));key[i]=100+14*a+b
     sig=tuple(sorted((key[i],neg0>>i&1,n>>i&1,tuple(sorted(key[j]for j in pts(nr[i]))))for i in range(28)))
     if best is None or sig<best:best=sig;gs=[key]
     elif sig==best:gs.append(key)
 return best,gs
def mats(nr,h):
 # u can be both in common of only two true isolated and in a side, k=5 -> (2,3) on positive wings.
 Lh=nr[h]&Ll
 opts=[]
 for vv in V:
  sel=[]
  for z in C(vv,5):
   u=bit(z);U=bit(vv)&Ftc&~u;ku=U.bit_count()
   if ku not in (2,3) or any(nr[i]&Lh for i in z):continue
   if any((nr[i]&(u|Ll)).bit_count()>1 for i in z):continue
   sel.append((u,ku,U))
  opts.append(sel)
 for (u,k1,x),(v,k2,y) in product(*opts):
  if k1+k2!=5:continue
  n=u|v|Ll|1<<h
  if any((nr[i]&n).bit_count()!=(nr[i]&Pl).bit_count()for i in pts(n)):continue
  d=tuple(4-4*(n>>i&1)+4*(Pl>>i&1)+(nr[i]&Pl).bit_count()-(nr[i]&n).bit_count()for i in range(28))
  if min(d)<0 or max(d)>4:continue
  if (d[0],d[1])!=(0,4) and (d[0],d[1])!=(4,0):continue
  if sum(d[i] for i in pts(x|y))!=14:continue
  yield n,d,x|y
def labels(nr,n,d,U,h):
 out=[]
 for p,v in zip(P,V):
  z=1-h;vp0=sorted(i for i in v if not n>>i&1)
  sw=nr[p];used={nr[i]&sw for i in range(28) if not ((1<<p)|sw)>>i&1}
  zs=[i for i in vp0 if bit([z,i])not in used and not nr[i]>>z&1]
  allT=[zz for zz in C(vp0,2)if not nr[zz[0]]>>zz[1]&1 and bit(zz)not in used]
  ss=[]
  for zset in C(zs,4):
   if (bit(zset)&U).bit_count()!=2:continue
   deg=tuple(d[i]-(i in zset) for i in vp0)
   if sum(deg)!=10 or min(deg)<0:continue
   ds=dict(zip(vp0,deg));ts=[]
   for sub in C(allT,5):
    if all(sum(i in p0 for p0 in sub)==ds[i] for i in vp0):ts.append(tuple(bit(x)for x in sub))
   if ts:ss.append((zset,ts))
  out.append(ss)
 return out
def catalog():
 ctr=Counter();rr=[]
 for t in cores():
  for pm in perm(range(22,26)):
   nr=board(t,pm)
   if not nr:continue
   for h in H:
    for n,d,U in mats(nr,h):
     ctr['far']+=1
     zz=labels(nr,n,d,U,h)
     if all(zz):rr.append((t,pm,h,n,d,U));ctr['keep']+=1;ctr['Zbags']+=len(zz[0])*len(zz[1]);ctr['Tbags']+=sum(len(ts) for _,ts in zz[0])*sum(len(ts)for _,ts in zz[1])
 print(ctr,flush=True);return rr

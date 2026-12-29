from core import *
from shadows import near,tchoice
from itertools import combinations as C
import json,glob,hashlib,sys,time
def cols(nr,n,d,k):
 free=[]
 for p in P:
  side=nr[p];used={nr[i]&side for i in range(28)if not (side|1<<p)>>i&1}
  assert len(used)==13
  free.append([bit([a,b])for a,b in C(pts(side),2)if not nr[a]>>b&1 and bit([a,b])not in used])
  assert len(free[-1])==71
 ij=list(C(range(26),2));need=[2-(nr[i]>>j&1)-(nr[i]&nr[j]).bit_count()for i,j in ij];ids={p:142+l for l,p in enumerate(ij)}
 fdeg=tuple(0 if (neg0|Pl)>>w&1 else 4+(nr[w]&Pl).bit_count()-(nr[w]&neg0).bit_count()for w in range(28))
 f2=lambda x:x*(x-1)//2
 rhs=[1]*142+need+list(d[:26])+[10,90-sum(map(f2,d)),160-8-2*k-sum(x*y for x,y in zip(d,fdeg)),56-sum(map(f2,fdeg))]
 for x,sz in [(d,10),(fdeg,8)]:
  rhs.extend(2*sz-x[w]-sum(x[v]for v in pts(nr[w]))for w in range(26))
 assert len(rhs)==549
 def gen():
  for i,l in enumerate(free[0]):
   for j,r in enumerate(free[1]):
    if (l^r)&Hmask:continue
    m=l|r;w=pts(m);row=[ids[p]for p in C(w,2)]
    if any(need[s-142]==0 for s in row):continue
    f0=bool(l&Hmask and l&Ftc)
    if f0!=bool(r&Hmask and r&Ftc):continue
    dcore=(m&n).bit_count();fcore=(m&neg0).bit_count()
    if f0 and fcore or max(dcore,fcore)>4:continue
    for t in [False,True]:
     if t and (dcore or m&(Ll|Hmask) or f0 or any(not d[u]for u in w)):continue
     a=0 if t else 4-dcore;b=0 if f0 else 4-fcore
     base=[(i,1),(71+j,1)]+[(z,1)for z in row]
     if t:base+=[(467+u,1)for u in w]+[(493,1)]
     base.extend([(494,f2(a)),(495,a*b),(496,f2(b))]);base.extend((497+u,a)for u in w);base.extend((523+u,b)for u in w)
     yield base
 return rhs,gen()
def verify(nr,n,d,k,price):
 gap,mx,x=price;y=dict(x);rhs,cols0=cols(nr,n,d,k)
 assert len(y)==len(x)and all(0<=j<len(rhs)for j in y)
 top=None;nc=0
 for rr in cols0:
  cost=sum(y.get(j,0)*w for j,w in rr);top=cost if top is None else max(top,cost);nc+=1
 assert max(0,top)==mx and sum(rhs[j]*v for j,v in y.items())-71*mx==gap>0
 return nc

def stage():
 import base64,gzip
 raw=gzip.decompress(base64.b64decode(''.join(p.read_text().strip()for p in sorted(__import__('pathlib').Path('.').glob('prices-*.b64')))))
 assert hashlib.sha256(raw).hexdigest()==SHA
 prices={i:(nc,pr)for i,nc,pr in json.loads(raw)};rr=[];cc=Counter();ncols=0;liv=[];spent=set()
 for t in cores():
  cc['roots']+=1
  for pm in perm(range(22,26)):
   nr=board(t,pm)
   if nr is None:continue
   cc['boards']+=1
   for n,d,k in mothers(nr):
    cc['mother',k]+=1
    ss=[tchoice(v,n,d)for v in near(nr)]
    if not all(ss):continue
    i=len(rr);rr.append((t,pm,n,d,k,[len(x) for x in ss]))
    if k not in (4,5):continue
    if i not in prices:liv.append(i);cc['retained',k]+=1;continue
    nc,pr=prices[i];assert nc==verify(nr,n,d,k,pr);spent.add(i);ncols+=nc;cc['priced',k]+=1
 assert len(rr)==242 and len(liv)==94 and len(spent)==len(prices)==84 and ncols==224226
 print('28',dict(cc),'strict prices',len(spent),'columns',ncols,'retained',len(liv),flush=True)
 return rr,liv

SHA='b4f47f9f23bbfb4b25842b3f2fec6c7460319ad8716253b397bcbc58ec27e1f6'

# Standard-library checker, no solver or discovery cache.
from pathlib import Path
import itertools as I,json,sys
d=Path(__file__).resolve().parent
mod={};exec((d/'stars.py').read_text(),mod)
def ck(k,pr):
 R=mod['atoms'](*k);cnt=[r[0]for r in R];nt=len(R);bt=[r[1]<4 for r in R]
 y={tuple(u[:-1]):u[-1]for u in pr[0]} if pr else {}
 def val(*k):return y.get(k,0)
 g=-sum(v*val('n',i)for i,v in enumerate(cnt));ncol=0
 for i,ni in enumerate(cnt):
  for j in range(i,nt):
   if bt[i]==bt[j]:g-=2*ni*(cnt[j]-(i==j))*val('p',i,j)
 for R,B,Z,i,bs,zc in mod['gen'](*k):
  if not bs:
   assert pr is None;return 0,0,0
  for hh,ls in ((0,bs),(1,[(zz,pp)for pp in sorted({p for _,p in bs})for zz in zc[pp]])):
   for seq,pp in ls:
    a=val('j',i,*pp)*(1-2*hh)+(0 if hh else val('n',i))
    hits=[(j,v)for j,v in zip(Z if hh else B,seq)if v]
    for j,v in hits:
     if i!=j:a+=(1 if j>i else -1)*v*val('e',min(i,j),max(i,j))
     if i<=j and bt[i]==bt[j]:a+=v*val('p',i,j)
     for l,w in hits:
      if j<=l:a+=v*(w-(j==l))*val('p',j,l)
    g+=99*min(0,a);ncol+=1
 assert pr and g==pr[1] and g>0,(k,ncol,g);return ncol,len(y),g
if __name__=='__main__':
 if not __debug__:raise RuntimeError('assertions required')
 tot=nn=0
 for b,sizes in [(0,(961,153,402)),(2,(1026,155,9398)),(3,(443,122,4278))]:
  k=(b,0,0,0);n,t,g=ck(k,json.loads((d/f'price-{b}.json').read_text()));assert (n,t,g)==sizes
  print(b,n,t,g);tot+=t;nn+=n
 assert (nn,tot)==(2430,430)
 print('PASS all b except b=1 excluded; 2430 exact columns / 430 multipliers, genuine positives p=3.')

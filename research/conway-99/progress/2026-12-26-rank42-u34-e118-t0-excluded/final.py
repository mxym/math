from itertools import combinations,combinations_with_replacement
from collections import Counter
from functools import cache
from pathlib import Path
import sys,json,numpy as np
from importlib.util import spec_from_file_location,module_from_spec
p=spec_from_file_location('conwaye118parent',Path(sys.argv[3])/'verify.py');par=module_from_spec(p);p.loader.exec_module(par)
Pdata=par.Pdata;check=par.check;decode=par.decode;make34=par.make34;r=par.r
@cache
def matchq(h):
 if len(h)<2:return ((),)
 o=set(matchq(h[1:]))
 for j in range(1,len(h)):
  for q in matchq(h[1:j]+h[j+1:]):
   o.add(tuple(sorted(q+((min(h[0],h[j]),max(h[0],h[j])),))))
 return tuple(sorted(o))
def Mlow(B,meta=False):
 if meta:D,mt=Pdata(B,meta=True)
 else:D=Pdata(B)
 if len(D)==1:return D
 E,b,k,K=D;n=len(B)+1;Q=E[n+1:2*n+1,:].T;sp=[(i,j)for i in range(n) for j in range(i,n)]
 ep=[0]+[[0,8,2,10,4,12,6][(x*x+y*y)%7]for x,y,nn in B]
 idx=[];mats=[];ss=np.flatnonzero(K>=0);ix=np.flatnonzero(K<0)
 for j in ix:
  h=tuple(i for i,kj in enumerate(Q[j])for _ in range(kj)); q=len(h); 
  for M1 in matchq(h):
   if len(M1)<q//2-1:continue
   if q==2 and any(ep[i] in(0,6,10) for i in h) and not M1:continue
   idx.append(j);mats.append(M1)
 idx=np.array(idx+list(ss));lp=len(mats);F=np.zeros((len(sp),len(idx)),np.int16);mp={p:i for i,p in enumerate(sp)}
 for j,M1 in enumerate(mats):
  for u,v in M1:F[mp[u,v],j]-=1+(u==v)
 for row,(u,v) in enumerate(sp):F[row,lp:]=(K[ss]==u)*Q[ss,v]
 D1=np.vstack((E[:k,idx],F,E[k:,idx])),np.r_[b[:k],np.zeros(len(sp),np.int64),b[k:]],k+len(sp),K[idx]
 return (D1,{p:(a[idx],b[idx],c,l,y[idx]) for p,(a,b,c,l,y)in mt.items()}) if meta else D1
def check_ranges(B,tr,fn):
 (E,b,k,K),mt=fn(B,meta=True);L=[];n=len(set(K));stats=Counter()
 for t,(yl,zl,tot,ls,ys)in mt.items():L.append((np.searchsorted(ls,yl),np.searchsorted(ls,tot-zl,side='right')-1,ls,ys))
 assert len(L)==24 and len(b)>=k+2*len(L)
 for j,(_,_,ls,ys)in enumerate(L):assert np.array_equal(E[len(b)-48+2*j],ys) and np.array_equal(E[len(b)-47+2*j],-ys) and b[len(b)-48+2*j]==ls[0] and b[len(b)-47+2*j]==-ls[-1]
 def rec(rg,node):
  mask=np.ones(len(K),bool);C=b.copy()
  for j,(aa,bb)in enumerate(rg):
   lo,hi,ls,ys=L[j];mask&=(lo<=bb)&(hi>=aa);C[len(b)-48+2*j]=ls[aa];C[len(b)-47+2*j]=-ls[bb]
  if node==0:assert len(set(K[mask]))<n;stats['empty']+=1;return
  if isinstance(node,list):check((E[:,mask],C,k,K[mask]),node);stats['strict']+=1;return
  j,cut=node['r'];aa,bb=rg[j];assert 0<=j<len(L) and aa<=cut<bb and len(node['x'])==2;stats['split']+=1
  for p,q in zip([(aa,cut),(cut+1,bb)],node['x']):
   h=list(rg);h[j]=p;rec(h,q)
 rec([(0,len(m[2])-1)for m in L],tr);return dict(stats)


rows=[[35050],[18832,37155,37789,42492,42499,42634,42642,42745,43829,43884]]
def main():
 P=json.loads((Path(__file__).parent/'end.json').read_text());c=Counter()
 for f,rr in zip([2,3],rows):
  B=make34(r.vec(0,34,212)[f],True)
  for j in rr:
   ky=str(f)+','+str(j)
   if j in (42634,42745):
    p=decode(P.pop(ky));z=check_ranges(B[j],p,Mlow);print('tree',f,j,z,flush=True);c['tree']+=1
   else:
    p=P.pop(ky);D=Mlow(B[j]);check(D,p);print('exact full matching price',f,j,D[0].shape,flush=True);c['price']+=1
 assert not P and c=={'tree':2,'price':9};print('PASS all eleven. Physical E=C=212,u34,m1,r7,e118,T0 impossible')
if __name__=='__main__':main()

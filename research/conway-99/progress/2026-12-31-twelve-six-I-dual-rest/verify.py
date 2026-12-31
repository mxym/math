from pathlib import Path as P
import sys,json,numpy as np,collections
own=P(__file__).resolve().parent
p,c,o,d,outer=map(lambda x:P(x).resolve(),sys.argv[1:6]);row=P(sys.argv[6]).resolve() if len(sys.argv)>6 else None
sys.path[:0]=[str(outer),str(o),str(d)]
from columns import matrix
from coresI import sectors
from gram import gram
import cores
cores.init(p,c,row)
saved=json.loads((own/'prices.json').read_text());neg=json.loads((d/'witness.json').read_text())
expected={2555: [23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38], 2677: [23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 35, 36, 37, 38], 2687: [24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38], 2938: [23, 24, 25, 27, 28, 29, 31, 32, 33, 36, 37, 38], 2951: [23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38]}
assert set(map(int,saved))==set(expected)
counts=[0]*7
for key,proofs in saved.items():
 i=int(key);data=cores.core(i);E=data[2];t=list(sectors(i,data));removed=set();cols=0;ss=[];gaps=[]
 for ii,j,ind,w,cost in neg:
  if ii!=i:continue
  assert j not in removed;G=gram(t[j]);assert sum(w[a]*w[b]*int(G[x,y])for a,x in enumerate(ind)for b,y in enumerate(ind))==cost<0;removed.add(j)
 for j,k,st,ncol,gap,w in proofs:
  assert j not in removed and k==t[j][0];removed.add(j)
  res=matrix(t[j],E)
  if st=='DIRECT':assert res is None and ncol==0
  else:
   X,b,h,_=res;X=X.tocsr();assert X.shape[1]==ncol and gap>0 and len(w)==len({r for r,v in w}) and all(0<=r<len(b)and type(v)is int for r,v in w)
   # Use Python unbounded int even for the price-column product.
   ycc=[0]*ncol;v0=0
   for r,v in w:
    v0+=int(b[r])*v
    for k0 in range(X.indptr[r],X.indptr[r+1]):
     ycc[X.indices[k0]]+=int(X.data[k0])*v
   assert v0-sum(int(h[a])*max(0,y)for a,y in enumerate(ycc))==gap
   cols+=ncol;ss.append(len(w));gaps.append(gap)
  print(i,j,k,st,ncol,gap,flush=True)
 live=[(j,x[0])for j,x in enumerate(t)if j not in removed]
 print('END',i,'diagrams',len(t),'live',live,'priced columns',cols,'weights',sum(ss),'minimum positive gap',min(gaps),flush=True)
 assert [j for j,e in live]==expected[i] and len(t)==39
 counts=[a+b for a,b in zip(counts,(len(t),len(live),len(proofs),cols,sum(ss),len(removed)-len(proofs),min(gaps)))]
assert counts[:6]==[195,74,116,924099,1104,5],counts
print('PASS',counts[:6],flush=True)

import json,base64,zlib
from pathlib import Path
import numpy as np
def run(d,price,cols=None):
 assert set(map(int,price))==set(range(13))
 seen=[];stop=[]
 for j,(k,D,dd,tr,rr,lo,hi,var)in enumerate(layouts()):
  assert tr==44
  if cols is not None and j not in cols:continue
  if str(j)not in price:stop.append(j);continue
  ch={i:tuple(range(lo[var.index((w,i))],hi[var.index((w,i))]+1)for w in ('T','V'))for i in D[3]}
  out=realm(k,dd,False,ch);assert out is not None
  A,b,_,_=out;data=price[str(j)];y=data['price'];y=json.loads(zlib.decompress(base64.b64decode(y))) if isinstance(y,str)else y
  assert A.shape==(data['rows'],data['cols']);v=np.zeros(A.shape[0],np.int64)
  for i,x in y:assert type(i) is int and type(x) is int and 0<=i<len(v) and x and not v[i];v[i]=x
  assert len(v)*max(map(abs,map(int,v)))*max(int(abs(A).max()),int(abs(b).max()))<2**62
  m=int(b@v);z=int((A.T@v).min());assert m==-data['margin'] and m<0 and z>=0
  print('strict',j,A.shape,m,z,flush=True);seen.append((j,A.shape[1],-m))
 assert not stop
 if cols is None:assert len(seen)==13 and sum(z[1]for z in seen)==518492 and min(z[2]for z in seen)==19640
 print('CHECK',len(seen),sum(z[1]for z in seen),min([z[2]for z in seen],default=0),'unpriced',stop)

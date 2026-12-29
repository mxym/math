import json,zlib
from pathlib import Path
from exterior import np,masks,idx
def check(i,trace):
 seen=set();leaves=[];nodes=0
 def rec(A,P,Y,S,key):
  nonlocal nodes
  nodes+=1;assert key not in seen;seen.add(key)
  x,M,b=idx(A,P,Y,S);row=trace[key];t=row[0]
  if t=='empty':
   assert M is None or not len(x);return
  if t=='price':
   _,n,vec,gap=row;v=np.array(vec,dtype=np.int64);assert n==len(x) and max(map(abs,vec))*max(M.shape)*99*14<2**62
   assert (99-len(A))*int((v@M).min())-int(v@b)==gap and gap>0;leaves.append((len(A),len(x),gap));return
  assert t=='branch';_,j,n,bb=row;ids=np.flatnonzero(M[j]);assert n==len(x) and len(ids)==bb and b[j]>0
  for m in ids:
   w=x[m];G=np.pad(A,((0,1),(0,1)));G[-1,:-1]=G[:-1,-1]=w
   V=np.concatenate([np.column_stack([x,np.full(len(x),d,dtype=x.dtype)])for d in (0,1)])
   rec(G,np.pad(P,((0,0),(0,1))),np.pad(Y,((0,0),(0,1))),V,key+'.'+str(m))
 A,P,Y,S=masks(i);rec(A,P,Y,S,'r');assert len(seen)==len(trace)
 print('integer tree',i,'nodes',nodes,'strict leaves',len(leaves),'max named',max(x[0]for x in leaves),'min gap',min(x[2]for x in leaves),flush=True)

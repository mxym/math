from pathlib import Path
import sys,json,zlib,base64,itertools
import numpy as np
from scipy.sparse import csr_matrix,vstack
from itertools import combinations,product
from collections import Counter
here=Path(__file__).parent;old=Path(sys.argv[3])
r6={'__name__':'up','__file__':str(old/'verify.py')}
exec((old/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],r6)
exec((here/'charts.py').read_text())
def run():
 pre=r6['getpr']('joint37');cells=[(k,p)for k,p in r6['centered']()if ','.join(map(str,k))not in pre];assert len(cells)==47
 db=json.loads((here/'prices.json').read_text());seen=set();left={};metrics=[];nz=0
 for i,(key,pp)in enumerate(cells):
  e,T,ey,ty,hc=key;M,b,ne=r6['projtest'](key,pp);F=np.array(pp,np.int32).T;cs=r6['f1'](e,T,1,ey,ty,hc,(min(F[0]),max(F[0])),(min(F[1]),max(F[1])))[-1]
  K=list(charts6(hc,ty-T));out=[]
  for j,(mode,sgu,pa,ca)in enumerate(K):
   k=f'{i}/{j}';nz+=1
   if k not in db:out.append(j);continue
   E,bb,L,d=pair6(M,b,ne,cs,hc,mode,sgu,pa,ca);V=vstack([E,-L],format='csr',dtype=np.int64);bc=np.r_[bb,-np.asarray(d,np.int64)];y=np.zeros(len(bc),np.int64)
   for k0,x in json.loads(zlib.decompress(base64.b64decode(db[k]))):assert type(k0)is int and type(x)is int and x and 0<=k0<len(bc)and not y[k0];y[k0]=x
   assert len(bc)*max(abs(int(x))for x in y)*max(int(abs(V).max()),int(abs(bc).max()))<2**62
   assert min(y[len(bb):],default=0)>=0 and max(y@V)<=0 and int(y@bc)>0
   metrics.append((V.shape[1],int(y@bc)));seen.add(k)
  left[i]=out
 gone=[(i,cells[i][0])for i in range(47)if not left[i]]
 assert nz==210 and seen==set(db)and len(seen)==118 and sum(map(len,left.values()))==92
 assert [i for i,_ in gone]==[0,1,5,9,27,33,40,41] and max(cells[i][0][-1]for i,v in left.items()if v)==5
 print('PASS 47 parent slices, 210 radial/sign charts, 118 strict, 92 formal charts in 39 slices; total columns and smallest strict RHS:',sum(x for x,y in metrics),min(y for x,y in metrics));print('Fully excluded',gone)
if __name__=='__main__':run()

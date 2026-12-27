"""Check the sparse integer prices excluding first-source diagrams. Standard library."""
from common import *
from pathlib import Path
import json,base64,zlib
def price(state,record):
 C,G,pool,color=state;p,n,y,z,r,V=color
 gap,ids,vals=record
 right=[];single=[];pr=[]
 for i,g in enumerate(G):
  single.append(len(right));right.append(14-g.bit_count());pr.append({})
  for j in range(i):
   h=2-(g>>j&1)-(g&G[j]).bit_count()
   assert h>=0
   if h:pr[i][j]=len(right);right.append(h)
 block=[]
 for f,targets in [(z,[-4*u-2 for u in z]),(r,[12*p[i]-r[i]+14 for i in range(99)])]:
  block.append(len(right))
  for i,g in enumerate(G):right.append(targets[C[i]]-sum(f[C[j]]for j in inds(g)))
 assert len(ids)==len(vals)==len(set(ids)) and all(0<=i<len(right) for i in ids)
 yy=[0]*len(right)
 for i,a in zip(ids,vals):yy[i]=a
 exact=sum(a*b for a,b in zip(yy,right));ceiling=0
 for e,dom in pool.items():
  assert dom
  weights=[yy[single[i]]+z[e]*yy[block[0]+i]+r[e]*yy[block[1]+i]for i in range(len(C))]
  def weight(m):
   ind=list(inds(m));return sum(weights[i]for i in ind)+sum(yy[pr[j][i]]for i,j in combinations(ind,2))
  ceiling+=max(map(weight,dom))
 assert exact-ceiling==gap and gap>0,(exact,ceiling,gap)
 return gap
def excluded(path):
 arr=[]
 for i in range(4):arr+=json.loads(zlib.decompress(base64.b85decode((path/('base-%d.b85'%i)).read_text().strip())))
 return {row[0]:row for row in arr}
if __name__=='__main__':
 ex=excluded(Path(__file__).resolve().parent);assert len(ex)==155;cnt=0;tot=0;mn=10**90
 for i,(ti,di,q)in enumerate(diagrams()):
  if i not in ex:continue
  _,t,d,w,n,*pr=ex[i];assert(t,d,w)==(ti,di,q[3]);S=seed(q);assert n==sum(map(len,S[2].values()));mn=min(mn,price(S,pr));cnt+=1;tot+=n
 assert cnt==155
 print('PASS',cnt,tot,mn,flush=True)

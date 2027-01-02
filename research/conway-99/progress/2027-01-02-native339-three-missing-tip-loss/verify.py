"""Every adjacent-good partial endpoint is tested; floating point optimizers are not used."""
from pathlib import Path
import sys,collections,json,hashlib,gzip,base64
from itertools import combinations
import numpy as np
here=Path(__file__).resolve().parent;up=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else here.parent/'2027-01-02-native339-five-matched-fork'
for name,hsh in [('boards.py','c436729c20d20687ecbfc4d4c9848b3cd16b1ab33b4748f6372b431788ff7f62'),('rows.py','a6448251a3911b400950c183e4a2c2da8463b98315ac354d82573eb0ef324ab5'),('proof00.txt','91763a7e80c9692d88d4d1f9026bbc6025cb4c8c3cc7fec72eb4d0478bd372c3')]:assert hashlib.sha256((up/name).read_bytes()).hexdigest()==hsh
sys.path.insert(0,str(up));import rows as E,boards
def mats(ix,L,g):
 s=E.start(g);M,rhs,eq,ne=E.span(s)
 ad=(np.array(g,dtype=np.int64)[:,None]>>np.arange(18)&1);vm=(np.array(M,dtype=np.int64)[:,None]>>np.arange(18)&1)
 Y=np.array(s[-1]);W=Y[:,0]-Y[:,1];sg=np.array([E.C(int(m)&63)for m in M]);ew=sg[:,0]-sg[:,1]
 part=[h for h in (3,4,7,8)if L[h].bit_count()==1]
 for j in sorted({i for h in part for i in boards.blocks[h]}):
  t=(1<<j)|(3<<(6+2*j));s0=(-1)**j;A=t>>np.arange(18)&1
  z=3*A-ad@A-s0*W;ext=-vm@A-s0*ew
  # Candidate genuine; all positive pairs are missing and the four zero neighbors at
  # each positive form two edges of the matching in its neighbourhood.
  pos=z==1;zero=z==0;xp=ext==1;xz=ext==0;vis=vm@pos.astype(int)
  ok=(ext!=-2)&(~xp|(vis==0))&(~xz|(vis<=1))
  for u,v in combinations(range(18),2):
   if ad[u,v] and z[u]!=z[v]:ok&=~(xp&(vm[:,u]!=0)&(vm[:,v]!=0))
  pn=ad@pos.astype(int);assert max(pn[zero])<=1
  for i in np.flatnonzero(pos):
   near=np.flatnonzero(ad[i]); 
   for h in near:
    assert not np.any(ad[h,near]&(z[near]!=z[h]))
    ok&=~((vm[:,i]!=0)&(vm[:,h]!=0)&(ext!=z[h]))
  us=np.flatnonzero(zero);extra=(vm[:,us]*(xp[:,None])).T
  A=np.vstack([eq,extra])[:,ok].astype(np.int64);b=np.r_[rhs,1-pn[us]].astype(np.int64)
  yield j,A,b,ne
def main():
 prior=json.loads(gzip.decompress(base64.b64decode((up/'proof00.txt').read_text())));parents=list(boards.rec([],list(range(64))))
 assert len(prior)==len(parents)==778 and sum(t[0]=='left'for t in prior)==313
 saved=json.loads((here/'prices.json').read_text());pool=saved['pool'];host=saved['hosts'];assert len(set(map(str,pool)))==len(pool)
 c=collections.Counter();rows=terms=columns=0;gap=10**20;used=set()
 for ix,((L,g),p)in enumerate(zip(parents,prior)):
  if p[0]!='left' or not any(L[h].bit_count()==1 for h in (3,4,7,8)):continue
  tags=host[str(ix)];actual={}
  for k,A,b,ne in mats(ix,L,g):
   sig=tags[str(k)];actual[str(k)]=sig;used.add(sig);p=pool[sig]
   y=np.zeros(len(b),dtype=np.int64);inds=[i for i,t in p];assert len(inds)==len(set(inds)) and all(0<=i<len(y) and t for i,t in p)
   for i,t in p:y[i]=t
   assert max(map(abs,y))*(1+int(max(abs(A).max(),abs(b).max())))*len(y)<2**60
   assert (y[ne:]>=0).all() and (y@A>=0).all() and y@b<0,(ix,k)
   gap=min(gap,-int(y@b));rows+=1;columns+=A.shape[1];terms+=len(p);c[len(p)]+=1
  assert actual==tags
 assert len(host)==308 and rows==1086 and used==set(range(len(pool)))
 assert c=={1:409,3:669,6:5,8:2,55:1}
 print('PASS source 778 -> 313 -> 308; 1086 ordered endpoint tests,',c,'terms',terms,'columns',columns,'minimum gap',gap)
if __name__=='__main__':main()


"""Build all 18+12 marked nonconsecutive-rim contact profiles."""
from pathlib import Path
from hashlib import sha256
import json,itertools,collections,runpy,sys
import numpy as np
here=Path(__file__).resolve().parent
lib=here.parent/'2027-01-02-native339-pure-quartet'/'verify.py'
assert sha256(lib.read_bytes()).hexdigest()=='e9c34339cd043410ba9e7d9d0e8a7c10b844e8e926f03911bac478cec5a4c122'
P=runpy.run_path(str(lib))
def domains(co):
 idx,g,M,b,A,ne,F,sg=co
 group=sorted(set(m&63 for m in M if (m&63).bit_count()==2 and not any(m>>i&1 and m>>((i+1)%6)&1 for i in range(6))))
 choices=[list(itertools.combinations_with_replacement([k for k,m in enumerate(M)if m&63==r],1+int(r in (9,18,36))))for r in group]
 assert len(choices)==9 and sum(len(c[0])for c in choices)==12
 A=A.astype(np.int64);b=b.astype(np.int64);other=A[:,[m&63 not in group for m in M]]
 weights=[]
 for y in json.loads((here/('prices'+str(idx)+'.json')).read_text()):
  assert len(set(j for j,u in y))==len(y)
  v=np.zeros(len(b),dtype=np.int64)
  for j,u in y:
   assert type(j)is int and type(u)is int and 0<=j<len(b) and -10000<=u<=10000;v[j]=u
  assert sum(abs(int(z)) for z in v)*(1+int(max(abs(b).max(),13*abs(A).max())))<2**60
  assert min(v[ne:],default=0)>=0 and min(v@other)>=0
  weights.append(v)
 Y=np.array(weights);lower=Y@b;prices=Y@A
 fc=list(F.values());out=[];hist=collections.Counter()
 for raw in itertools.product(*choices):
  hist['raw']+=1
  k=tuple(i for c in raw for i in c);m=[M[i]for i in k]
  if any((a&b).bit_count()>2 for a,b in itertools.combinations(m,2)):continue
  hist['pair']+=1
  if any(x.count(-2)+sum(z[i]==-2 for i in k)>1 or x.count(1)+sum(z[i]==1 for i in k)>3 for x,z in fc):continue
  hist['short']+=1
  if min(lower-prices[:,k].sum(axis=1))<0:continue
  out.append(k)
 assert len(weights)==8 and hist['short']==576 and len(out)==33
 return hist,out
def main():
 allsets=[]
 for co in P['corebanks']():
  h,out=domains(co);rows={tuple(co[2][i]for i in x)for x in out};allsets.append(rows)
  print(co[0],dict(h),'prices 8 residual',len(out),flush=True)
 assert len(set.union(*allsets))==len(set.intersection(*allsets))==33
 for ms in allsets[0]:
  cnt=tuple(sum(m>>j&1 for m in ms)for j in range(6,18))
  assert max(cnt[:2])<=2 and cnt[2:]==(0,1,0,0,0,0,0,0,0,1)
 print('profile union',len(set.union(*allsets)),'common',len(set.intersection(*allsets)))
if __name__=='__main__':main()

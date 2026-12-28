import runpy,itertools
from pathlib import Path
from functools import lru_cache
G=runpy.run_path(str(Path(__file__).with_name('joint.py')));g=G['g'];Z=G['Z'];R=G['R'];ids=g['ids'];pop=g['pop']
@lru_cache(None)
def setup(k,l,sw):
 c=G['chart'](k,0);h=G['chart'](l,sw);a,b,f,seq=c;v,u,s,rseq=h
 mm=[[sum(1<<i for i,v in enumerate(se)if m>>v&1)for m in g['res']]for se in(seq,rseq)]
 ivf={m for m in mm[0]};ivh={m for m in mm[1]};opt=[]
 for m,n in itertools.product(*mm):
  if m&15!=n&15:continue
  z=m|((n>>4)<<16)
  want= -(m&1)+((m>>1)&1)+2*((m>>2)&1)-2*((m>>3)&1)
  for t in range(2,10):
   if Z[t]!=want:continue
   if (m&3) != (3 if t==2 else 1 if t in(3,4)else 2 if t in(5,6)else 0):continue
   opt.append((t,z))
 B=b+u[4:]; ms=[sum(1<<i for i,t in enumerate(B)if t==j)for j in range(10)]
 pairs=list(itertools.combinations(range(28),2)); rs=[(i,j)for i,t in enumerate(B)if t!=9 for j in range(10)]
 ret=[]
 for t,z in opt:
  cnt=[(z&v).bit_count()for v in ms]
  if t!=9 and any(w>r for w,r in zip(cnt,R[t])):continue
  if t==9 and(cnt[2]+cnt[3]+cnt[4]>2 or cnt[2]+cnt[5]+cnt[6]>2):continue
  if B.count(t)>=pop[t]:continue
  ret.append((t,z))
 return B,ms,pairs,rs,ret

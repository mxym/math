from pathlib import Path
from collections import Counter,defaultdict
from itertools import combinations
import math,json,runpy
g=runpy.run_path('rect26.py');G=g['g'];A=g['A'];Z=g['Z'];ids=g['ids']
def data(case):
 b,c,Y,T,F,x,y,j=case
 p,q=b.index(0),b.index(1);r,s=c.index(0),c.index(1)
 assert(r,s)==(y,x)
 rr,cc,lab=G['model'](b);ss,dd,lab2=G['model'](c);B1={};B2=defaultdict(list)
 for (m,t),col in zip(lab,cc):B1[(m,t)]=col
 for (m,t),col in zip(lab2,dd):B2[m].append((t,col))
 fields=[(F,8,0),(Y,13,4),(T,14-j,((14-j)**2-19*(14-j)+99)//5)]
 masks=[(sum(1<<i for i,z in enumerate(ff)if z==1),sum(1<<i for i,z in enumerate(ff)if z==-1))for ff,_,_ in fields];rz=[]
 for ff,s,budget in fields:
  if ff.count(1)>s or ff.count(-1)>s:return None
  rz.extend((s-ff.count(1),s-ff.count(-1)));rz.extend(-4*z-sum(ff[k]for k in ids(A[i]))for i,z in enumerate(ff))
 # old wrong-site neighbors, individual zero contact bounds and nonnegative common physical sum
 rs=[*rr,*ss,*rz];L=len(rs);ext=[]
 for (m,t),aa in B1.items():
  y1=(Z[t]-(m>>p&1)+(m>>q&1))//2
  for u,bb in B2[m]:
   v2=(Z[u]-(m>>r&1)+(m>>c.index(1)&1))//2
   f2=-y1-v2
   if max(abs(f2),abs(y1),abs(v2))>1:continue
   vals=[f2,y1,v2];add=[];ok=True
   for (ff,ns,budget),(fp,fn),v in zip(fields,masks,vals):
    pp=(m&fp).bit_count();nn=(m&fn).bit_count();xp=ns-fp.bit_count();xn=ns-fn.bit_count()
    if v and ((v==1 and xp<=0)or(v==-1 and xn<=0)):ok=False;break
    adj=[(d1,d1+4)if v==1 else(d1+4,d1)if v==-1 else(d1,d1)for d1 in range((budget if v else ns*2//5)+1)]
    if not any(pp<=i<=pp+xp-(v==1)and nn<=k<=nn+xn-(v==-1)for i,k in adj):ok=False;break
    add.extend([int(v==1),int(v==-1),*[v*(m>>i&1)for i in range(16)]])
   if ok:ext.append(aa+bb+add)
 return rs,ext

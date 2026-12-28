from pathlib import Path
from collections import Counter
from itertools import combinations_with_replacement,product
import json,runpy
xx=runpy.run_path('rect26tail.py');base=xx['base'];ids=xx['ids']
def supply(n,H):return xx['collect'](n,H,True)
def data(n,H,a,b):
 rr,cs,dx=supply(n,H);N=len(H);l0=len(rr);ls,F,C=base(n);ns=[13,13,11,11];P=[sum(1<<k for k,z in enumerate(f)if z==s)for f in F for s in (1,-1)];e=(a,a,b,b)
 a2=[13-P[0].bit_count(),13-P[1].bit_count()]
 assert a2==[11-P[3].bit_count(),11-P[2].bit_count()]==[4,4]
 cc=[];rs=rr+[1]*N
 # incidence x_old ~ G_unknown = full n_G(x_old) minus known part
 for g in range(4):rs.extend(-(m&P[g]).bit_count()for m in H)
 for g in range(4):rs.extend(12*int(P[g]>>v&1)+2*ns[g]for v in range(N))
 rs.extend(2*x for x in e)
 # A² of each group, all pair moments. With h_{Y+,Y-},h_{T-,T+} shared off board.
 ks=list(combinations_with_replacement(range(4),2))
 eq=(0,1,1,0)
 rs.extend(12*((P[g]&P[h]).bit_count()+(4 if eq[g]==eq[h]else 0))+2*ns[g]*ns[h]for g,h in ks)
 def choices(m,y,t,isold):
  dh=[(m&p).bit_count()for p in P];iv=[int(y==1),int(y==-1),int(t==1),int(t==-1)]
  for k,u in product(range(5-(not isold and y==1)),range(5-(not isold and y==-1))):
   dv=[dh[0]+k,dh[1]+u,dh[2]+u,dh[3]+k]
   if dv[0]-dv[1]!=-4*y or dv[2]-dv[3]!=-4*t:continue
   if any(iv[g]and dv[g]>e[g]for g in range(4)):continue
   if not y and dv[0]>5 or not t and dv[2]>4:continue
   yield dv,iv
 def make(c0,i,m,values):
  for d,v in values:
   c=c0.copy();c.extend(int(i==l)for l in range(N))
   for g in range(4):c.extend((int(m>>k&1)*v[g] if i<0 else -int(i==k)*d[g])for k in range(N))
   for g in range(4):c.extend((int(m>>k&1)+int(i==k))*d[g]for k in range(N))
   c.extend(d[g]*v[g]for g in range(4));c.extend(d[g]*d[h]+v[g]*d[h]for g,h in ks)
   assert len(c)==len(rs);cc.append(c)
 for col,(m,u,v,y,t)in zip(cs,dx):make(col,-1,m,choices(m,y,t,False))
 for i,m in enumerate(H):
  vv=list(choices(m,F[0][i],F[1][i],True))
  if not vv:return None
  make([0]*l0,i,m,vv)
 return rs,cc,l0

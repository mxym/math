import runpy
from pathlib import Path
from itertools import combinations
from functools import lru_cache
p=runpy.run_path(str(Path(__file__).with_name('actual.py')));bt=p['bits'];comb2=lambda x:combinations(x,2)
@lru_cache(None)
def init(k,id):
 u,v=p['elig'](k)[id];g,y,hi,ss,pm,c,s=p['setup'](k,u,v);return y,hi,ss,pm,[(m,ys)for (i,m),ys in zip(c,s)if i==28]
def full(k,id,G):
 y,hi,ss,pm,can=init(k,id)
 sat=[sum(1<<j for j in range(28)if j!=i and ((G[i]&G[j]).bit_count()==2-(G[i]>>j&1)))for i in range(28)]
 ins=[[sum((G[z]&S).bit_count()for z in bt(S))//2 for S in P]for P in pm]
 vk=[];ids=[]
 for m,ys in can:
  bits=list(bt(m)); 
  if any(m&sat[j]for j in bits)or any((m&G[j]).bit_count()>2-(m>>j&1)for j in range(28)):continue
  if any(yy and ins[h][int(yy<0)]+(m&pm[h][int(yy<0)]).bit_count()>hi[h] for h,yy in enumerate(ys)):continue
  vk.append((m,ys))
 rhs={};cut={}
 rhs[(0,)]=71
 for i in range(28):rhs[(1,i)]=14-G[i].bit_count()
 for i,j in comb2(range(28)):
  c=2-(G[i]>>j&1)-(G[i]&G[j]).bit_count()
  if c:rhs[2,i,j]=c
 for h,Y in enumerate(y):
  for t in range(2):
   s=pm[h][t];rhs[3,h,t]=ss[h]-s.bit_count();cut[4,h,t]=hi[h]-ins[h][t]
  for i,si in enumerate(Y):
   for t in range(2):
    if si and si!=(1-2*t):continue
    mx=hi[h] if si else 2*ss[h]//5
    cut[5,h,i,t]=mx-(G[i]&pm[h][t]).bit_count()
 rows={key:j for j,key in enumerate([*rhs,*cut])};c=[];nr=len(rows);rr=[*rhs.values(),*cut.values()]
 for m,ys in vk:
  b=list(bt(m));col={(0,):1}
  for i in b:col[1,i]=1
  for i,j in comb2(b):col[2,i,j]=1
  for h,yy in enumerate(ys):
   if yy:
    t=int(yy<0);col[3,h,t]=1;col[4,h,t]=(m&pm[h][t]).bit_count()
    for i in b:
     if y[h][i] in (0,yy):col[5,h,i,t]=1
  c.append([(rows[z],v)for z,v in col.items()if v])
 return c,rr,len(rhs),vk
if __name__=='__main__':
 import numpy as np
 from scipy.optimize import linprog
 from scipy.sparse import coo_matrix
 for l in open(Path(__file__).with_name('sample.txt')):
  t=l.split();k,id=map(int,t[1:3]);g=list(map(int,t[3:]));cols,r,ne,vk=full(k,id,g);a=[];b=[];c=[]
  for j,col in enumerate(cols):
   for i,w in col:a.append(i);b.append(j);c.append(w)
  A=coo_matrix((c,(a,b)),shape=(len(r),len(cols))).tocsc()
  v=linprog(np.zeros(len(cols)),A_eq=A[:ne],b_eq=r[:ne],A_ub=A[ne:],b_ub=r[ne:],method='highs')
  print(k,id,len(cols),v.status,flush=True)

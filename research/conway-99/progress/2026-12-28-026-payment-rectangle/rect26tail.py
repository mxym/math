import runpy,json,math
from collections import Counter,defaultdict
from itertools import combinations
from pathlib import Path
from functools import lru_cache
g=runpy.run_path('rect26_phys.py');cases=g['cases'];om=g['outm'];G=g['G'];mp=g['mp'];R=g['R'];Z=g['Z'];ids=g['ids']
glues=json.load(open('rect26glue_joint.json'))
@lru_cache(None)
def base(n):
 ia,ib,ep,M=glues[n];A,B,_,_,_,BB=g['setup'](glues[n]);u=cases[ia];v=cases[ib];b,c,Y,T,F,*_=u;bb,cc,V,W,Hf,*_=v;phi=mp if ep==1 else tuple(range(10))
 L1=b+[phi[cc[j]]for j in B];L2=c+[phi[bb[j]]for j in B]
 fields=[Y+[ep*V[j]for j in B],T+[ep*W[j]for j in B]]
 joined=[]
 for (t,w,y,z,h),mm in om(ia).items():
  if h:continue
  ll=om(ib).get((phi[w],phi[t],ep*y,ep*z,0),())
  for m in mm:
   for l in ll:
    if any((m>>i&1)!=(l>>j&1)for i,j in M):continue
    joined.append((m|sum(int(l>>k&1)<<(16+k0)for k0,k in enumerate(B)),t,w,y,z))
 return [L1,L2],fields,sorted(set(joined))
def collect(n,H,with_labels=False):
 labs,fields,C=base(n);l=len(H)
 targs=[99-l]+[14-m.bit_count()for m in H];ij=list(combinations(range(l),2));ires=[2-int(H[i]>>j&1)-(H[i]&H[j]).bit_count()for i,j in ij];assert min(ires)>=0
 targs+=ires;ro=[];n2=14-cases[glues[n][0]][-1]
 for ls in labs:
  targs+=[a-ls.count(u)for u,a in enumerate(G['pop'])]
  for i,t in enumerate(ls):
   if t==9:continue
   nm=Counter(ls[k]for k in ids(H[i]))
   for j in range(10):targs.append(R[t][j]-nm[j]);ro.append((i,j))
 foff=len(targs)
 for F,s in zip(fields,(13,n2)):
  targs.extend((s-F.count(1),s-F.count(-1)));targs.extend(-4*F[i]-sum(F[k]for k in ids(H[i]))for i in range(l))
 assert all(v>=0 for v in targs[:foff])
 nrow=len(targs);cols=[];desc=[]
 idx={v:i+1+l for i,v in enumerate(ij)}
 for m,u,v,y,z in C:
  active=list(ids(m))
  if any((H[i]&m).bit_count()>1 for i in active):continue
  cc=[0]*nrow;cc[0]=1
  for i in active:cc[i+1]=1
  for i,j in combinations(active,2):cc[idx[i,j]]=1
  off=1+l+len(ij)
  for la,r in zip(labs,(u,v)):
   cc[off+r]=1;off+=10
   if r!=9:
    hist=Counter(la[i]for i in active)
    if any(hist[t]>rr for t,rr in enumerate(R[r])):break
   for i,t in enumerate(la):
    if t==9:continue
    if m>>i&1:cc[off+r]=1
    off+=10
  else:
   assert off==foff
   if any(v>0 and not targs[i]for i,v in enumerate(cc[:foff])):continue
   for val in (y,z):
    cc[off]=int(val==1);cc[off+1]=int(val==-1);off+=2
    for i in active:cc[off+i]=val
    off+=l
   cols.append(cc);desc.append((m,u,v,y,z))
 for k,t in enumerate(targs[:foff]):
  if t>0 and not any(c[k]for c in cols):return targs,cols,k
 return targs,cols,(desc if with_labels else None)

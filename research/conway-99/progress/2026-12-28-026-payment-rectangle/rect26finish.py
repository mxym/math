from pathlib import Path
from itertools import combinations,product
from functools import lru_cache
from collections import Counter
import runpy,sys,json
d=runpy.run_path('rect26mom.py');b=d['xx'];g=b['g'];R=b['R'];P=b['G']['pop'];ids=b['ids'];base=b['base'];supply=d['supply']
def boards(n,j,o,pp):
 H=json.load(open(f'rect26H26/{n:04}.json'))[j];L,F,C=base(n);kp,kn,p,q=pp;u=p+q;h=H+[0]*8;N=len(H);NN=N+8
 for i,(m,t,w,y,z)in enumerate(u):
  h[N+i]|=m
  for k in ids(m):h[k]|=1<<(N+i)
 fl=[F[0]+[c[3]for c in u],F[1]+[c[4]for c in u]];lab=[L[0]+[c[1]for c in u],L[1]+[c[2]for c in u]]
 def ok(H):
  for i,m in enumerate(H):
   if m.bit_count()>14:return False
   for j in range(i):
    if (m&H[j]).bit_count()>2-(m>>j&1):return False
   for ls in lab:
    t=ls[i];ct=Counter(ls[j]for j in ids(m))
    if t!=9 and any(n>R[t][r]for r,n in ct.items()):return False
    if t==9 and (ct[2]+ct[3]+ct[4]>2 or ct[2]+ct[5]+ct[6]>2):return False
  return True
 if not ok(h):return
 pairs=list(combinations(range(4),2));printme=False
 for aa,bb in product(combinations(pairs,kp),combinations(pairs,kn)):
  hh=h.copy()
  for off,ls in ((N,aa),(N+4,bb)):
   for i,j1 in ls:hh[off+i]|=1<<(off+j1);hh[off+j1]|=1<<(off+i)
  if not ok(hh):continue
  need=[-4*fl[0][i]-sum(fl[0][k]for k in ids(hh[i]))for i in range(N,NN)]
  rr=[-z for z in need[:4]];cc=need[4:]
  if any(not 0<=v<=4 for v in rr+cc)or sum(rr)!=sum(cc):continue
  for tab in product(*(combinations(range(4),v)for v in rr)):
   if any(sum(k in t for t in tab)!=cc[k]for k in range(4)):continue
   H1=hh.copy()
   for i,row in enumerate(tab):
    for k in row:H1[N+i]|=1<<(N+4+k);H1[N+4+k]|=1<<(N+i)
   if not ok(H1):continue
   if any(sum(f[k]for k in ids(m))!=-4*f[i]for f in fl for i,m in enumerate(H1)):continue
   yield (H1,lab,fl)
def common(n,j,H,lab,fl):
 old=json.load(open(f'rect26H26/{n:04}.json'))[j];_,_,desc=supply(n,old);N=len(old);nn=len(H);pr=list(combinations(range(nn),2))
 G=b['G']; masks=[sum(1<<i for i,t in enumerate(f)if t==s)for f in fl for s in (1,-1)]
 target=[99-nn]+[14-h.bit_count()for h in H]+[2-(H[i]>>j&1)-(H[i]&H[j]).bit_count()for i,j in pr]
 for ls in lab:
  target +=[P[t]-ls.count(t)for t in range(10)]
  for i,t in enumerate(ls):
   if t==9:continue
   ct=Counter(ls[k]for k in ids(H[i]));target +=[R[t][s]-ct[s]for s in range(10)]
 assert min(target)>=0
 res=[0]*len(target);fo=1+nn+len(pr)
 rid={u:1+nn+i for i,u in enumerate(pr)};C=[];cc1={}
 # Precompute the zero-right-hand-side forbidden role masks and physical pair constraints.
 nz=[sum(1<<j for j in range(nn)if i!=j and (H[i]&H[j]).bit_count()==2-(H[i]>>j&1))for i in range(nn)]
 for oldm,t,v,y,z in desc:
  if y or z:continue
  for sm in range(256):
   mask=oldm|(sm<<N)
   if (mask&masks[0]).bit_count()!=(mask&masks[1]).bit_count()or(mask&masks[2]).bit_count()!=(mask&masks[3]).bit_count():continue
   if (mask&masks[0]).bit_count()>5 or(mask&masks[2]).bit_count()>4:continue
   pts=list(ids(mask))
   if any((H[i]&mask).bit_count()>1 or nz[i]&mask for i in pts):continue
   vals=[0,*(i+1 for i in pts),*(rid[i,j]for i,j in combinations(pts,2))];off=fo
   for ls,r in zip(lab,(t,v)):
    ct=Counter(ls[i]for i in pts)
    if r!=9 and any(n>R[r][s]for s,n in ct.items()):break
    if r==9 and(ct[2]+ct[3]+ct[4]>2 or ct[2]+ct[5]+ct[6]>2):break
    vals.append(off+r);off+=10
    for i,rr in enumerate(ls):
     if rr==9:continue
     if mask>>i&1: vals.append(off+r)
     off+=10
   else:
    if any(target[k]==0 for k in vals):continue
    C.append(vals)
    for k in vals:res[k]+=1
 return target,C,next((i for i,t in enumerate(target)if t and not res[i]),None)
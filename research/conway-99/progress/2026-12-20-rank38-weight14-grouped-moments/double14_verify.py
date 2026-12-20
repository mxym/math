"""Verifier for 21-vertex partial completions with balanced seven-vertex islands. Standard library only. Rows and limits have integer coefficients."""
from itertools import combinations
from pathlib import Path
import json,sys
from double14 import core
def check(inp,cert):
 i=cert['i'];p=inp[i][:7];adj=inp[i][7:14];ep=[(j,k)for j,k in combinations(range(7),2)if adj[j]>>k&1]
 g=core(p,ep);n0=21
 old=lambda i,j: (g[i]>>j)&1
 G=[[14-g[j].bit_count()if j==k else 2-old(j,k)-(g[j]&g[k]).bit_count()for k in range(21)]for j in range(21)]
 cps=[(j,k)for j in range(7)for k in range(7,14)if G[j][k]>0]
 cm=[1<<j|1<<k for j,k in cps]+[0];C=[mask&16383 for mask in g[14:]]+cm;nums=[1]*7+[G[j][k]for j,k in cps]+[17];sz=len(C);C0=cm[-1];zid=sz-1
 Y=[];upp=[]
 for j,m in enumerate(cm):
  for r in range(128):
   t=m|r<<14;nz=tuple(k for k in range(21)if t>>k&1)
   if any(((t&g[k]).bit_count()+(t>>k&1))>2 for k in range(21)):continue
   if any(G[a][b]==0 for a in nz for b in nz):continue
   if m and 2*r.bit_count()+(m&129).bit_count()>10:continue
   Y.append((j,r,t))
   upp.append((1 if r.bit_count()>=3 else 17)if not m else 1 if r else 2)
 E=[];bounds=[];which={}
 for i0 in range(sz):
  for j in range(i0,sz):
   if i0==j:v=nums[i0]*(nums[i0]-1)//2 if C[i0].bit_count()<2 else 0
   else:
    v=0 if (C[i0]&C[j]).bit_count()>=2 else nums[i0]*nums[j]
    if 7<=i0<zid and nums[i0]==2:v=min(v,nums[j])
    if 7<=j<zid and nums[j]==2:v=min(v,nums[i0])
   lo=0
   if j<7:lo=v=int((i0,j)in ep)
   if v:which[i0,j]=len(E);E.append((i0,j));bounds.append((lo,v))
 n=len(E);bounds.extend((0,v)for v in upp)
 def e(i,j):
  k=which.get((i,j)if i<=j else (j,i));return []if k is None else [(k,1+(i==j))]
 v=dict(cert['v']);w=dict(cert['w']);acc=[0]*len(bounds);L=0;ix=iy=0
 def add(a,co,b,eq=True):
  nonlocal ix,iy,L
  if eq:t=v.get(ix,0);ix+=1
  else:t=w.get(iy,0);iy+=1
  if t:
   L+=t*b
   for k,c in co:acc[k]+=t*c
 for i0 in range(sz):
  for k in range(15):
   req=14-C[i0].bit_count()if k==14 else 2-(C[i0]>>k&1)-(C[i0]&g[k]).bit_count()
   add(None,(z for j in range(sz)if k==14 or C[j]>>k&1 for z in e(i0,j)),nums[i0]*req)
  if i0>=7:
   req=0 if i0==zid else (2+(C[i0]&129).bit_count())*nums[i0]
   add(None,e(i0,zid)+[(k,-b)for d in range(7)for k,b in e(i0,d)],req)
 for d in range(7):
  for j in range(7,sz):
   add(None,e(d,j)+[(n+a,-1)for a,(c,r,t)in enumerate(Y)if c==j-7 and r>>d&1],0)
 for i0,j in combinations(range(sz),2):
  if (C[i0]&C[j]).bit_count()!=2:continue
  for k in range(sz):
   def cx(x):return max(1,nums[x]-1) if x==k else 1 if 7<=x<zid and nums[x]==2 else nums[x]
   a,b=cx(i0),cx(j)
   co=[(r,v*b)for r,v in e(i0,k)]+[(r,v*a)for r,v in e(j,k)]
   if co:add(None,co,nums[k]*a*b,False)
 def yy(pred):return ((n+i,1) for i,(j,r,t)in enumerate(Y)if pred(j,r,t))
 add(None,yy(lambda j,r,t:1),78)
 for b in range(21):add(None,yy(lambda j,r,t:t>>b&1),G[b][b])
 for b,c in combinations(range(21),2):
  if G[b][c]:add(None,yy(lambda j,r,t:(t>>b)&(t>>c)&1),G[b][c])
 for d in range(7):add(None,yy(lambda j,r,t:j+7==zid and r>>d&1),4+adj[d].bit_count())
 for j,(b,c)in enumerate(cps):
  if G[b][c]==2:
   for d in range(7):add(None,yy(lambda x,r,t:x==j and r>>d&1),1,False)
 assert all(0<=k<ix for k in v) and all(0<=k<iy and a>=0 for k,a in w.items())
 margin=sum(min(lo*a,hi*a)for (lo,hi),a in zip(bounds,acc))-L
 assert margin==cert['margin'] and margin>0,(cert['i'],cert['margin'],margin)
 return margin
if __name__=='__main__':
 inp=[list(map(int,l.split()))for l in Path('double14-accepted.tsv').read_text().splitlines()]
 if len(sys.argv)>1: ps=list(map(Path,sys.argv[1:]))
 else:ps=sorted(Path('double14gc').glob('cert-*.json'))
 for f in ps:
  c=json.loads(f.read_text()); print(c['i'],check(inp,c))

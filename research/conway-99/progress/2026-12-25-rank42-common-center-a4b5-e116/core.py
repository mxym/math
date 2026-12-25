from domain import *
from itertools import permutations,combinations,combinations_with_replacement
from collections import defaultdict
from pathlib import Path
import json,gzip,base64,hashlib
s0=[1]*9+[7,7,6,6,1,14,49];col=[0]*4+[1]*5+list(range(2,9));sub=range(13);KK=list(combinations_with_replacement(sub,2));bare=defaultdict(list)
for m in product(range(2),repeat=9):bare[sum(m[:4]),sum(m[4:])].append(m)
# Match the order of 0..511 in the exhaustive comparison only for transparent output ordering.
for x in bare.values():x.sort(key=lambda v:sum(a<<j for j,a in enumerate(v)))
def model(z,par,allow,pair):
 se,prof=profiles();DICT={(k,*m):i for i,(k,m)in enumerate(zip(se,prof))}
 cs,aq,aw,bq,bw=par[:5],*par[5:];E=[[0]*16 for j in s0];coE=makeE(z)
 for i in range(9,16):E[i][9:]=coE[i-7][2:]
 for j,c in enumerate(cs):
  for i in range(4):E[i][j+4]=E[j+4][i]=c>>i&1
 ids=[];S=[];V=[]
 for i in range(9):
  d=sum(E[i][:9]);m=[0]*9
  if i<4:a=int(i==aq);b=aw>>i&1;m=[0,d,a,b,4+a-d,4+b-d,0,2,0]
  else:a=int(i-4==bq);b=int(i-4==bw);m=[d,0,4+a-d,4+b-d,a,b,0,2,0]
  m[-1]=14-sum(m);p=DICT.get((col[i],*m),-1)
  if p<0 or not allow[p]:return None
  for j in range(9,16):E[i][j]=E[j][i]=m[j-7]
  ids.append(p);S.append(i);V.append(tuple(E[i]))
 assert all(sum(r)==14*n for r,n in zip(E,s0));cn={(i,j):sum(E[i][k]*E[j][k]for k in range(9))for i in range(9)for j in range(i)}
 for r,(k,m)in enumerate(zip(se,prof)):
  if k<2 or not allow[r]:continue
  sk=k+7
  if any(x>y for x,y in zip(m[2:],E[sk][9:])):continue
  for cm in bare[m[0],m[1]]:
   if any(cm[i] and not E[sk][i]for i in range(9)):continue
   if any(cm[i]and cm[j]and E[i][j]+v>=2 for (i,j),v in cn.items()):continue
   if any(not(pair[r][ids[i]]>>cm[i]&1)or sum(cm[j]*E[i][j]for j in range(9))+sum(max(0,m[j-7]+E[i][j]-s0[j])for j in range(9,16))+cm[i]>2 for i in range(9)):continue
   S.append(sk);V.append((*cm,*m[2:]))
 return E,S,V
def dual(E,S,V,d):
 # Match the nonzero equation rows exactly. Pair columns are sparse for small true neighborhoods.
 rhs=[];coef=[];j=0
 for k,n in enumerate(s0):
  rhs.append(n);coef.append([1 if s==k else 0 for s in S])
  for i in sub:rhs.append(E[k][i]);coef.append([v[i] if s==k else 0 for s,v in zip(S,V)])
 for i,j in KK:rhs.append(12*s0[i]*(i==j)-E[i][j]+2*s0[i]*s0[j]);coef.append([v[i]*v[j]for v in V])
 use=[k for k,v in enumerate(rhs)if v or any(coef[k])];assert len(use)==len(d);obj=sum(rhs[k]*c for k,c in zip(use,d));L=[0]*len(S)
 for k,c in zip(use,d):
  if c:L=[a+c*b for a,b in zip(L,coef[k])]
 assert obj<99*min(0,min(L))
def verify(z,flags,pp,cert,out):
 R=[];seen=set();H={k:0 for k in ('site','dual','retain')};raw=base64.b64decode(Path(str(cert)+'.b64').read_bytes());assert hashlib.sha256(raw).hexdigest()=='ad4660dfe2bd6fef4da6be0db68e525aff91f1843949b6509ffc803fc40815fe';table=dict(json.loads(gzip.decompress(raw)))
 for l in Path('core116-boards.txt').read_text().splitlines():
  *cs,aq,aw,bq,bw=map(int,l.split());key=min(tuple([int(j==aq)+2*(aw>>j&1)for j in p]+sorted(16*(int(i==bq)+2*int(i==bw))+sum((c>>k&1)<<j for j,k in enumerate(p))for i,c in enumerate(cs)))for p in permutations(range(4)))
  if key not in seen:seen.add(key);R.append([*cs,aq,aw,bq,bw])
 assert len(R)==649 and set(table)==set(range(len(R)));n=len(profiles()[0]);ms=[pp[i*n:(i+1)*n]for i in range(n)]
 with open(out,'w')as f:
  print(101,file=f)
  for i,r in enumerate(R):
   m=model(z,r,flags,ms);v=table[i]
   if m is None:assert v=='site';H['site']+=1;continue
   E,S,V=m
   if v=='feasible':
    H['retain']+=1;print(i,*r,len(S),file=f)
    for sk,p in zip(S,V):print(sk,*p,file=f)
   else:dual(E,S,V,v);H['dual']+=1
 assert H=={'site':71,'dual':477,'retain':101};return H

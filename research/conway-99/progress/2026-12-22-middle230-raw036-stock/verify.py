'''Exact moment certificates; Python standard library only.'''

import itertools
from functools import lru_cache
def build(s,a):
 neg=[10+a,8-a,8-a,a]
 sizes=[55+s,22-s,22-s,s]
 types=[];Ns=[]
 for ma,k in itertools.product(range(4),(-1,0,1)):
  n=neg[ma] if k==-1 else (4 if ma==0 else 0)if k==1 else sizes[ma]-neg[ma]-(4 if not ma else 0)
  if n>0:types.append((ma,k));Ns.append(n)
 h=len(Ns);tri=lambda i,j,root:not(types[i][0]&types[j][0]) and not(types[i][1]==types[j][1]==1) and not(types[i][1]==types[j][1]==types[root][1]==-1)
 out=[]
 Eids=[(i,j)for i in range(h)for j in range(i+1,h)];Sf=[(i,j)for i in range(h)for j in range(i,h)]
 for i,(ma,sg)in enumerate(types):
  allowed=[j for j,(mb,tg)in enumerate(types)if not ma&mb and (sg!=1 or tg!=1)]
  d0=[(1,int(bool(types[j][0]&1)),int(bool(types[j][0]&2)),-types[j][1])for j in allowed]
  goal=(14,0 if ma&1 else 4,0 if ma&2 else 4,4+4*sg)
  @lru_cache(None)
  def pairs(ct):
   if not any(ct):return True
   j=next(ii for ii,t in enumerate(ct)if t)
   for k in range(j,len(ct)):
    if ct[k]>(k==j)and tri(allowed[j],allowed[k],i):
     ar=list(ct);ar[j]-=1;ar[k]-=1
     if pairs(tuple(ar)):return True
   return False
  def gen(k,go,ws):
   if k==len(allowed):
    if any(go) or not pairs(tuple(ws)):return
    prof=[0]*h
    for j,jj in enumerate(allowed):prof[jj]=ws[j]
    col=[int(i==j)for j in range(h)]
    col.extend((prof[l]if i==j else -prof[j]if i==l else 0)for j,l in Eids)
    col.extend((2*prof[j]*prof[l]+(prof[l]if i==j else prof[j]if i==l else 0)if j!=l else prof[j]*(prof[j]-1)+prof[j]*(i==j) for j,l in Sf))
    out.append((i,prof,col));return
   d,co1,co2,b=d0[k];j=allowed[k]
   mx=min(Ns[j]-(j==i),go[0],go[1]if co1 else 14,go[2]if co2 else 14)
   for ell in range(mx+1):
    nxt=tuple(x-ell*y for x,y in zip(go,d0[k]))
    if nxt[0]<max(nxt[1:3]) or abs(nxt[3])>nxt[0]:continue
    gen(k+1,nxt,ws+[ell])
  gen(0,goal,[])
 bb=Ns+[0]*len(Eids)+[4*Ns[j]*Ns[l]if j!=l else 2*Ns[j]*(Ns[j]-1)for j,l in Sf]
 return types,out,bb

from pathlib import Path
import json
assert 36+36-2*(14+7)==30 and 36+50-2*28==30
assert 36+36-2*28==16 and 36+81-2*42==33
assert 36+36-2*14==44
data=json.loads(Path(__file__).with_name('pairs.json').read_text())
for k,(rhs,mn,ct,w) in data.items():
 a=int(k); ty,S,b=build(8,a)
 assert len(S)==ct and len(w)==len(b)
 dot=lambda u,v:sum(x*y for x,y in zip(u,v))
 assert dot(w,b)==rhs<0
 assert min(dot(w,r)for _,_,r in S)==mn>=0
 print(f'a={a}: {ct} physical profile columns, min {mn}, RHS {rhs}')


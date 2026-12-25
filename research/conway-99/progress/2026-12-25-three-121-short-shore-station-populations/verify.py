from fields import *
from edge import domains,ends,matrix
from terminal13 import strata,model
import json
from pathlib import Path
def check(B,C,p):
 z=dict(p);assert len(p)==len(z)
 assert all(0<=i<len(B)and type(t)is int for i,t in z.items())
 assert sum(B[i]*t for i,t in p)<0
 assert all(sum(z.get(i,0)*t for i,t in c.items())>=0 for c in C)
def main():
 D=domains();price=json.loads(Path('prices.json').read_text());Done=set();K=Counter();L={};total=0
 def one(i,j,B,C,m):
  nonlocal total
  tag=str(i)+':'+str(j);p=price[tag];Done.add(tag)
  if p is None:return False
  if m is not None:assert p==['empty',m];K['no row']+=1
  else:check(B,C,p);K['price']+=1;total+=len(C)
  return True
 for i,(R,M) in enumerate(D):
  B,C,m,E=base((R,M))
  if one(i,-1,B,C,m):continue
  L[i]=[]
  for j,v in enumerate(ends(M)):
   B,C,m,E=matrix(M,v)
   if not one(i,j,B,C,m):L[i].append(j)
 assert len(D)==99 and set(L)=={7,13,20,21,50,55}and Done==set(price)
 L={k:v for k,v in L.items()if v}
 assert L=={7:[0],13:[0,1],21:[0,1,2,3],50:[0,1]}
 assert all(D[i][1][7]==8 and D[i][0].count(10)>=2 for i in L)
 print('PASS: 99 station populations -> 6; 21 marked roots -> 9 on 4 populations;',dict(K),'and',total,'exact column checks.',flush=True)
 H=strata();t=json.loads(Path('r13-prices.json').read_text());assert len(H)==len(t)
 nn=0
 for d,p in zip(H,t):
  B,C,_=model(d);check(B,C,p);nn+=len(C)
 print('PASS: rank38 seven-family terminal also excludes (10,10,13) in',len(H),'height layers and',nn,'columns including inequality slack.',flush=True)
if __name__=='__main__':main()

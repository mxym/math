#!/usr/bin/env python3
from pathlib import Path
import collections,json,sys,importlib.util
from itertools import combinations
from subprocess import run
from tempfile import TemporaryDirectory
P=Path(__file__).resolve().parent
def load(path):
 s=importlib.util.spec_from_file_location("front",path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def pricecheck(G,p):
 n=len(G);p=dict(p);pairs=list(combinations(range(n),2));trip=list(combinations(range(n),3));k0=n+len(pairs)
 assert all(0<=i<k0+len(trip) and isinstance(w,int) and (i<k0 or w>=0)for i,w in p.items())
 T=[14]*n+[2*abs(G[i][j])for i,j in pairs]+[1]*len(trip)
 target=sum(w*T[i]for i,w in p.items());assert target<0;cnt=0
 for k in range(1,5):
  for X in combinations(range(n),k):
   if any(G[i][j]*G[j][l]*G[l][i]<0 for i,j,l in combinations(X,3)):continue
   if sum(abs(G[i][j])==2 for i,j in combinations(X,2))>[0,0,1,2,1][k]:continue
   vals=[i in X for i in range(n)]+[i in X and j in X for i,j in pairs]+[i in X and j in X and l in X for i,j,l in trip]
   assert sum(w*vals[i]for i,w in p.items())>=0;cnt+=1
 return cnt,len(p),target
ANCHORS=[(0,0,15710,6880),(1,0,7136,3028),(3,0,1082,420),(11,0,7136,3234),(12,0,1082,344),(13,0,0,0),(13,3,785,440),(63,0,15710,7380)]
LEFT={'DDBDBDDBDDDBDDADDABBDDDBABDDDADDBDDDDBABDBDEDDBBADBEDDDDBBBBBBBBDDEADDEDBBBDDE': (12, 106), 'DDADABDDBBDDBBDDDBBDDDDBBABBDDBBBABDDDBBBBADDEADDBBBDDDEBABDDDDDDDEBBADDDDDDDB': (0, 2646)}
def main(path):
 F=load(path/'verify.py');prices=json.loads((P/'station-prices.json').read_text());assert len(prices)==12 and len(LEFT)==2 and not(set(prices)&set(LEFT))
 with TemporaryDirectory()as tmp:
  D=Path(tmp)
  for cpp in ('pool',):run(['g++','-O3','-std=c++17',str(P/(cpp+'.cpp')),'-o',str(D/cpp)],check=True)
  got=[];seen={};types=collections.Counter();weights=0
  for b,l,M in F.orbs(5):
   weights+=l
   for m,lab,rows,root in F.boards(M,13):
    inp=f'13 5 {m}\n'+lab+'\n'+'\n'.join(rows)+'\n'
    out=run([str(D/'pool')],input=inp,text=True,capture_output=True,check=True).stdout.splitlines()
    nodes,found,leaves,bad=map(int,out.pop().split());assert not found and len(out)==leaves-bad
    for s,count in collections.Counter(out).items():
     if s not in seen:seen[s]=F.canon(s)
     types[seen[s]]+=count
    got.append((b,sum(root),leaves,len(out)));print(b,root,nodes,leaves,len(out),flush=True)
  assert got==ANCHORS and weights==64 and sum(types.values())==21726 and set(types)==set(prices)|set(LEFT)
  t=c=0
  for s,p in prices.items():
   l,n,g=pricecheck(F.decode(s),p);print("price",types[s],l,n,g,flush=True);t+=n;c+=l
  for s,(root,nodes)in LEFT.items():
   ok,used=load(P/'chart.py').solve(F.decode(s),root);assert not ok and used==nodes,(root,ok,used)
   print("chart",types[s],root,used,flush=True)
  print('PASS',sum(x[2]for x in got),sum(types.values()),len(types),c,t,flush=True)
if __name__=='__main__':
 main(Path(sys.argv[1])if len(sys.argv)>1 else P.parent/'2027-01-01-fano-no-one-family-thirteen')

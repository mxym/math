from pathlib import Path
import json,sys,importlib.util,collections,numpy as np
p=Path(__file__).resolve().parent;sys.path.insert(0,str(p));from coresI import sectors;from gram import gram
pole,chart,opp=[Path(x).resolve()for x in sys.argv[1:4]];row=Path(sys.argv[4]).resolve()if len(sys.argv)>4 else None;sys.path.insert(0,str(opp));import cores
cores.init(pole,chart,row)
cases={(i,j):(a,b,s)for i,j,a,b,s in json.loads((p/'witness.json').read_text())};seen=set();marg=[]
n123={2555:(23,13,3),2677:(23,13,3),2687:(23,13,3),2938:(23,13,3),2951:(23,13,3),2953:(18,12,5)}
for i,want in n123.items():
 tab=list(sectors(i,cores.core(i)));hist=collections.Counter(getattr(e[0],'item',lambda:e[0])()for e in tab)
 assert tuple(hist[k]for k in (4,5,6))==want;elim=collections.Counter()
 for j,x in enumerate(tab):
  if (i,j)not in cases:continue
  a,b,s=cases[i,j];assert len(a)==len(set(a))==len(b)and all(0<=r<31 for r in a)and all(isinstance(v,int)for v in b);g=gram(x)
  cost=sum(b[u]*b[v]*int(g[l,z])for u,l in enumerate(a)for v,z in enumerate(a));assert cost==s<0
  seen.add((i,j));elim[x[0]]+=1;marg.append(-s)
 print(i,tuple(hist[k]for k in (4,5,6)),tuple(elim[k]for k in (4,5,6)),flush=True)
 if i==2953:assert elim[6]==hist[6]==5
assert seen==set(cases)and len(cases)==17
print('PASS',sum(map(sum,n123.values())),'necessary diagrams,',len(cases),'excluded by negative integral squared lengths, least absolute gap',min(marg))

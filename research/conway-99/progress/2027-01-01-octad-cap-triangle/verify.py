"""Complete integral replay of k=1,E=7. Zhang, Yongxian."""
from pathlib import Path
import itertools,json,runpy,hashlib
from collections import Counter
P=Path(__file__).resolve().parent
base=runpy.run_path(str(P/'base.py'))
bits=base['bits']; pop=int.bit_count
def domains(g,e,A,B,X,Y):
 old=(1<<16)-1;Q=[0]+[1<<a|1<<b for a,b in itertools.combinations(bits(X|Y),2)]
 return {r:[r|s for s in Q if (s&old)==(r&(X|Y)&old) and pop(s&Y)-pop(s&X)==pop(r&B)-pop(r&A)
          and all(pop((r|s)&h)+((r|s)>>i&1)<=2 for i,h in enumerate(g))]for r in e}
def system(g,e,D):
 keys=sorted(e);n=len(keys);pairs=[(i,j)for i in range(16,len(g))for j in range(i+1)]
 b=[e[r]for r in keys]+[14-pop(g[i]) if i==j else 2-(g[i]>>j&1)-pop(g[i]&g[j]) for i,j in pairs]
 masks=[1<<a|1<<b for a,b in pairs]
 T=[[j]+[n+i for i,v in enumerate(masks)if v&m==v]for j,r in enumerate(keys)for m in D[r]]
 return b,T
def put(g,e,D,m):
 n=len(g);r=m&65535
 assert e[r]>0 and m in D[r]
 h=[z|((m>>j&1)<<n) for j,z in enumerate(g)]+[m]
 ee=dict(e);ee[r]-=1
 if not ee[r]:del ee[r]
 V={}
 for r in ee:
  vs=[]
  for v in D[r]:
   a=pop(m&v)
   if a<=2:vs.append(v)
   if a<=1 and all(pop(v&g[i])+(v>>i&1)<2 for i in bits(m)):vs.append(v|1<<n)
  V[r]=vs
 return h,ee,V
def price(z,b,T):
 q=dict(z);assert len(q)==len(z) and all(type(j)==int and 0<=j<len(b)and type(w)==int for j,w in z)
 assert all(sum(q.get(j,0)for j in c)>=0 for c in T)
 gap=-sum(b[j]*v for j,v in q.items());assert gap>=1
 return gap
def tree(z,g,e,D,cnt,depth):
 cnt['nodes']+=1;cnt['depth']=max(depth,cnt['depth'])
 if 'z'in z:
  a=z['z']
  if a==['minus']:assert min(system(g,e,D)[0])<0;cnt['minus']+=1
  elif a and a[0]=='empty':assert int(a[1])in e and not D[int(a[1])];cnt['empty']+=1
  else:
   b,T=system(g,e,D);price(a,b,T);cnt['leaves']+=1;cnt['cols']+=len(T)
  return
 r=z['r'];assert r in e
 kids={int(k):v for k,v in z['m'].items()};assert set(kids)==set(D[r]) and len(D[r])==len(kids)
 for m,kid in kids.items():tree(kid,*put(g,e,D,m),cnt,depth+1)
if __name__=='__main__':
 prices=json.loads((P/'prices.json').read_text());trees=json.loads((P/'trees.json').read_text())
 seen=set();frames=Counter();counts=Counter();olds=Counter();rootcol=0;deep=0
 for line in base['generated']():
  ij,D0=base['lift'](line);olds[ij]+=1
  for g,e,A,B,X,Y in base['frames'](D0,1,7):
   assert len(g)==23 and sum(e.values())==76
   assert all(not (z>>i&1) and all(z>>j&1==g[j]>>i&1 for j in range(i))for i,z in enumerate(g))
   h=base['ident'](g,e,A,B,X,Y);frames[ij]+=1
   if h in prices:
    b,T=base['system'](g,e,A,B,X,Y);price(prices[h],b,T);rootcol+=len(T)
   else:
    deep+=1
    if h not in seen:tree(trees[h],g,e,domains(g,e,A,B,X,Y),counts,0)
   seen.add(h)
 assert len(olds)==10 and sum(olds.values())==732
 assert frames=={(0,0):52,(0,3):208,(1,1):52,(1,3):208}
 assert len(trees)==20 and len(prices)==160 and len(seen)==180 and seen==set(trees)|set(prices)
 assert deep==60 and rootcol==161556 and counts==dict(nodes=138,depth=7,leaves=50,cols=62567,minus=20)
 print('PASS 732 charts; 520 actual labeled candidates, 160 direct prices/161556 columns; 20 exterior trees',dict(counts),flush=True)


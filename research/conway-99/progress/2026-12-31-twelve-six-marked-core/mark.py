"""Retain both orientations' exact original square labels on the ten-core."""
import sys,itertools,json,collections,importlib.util,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
from mixed import *
def pins(path,rows):
 sp=importlib.util.spec_from_file_location('gen',Path(path)/'verify.py');p=importlib.util.module_from_spec(sp);sp.loader.exec_module(p)
 assert hashlib.sha256(Path(rows).read_bytes()).hexdigest()=='4589ceb09d75a34dcd1a1bddad58ff93fb43be301d3d4187cb03603f745cca79'
 src={i for i,r in map(json.loads,Path(rows).read_text().splitlines())if r.startswith('LIVE ')}
 res={}
 for i,pr in enumerate(p.gen(6)):
  if i not in src:continue
  z=Counter()
  for s,n in p.board(*pr).items():
   l=s[0]+s[2];r=s[1]+s[3];t=l-r+s[4]+s[6]-s[5]-s[7];z[tuple(s[:4]),l-t,r+t]+=n
  res[i]=tuple(sorted(z.items()))
 return res
def marks(K,spec,pop):
 for side in (0,1):
  L=31<<(side*5);R=1023^L;Hs=(side+1,2-side)
  for a,c in itertools.permutations([i for i in range(10)if L>>i&1],2):
   pair=1<<a|1<<c;o=K[a]&K[c]; Z=[r for r in range(10)if o>>r&1]
   if len(Z)!=2:continue
   Hroot=L^pair;Jroot=R^o
   for b,d in itertools.permutations(Z):
    s=(a,b,c,d);rec=Counter()
    for (m,h,j),n in pop.items():
     vals=(0,h,j);co=tuple(-((m>>k)&1)for k in s);ex=vals[Hs[0]]+int.bit_count(m&Hroot);ey=vals[Hs[1]]+int.bit_count(m&Jroot);rec[co,ex,ey]+=n
    for i in range(10):
     m=K[i];co=tuple(3 if i==k else -((m>>k)&1)for k in s)
     h=1 if L>>i&1 else 2-int.bit_count(m);j=1 if R>>i&1 else 2-int.bit_count(m)
     ex=h-3*((Hroot>>i)&1)+int.bit_count(m&Hroot);ey=j-3*((Jroot>>i)&1)+int.bit_count(m&Jroot)
     rec[co,ex,ey]+=1
    yield s,tuple(sorted(rec.items()))
def run(pole,rows):
 M=pins(pole,rows);C=defaultdict(list)
 for i,sig in M.items():C[sig].append(i)
 suite=[]
 cub=((0,1,-1),(0,-1,1));p,O=hist(Kc,cub);suite.append((2,Kc,cub,p,O))
 for k,K,sp,p,O in candidates():
  if k==0:
   y=sp[1][0]
   if int.bit_count(y&31)!=1 or int.bit_count(y>>5)!=2 or any(int.bit_count(y&K[j])+(y>>j&1)>2 for j in range(10)):continue
  suite.append((k,K,sp,p,O))
 by=defaultdict(Counter);hits=Counter()
 for k,K,sp,p,O in suite:
  for s,sg in marks(K,sp,p):
   inds=C.get(sg,[]);hits[k]+=bool(inds)
   for i in inds:by[i][k]+=1
 for i,x in sorted(by.items()):print(i,sorted(x.items()))
 print('TOTAL',len(M),len(suite),hits,sorted((k,sum(k in x for x in by.values()))for k in (0,1,2)),flush=True)
 return by
if __name__=='__main__':run(*sys.argv[1:])

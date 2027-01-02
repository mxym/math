"""Strictly improve the equal-Hoffman bound for all two-pin partner sums of length at least five."""
from itertools import combinations,product,permutations
from pathlib import Path
from collections import Counter,defaultdict
from tempfile import TemporaryDirectory
import argparse,hashlib,subprocess,sys,importlib.util
p=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--source',type=Path,default=p.parent/'2027-01-02-orthogonal-fano-ordinary-two');ap.add_argument('--atlas',type=Path,default=p.parent/'2027-01-02-mixed-path-four-one-orbit')
args=ap.parse_args();src=args.source.resolve();sys.argv=[sys.argv[0],'--atlas',str(args.atlas.resolve())]
for f,key in [('verify.py','5b133f593fedf951c651a8a906432e7b19371e9a54afc2c6a43e4d0f40e0ba41'),('enumerate.cpp','e612958b5ab829deb3fd644b074e343a8cbb53d1f7e56723a130a462892b4671')]:
 assert hashlib.sha256((src/f).read_bytes()).hexdigest()==key
spec=importlib.util.spec_from_file_location('upstream',src/'verify.py');o=importlib.util.module_from_spec(spec);spec.loader.exec_module(o)
def pack(row):
 x,y,hp,hm,w,ap,bp,am,bm=row
 return (x,y,hp,hm)+tuple((ap>>i&1)+(bp>>i&1)-(am>>i&1)-(bm>>i&1)for i in range(64))
def ct(a,b):
 return tuple(int(a==x and b==y)for x,y in ((1,1),(1,-1),(-1,1),(-1,-1)))
def options(cap,f,g):
 opts={(0,0,0,0)}
 for i,c in enumerate(cap):
  if not c:continue
  def loc(r):
   u,v,t,w=r[5:];p=(u>>i&1)+(v>>i&1);m=(t>>i&1)+(w>>i&1);return [1]*p+[-1]*m+[0]*(c-p-m)
  a=loc(f);b=loc(g)
  cases={tuple(map(sum,zip(*(ct(x,y)for x,y in zip(a,q)))))for q in permutations(b)}
  opts={tuple(x+y for x,y in zip(z,v))for z in opts for v in cases}
 known=[0]*4
 known[0]=(f[0]==g[0])+(f[1]==g[1])
 for z in range(4):known[z]+=(f[2+(z//2)]&g[2+(z%2)]).bit_count()
 # Allow independent blind matches up to both cell populations.
 def blind(r):return [3+r[2].bit_count(),r[3].bit_count()-3]
 a,b=blind(f),blind(g);upper=[min(i,j)for i in a for j in b]
 opts={tuple(x+y+w for x,y,w in zip(z,known,t)) for z in opts for t in product(*(range(q+1) for q in upper))}
 types={(1,1,1,1):0,(1,0,0,0):1,(0,0,0,1):1,(0,1,0,0):-1,(0,0,1,0):-1,(1,0,0,1):2,(0,1,1,0):-2,(2,0,0,2):4,(0,2,2,0):-4}
 return sorted({types[z] for z in opts if z in types})

def run():
 D,H=o.D,o.H;groups,_=o.named()
 assert len(o.reps)==243 and sum(len(groups[h])for h in o.reps)==6400
 with TemporaryDirectory()as w:
  for k in (6,7,8):
   exe=Path(w)/str(k);subprocess.run(['g++','-O2','-std=c++17',f'-DPARTNERS={k}',str(p/'equality.cpp'),'-o',str(exe)],check=True)
   sums=[0]*5;tails=[];joins=[]
   for h in sorted(o.reps):
    rows=sorted(groups[h]);cap=[2-(D[i//8]>>(8+i%8)&1)-sum((b>>(i//8)&1)*(b>>(8+i%8)&1)for b in H[h])for i in range(64)]
    src=''.join(' '.join(map(str,row))+'\n'for row in [D,H[h],cap,(len(rows),),*rows]).encode()
    result=subprocess.check_output([exe],input=src).splitlines();v=list(map(int,result[-1].split()));assert len(v)==5 and v[4]==len(result)-1
    sums=[t+u for t,u in zip(sums,v)]
    for line in result[:-1]:
     assert k in (6,8) and line.startswith(b'SOL ');z=list(map(int,line.split()[1:]));assert len(z)==68*k
     options_by_group=[[r for r in rows if pack(r)==tuple(z[i:i+68])]for i in range(0,len(z),68)];assert all(len(s)==1 for s in options_by_group)
     for rr in product(*options_by_group):
      empty=sum(not options(cap,f,g)for f,g in combinations(rr,2));assert empty>0
      tails.append(h);joins.append(empty)
   expect=(1908,18701,600,21,8)if k==6 else (2462,40291,578,20,0) if k==7 else (211,7394,88,9,4)
   assert tuple(sums)==expect and Counter(tails)==(Counter({58:2,88:4,415:2})if k==6 else Counter({415:4}) if k==8 else Counter())
   print('PASS',k,sums,sorted(zip(tails,joins)),flush=True)
if __name__=='__main__':run()

"""Rebuild both upstream source lists, then the fixed-root physical seven-pencils."""
import argparse,hashlib,subprocess,sys
from itertools import permutations
from tempfile import TemporaryDirectory
from pathlib import Path
here=Path(__file__).resolve().parent
arg=argparse.ArgumentParser()
arg.add_argument('--source-root',type=Path,default=here.parent,help='parent of the four published upstream directories')
opts=arg.parse_args();up=opts.source_root.resolve()
tag='2027-01-02-'
da=up/(tag+'orthogonal-fano-ordinary-two')
db=up/(tag+'mixed-two-disjoint-edges')
geom=up/(tag+'mixed-path-four-unique-ordinary')
deck=up/(tag+'mixed-path-four-one-orbit')
def digest(b):return hashlib.sha256(b).hexdigest()
for f,hh in [(da/'enumerate.cpp','e612958b5ab829deb3fd644b074e343a8cbb53d1f7e56723a130a462892b4671'),(db/'single.cpp','15ff23f0c4bcb483e44ac6c9ad2fe9976e077f44d19cead009183c577983e362'),(geom/'geometry.cpp','2abddba2d9e94887430d30d1a96fbb6355814e8438c808b9a4a7656111668eb8'),(deck/'atlas.py','e5fb281c50620e9704663d2414c2a6ae31b3d3eb75b05e6fca46df974d9bddbb'),(deck/'layer.py','7ee0101f5b600999e66ac2d4e4f48a1acf491941dd2d407191810748dae297eb')]:assert digest(f.read_bytes())==hh,f
sys.path.insert(0,str(deck))
from atlas import graph,bit,autos
from layer import hist
D=graph([43,86,89,101,149,172,178,202]);F=graph([bit((i+j)%7 for j in (0,1,2,4)) for i in range(7)])
R=hist(D);A=autos(D);H=[tuple(h)for h,_ in R]
M=sorted({min((u[i],u[j])for u in A)for i in range(8) for j in range(8,16)if not D[i]>>j&1})
def raw(rows):return ('\n'.join(' '.join(map(str,r))for r in rows)+'\n').encode()
a=raw([D,F,[len(M)*len(R)],*((k,x,y,*h)for x,y in M for k,h in enumerate(H))])
assert digest(a)=='be4c9f2c934e82f9235295440ffa1ba6c43fd043833c4d898cd4ec57637a8742'
def reps(G):
 n=len(G)//2;au=autos(G)
 return sorted({min(tuple(g[i]for i in (x,y,u,v))for g in au) for x,y in permutations(range(n),2)for u,v in permutations(range(n,2*n),2)if G[x]>>v&1 and G[y]>>u&1 and not (G[x]>>u&1 or G[y]>>v&1)})
rep=reps(D);b=raw([F,D,*reps(F),[len(rep),len(H)],*((x,u,y,v)for x,y,u,v in rep),*H])
assert digest(b)=='88046a4a5774907183269fe1fbe70fb47e9226d37aaeb86ea397e2ac61492a2e'
with TemporaryDirectory() as td:
 t=Path(td)
 for n,sources,inp,out,extra in [('a',[da/'enumerate.cpp'],a,'whole-ft.raw',[]),('b',[db/'single.cpp',geom/'geometry.cpp'],b,'perp4.surv',['2'])]:
  exe=t/n;subprocess.run(['g++','-std=c++17','-O2',*sources,'-o',exe],check=True)
  res=subprocess.check_output([exe,*extra],input=inp);(t/out).write_bytes(res)
  if n=='a':assert len(res.splitlines())==53571
  else:
   assert sum(s.startswith(b'BOARD ')for s in res.splitlines())==3913
   assert [int(s.split()[1])for s in res.splitlines()if s.startswith(b'END ')]==list(range(38))
 (t/'perp4.in').write_bytes(b)
 for f in ['pack.py','mac.py']:
  subprocess.run([sys.executable,'-IBu',here/f],cwd=t,check=True)
 exe=t/'cells';subprocess.run(['g++','-O3','-std=c++17',here/'allcells.cpp','-o',exe],check=True)
 o=subprocess.check_output([exe],cwd=t).decode().splitlines()
 assert [int(s.split()[0])for s in o]==list(range(38))
 assert [sum(int(s.split()[i])for s in o)for i in (10,12,14,16)]==[3660,8,136,199516]
 print('38 root macros: 3660 pin systems; 8 survive cell caps, 136 lifts, 199516 search nodes',flush=True)
 subprocess.run([sys.executable,'-IBu',here/'final.py'],cwd=t,check=True)

from fractions import Fraction as Q
assert Q(5968,63)-Q(18*256,50)==Q(4048,1575)<Q(64,14) and 7-Q(37,20)>Q(36,7)

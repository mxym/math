"""Reconstruct both switching types, the C8 matching orders, and every physical search domain."""
from itertools import combinations as cb,product
from hashlib import sha256
from pathlib import Path
from subprocess import run, PIPE
from tempfile import TemporaryDirectory
import runpy
if not __debug__:raise RuntimeError('enable assertions')
src=Path(__file__).resolve().parent
def rankdet(A):
 a=[[u%7 for u in row]for row in A];k=0;det=1
 for j in range(len(a[0])):
  b=next((s for s in range(k,len(a)) if a[s][j]),None)
  if b is None:continue
  if b!=k:a[b],a[k]=a[k],a[b];det=-det
  det=det*a[k][j]%7
  a[k]=[v*pow(a[k][j],-1,7)%7 for v in a[k]]
  for i in range(k+1,len(a)):
   x=a[i][j]
   a[i]=[(u-x*v)%7 for u,v in zip(a[i],a[k])]
  k+=1
 return k,det%7 if k==len(a) else 0
def types():
 for case in range(2):
  edges=[(i,j)for i in range(8)for j in range(i)]
  t=''.join('0' if i-j in (1,7) else '1'for i,j in edges) if case==0 else '0000010010001110100110110101'
  G=[[14*int(i==j)for j in range(8)]for i in range(8)]
  for (i,j),b in zip(edges,t,strict=True):G[i][j]=G[j][i]=2-4*int(b)
  assert rankdet(G)[0]==6
  ss=(0,1,2,3,4,5)if case==0 else (0,1,2,3,4,6)
  rk,det=rankdet([[G[i][j]for i in ss]for j in ss])
  assert rk==6 and det in (1,2,4)
  neg=sum(G[i][j]*G[j][k]*G[k][i]<0 for i,j,k in cb(range(8),3))
  assert neg==(24,32)[case]
  M=[]
  for signs in product((1,-1),repeat=7):
   e=(1,)+signs
   row=[sum(G[i][j]*e[j] for j in range(8))//2 for i in range(8)]
   if sum(x*y for x,y in zip(e,row))!=32:continue
   M.append((e,row))
  if case:
   assert len(M)==4 and all(any(abs(y)==6 for y in u)for _,u in M)
  else:
   assert [e for e,_ in M]==[(1,)*8,tuple((-1)**i for i in range(8))]
   assert all(len([i for i in z if abs(i)==4])==8 for _,z in M)
  print('finite type',case+1,'negative triples',neg,'halves of cost 16',len(M))
types()
perm=(0, 7, 6, 5, 4, 3, 2, 1)
assert sorted(sum(((r>>perm[i])&1)<<i for i in range(8))for r in (53,77,83,106,154,166,169,212))==[43,86,89,101,149,172,178,202]
R,A,B=runpy.run_path(str(src/'boards.py'))['boards']()
with TemporaryDirectory() as td:
 d=Path(td)
 lines=['15 170 4320']+[' '.join(map(str,row))for row in R+A+B]
 data=('\n'.join(lines)+'\n').encode();assert sha256(data).hexdigest()=='8aff1a87fd290f533791b4b478f1ff7566e8cd2b618faf26ce424abfdb44fbcc';(d/'boards.txt').write_bytes(data)
 run(['g++','-O3','-std=c++17',str(src/'joint.cpp'),'-o',str(d/'joint')],check=True)
 log=run([str(d/'joint')],cwd=d,stdout=PIPE,text=True,check=True).stdout
 print(log,end='')
 assert log.splitlines()==[f'core {i} second 170 compatible 0'for i in range(15)]+['complete 2550 0']
print('PASS: no even binary relation; at least eight odd sites, with the two eight-site patterns stated.')

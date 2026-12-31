"""Cover every signed set of high physical sites; reject its last orbit by RUP."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from subprocess import run,PIPE
from tempfile import TemporaryDirectory
from itertools import combinations,permutations
import sys
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
from packing import calc,ids
from graph import make
p=ArgumentParser();p.add_argument('--upstream',type=Path,default=D.parent/'2027-01-01-fano-eight-odd-support-twelve');p.add_argument('--front-only',action='store_true');o=p.parse_args()
if not __debug__:raise RuntimeError('assertions required')
calc(0);G,V,rec=calc(1)
records={tuple(ids(x))for x in rec};chosen=min(records)
assert len(rec)==len(records)==8
num={tuple(v):i for i,v in enumerate(V)};orbit=set()
for pi in permutations(range(8)):
 a=[1]+[G[pi[0]][pi[i]]*G[0][i]for i in range(1,8)]
 if any(G[i][j]!=a[i]*a[j]*G[pi[i]][pi[j]]for i,j in combinations(range(8),2)):continue
 for s in(-1,1):
  w=[]
  for r in chosen:
   row=[0]*8
   for i in range(8):row[pi[i]]=s*a[i]*V[r][i]
   w.append(num[tuple(row)])
  orbit.add(tuple(sorted(w)))
assert orbit==records
N=[tuple(V[j])for j in chosen]
for i,j in combinations(range(8),2):
 for s in(-1,1):
  r=[0]*8;r[i]=s;r[j]=s*G[i][j]
  n=sum(x[i]==r[i] and x[j]==r[j]for x in N);assert n<=1
  if not n:N.append(tuple(r))
for i in range(8):
 for s in(-1,1):
  h=7-sum(x[i]==s for x in N);assert h>=0
  r=[0]*8;r[i]=s;N.extend([tuple(r)]*h)
assert len(N)==70 and sha256((str(len(N))+'\n'+''.join(' '.join(map(str,r))+'\n'for r in N)).encode()).hexdigest()=='1f4c87b2c042f9223e94ea1668a348adfed2b8f8c4c6bfd239f86cf90618e1d3'
assert all(sum(r[i]==s for r in N)==7 for i in range(8)for s in(-1,1))
print('packing and signed orbit PASS: 8 -> 1; 70 named sites',flush=True)
if o.front_only:sys.exit(0)
with TemporaryDirectory()as tmp:
 t=Path(tmp);cs=t/'physical.cnf';pr=t/'proof.rup';C=make(N,2,False,False)
 assert (C.n,len(C.c))==(62567,180940)
 with cs.open('w')as f:
  print('p cnf',C.n,len(C.c),file=f);f.writelines(' '.join(map(str,c))+' 0\n'for c in C.c)
 assert sha256(cs.read_bytes()).hexdigest()=='1fa88696114df51dd181aa34876938cafd6d5b336a14abd682d23d1d61199d57'
 for tool in ('truelearn','rupcheck'):run(['g++','-std=c++17','-O3',o.upstream/(tool+'.cpp'),'-o',t/tool],check=True)
 with cs.open('rb')as x,pr.open('wb')as y:run([t/'truelearn'],stdin=x,stdout=y,check=True)
 with pr.open('rb')as x:msg=run([t/'rupcheck',cs],stdin=x,stdout=PIPE,check=True).stdout.decode().split()
 assert msg[:2]==['RUP','verified'] and tuple(map(int,msg[2:5]))==(62567,180940,95345)
 print(*msg);print('PASS: two unpinned positive satellites occur on a common base pair.')

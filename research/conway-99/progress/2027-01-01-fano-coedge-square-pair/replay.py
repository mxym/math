"""Exact replay for a common graph edge with two strong pairs on three axes."""
from hashlib import sha256
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from itertools import combinations
from collections import defaultdict,Counter
import os,sys
if not __debug__:raise RuntimeError('assertions required')
P=Path(__file__).resolve().parent
S=(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else P.parent/'2027-01-01-fano-coedge-four')
def sha(p):
 h=sha256()
 with p.open('rb')as f:
  while t:=f.read(1<<20):h.update(t)
 return h.hexdigest()
def bits(z):
 while z:
  u=z&-z;yield u.bit_length()-1;z-=u
def check_deck(M,L):
 n=45;A=[[(0 if i==j else 6 if M[i]>>j&1 else 1) for j in range(n)]+[int(i==j)for j in range(n)]for i in range(n)]
 p=[]
 for j in range(n):
  r=len(p);h=next((k for k in range(r,n)if A[k][j]),None)
  if h is None:continue
  A[h],A[r]=A[r],A[h];a=pow(A[r][j],-1,7);A[r]=[a*x%7 for x in A[r]]
  for i in range(n):
   if i!=r and A[i][j]:
    v=A[i][j];A[i]=[(x-v*y)%7 for x,y in zip(A[i],A[r])]
  p.append(j)
 assert len(p)==36
 R=[row[n:]for row in A[36:]]
 D=defaultdict(set)
 for u,s,t in L:
  v=tuple((sum(a)-2*sum(a[i]for i in bits(u)))%7 for a in R);f=next((x for x in v if x),0);k=tuple(y*pow(f,-1,7)%7 for y in v)if f else ()
  D[k].add(s)
 z=D.pop((),set())
 assert len(z)<54 and all(len(z|d)<54 for d in D.values())
 return len(D),sum(1 for u,s,t in L if all((sum(a)-2*sum(a[i]for i in bits(u)))%7==0 for a in R))
def squarepack():
 ed=[(i,j)for i in range(1,8)for j in range(1,8)if (i&j).bit_count()%2];sq=[]
 for u,v in combinations(range(1,8),2):
  m=sum(1<<i for i,(x,y)in enumerate(ed)if x in (u,v)and (u&y).bit_count()%2 and(v&y).bit_count()%2)
  assert m.bit_count()==4;sq.append(m)
 count=Counter()
 def rec(n,start,M):
  count[n]+=1
  for i in range(start,21):
   if not M&sq[i]:rec(n+1,i+1,M|sq[i])
 rec(0,0,0);assert [count[i]for i in range(7)]==[1,21,126,238,105,21,0]
 print('edge-disjoint square packs:',dict(sorted(count.items())))
with TemporaryDirectory()as w:
 w=Path(w);assert sha(S/'boards.py')=='6138bb17de5838ab2411789161a7211736f1a0cf891060764985446354e4b16d'
 run([sys.executable,'-IBu',str(P/'generate.py'),'2',str(S)],cwd=w,check=True)
 assert sha(w/'host2.dat')=='e8a743cc9276f27e111e65880c710677f85ccc73dd3b018fdf205ed29d9a684e'
 for b in ('support','orbit','stars'):run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(P/(b+'.cpp')),'-o',str(w/b)],check=True)
 def stage(b,params,out):
  with (w/out).open('w')as o,(w/(b+'.log')).open('w')as e:run([str(w/b),*map(str,params)],cwd=w,stdout=o,stderr=e,check=True)
  last=(w/(b+'.log')).read_text().splitlines()[-1];print(last,flush=True);return last
 assert stage('support',(2,30000,702),'complete2.rows')=='finished 2 702 702 0 0'
 assert sha(w/'complete2.rows')=='9852bede3169b56da8ff1e7b1281d762f36fc115ca40fcd2b21cac11f38f4388'
 assert stage('orbit',(2,),'orbits2.rows')=='DONE 110382 25102 702 0'
 assert sha(w/'orbits2.rows')=='5ddc78d0d90013b279fe6e5566f14e64aaed2651e3a52ec34f72996f23541afe'
 z=stage('stars',(2,0,25102),'decks').split()
 assert z== 'DONE 25102 9392 4774 10936 0 0 15946450 32966 32966 wings 15 complete 3'.split()
 assert sha(w/'decks')=='c69bbdfe15d1300f9fd599b97f41e84742b86d2360f89e484fb902d79daac419'
 ans=[]
 with (w/'decks').open()as f:
  for l in f:
   h=l.split();assert len(h)==95 and h[0]=='Z'
   idx,seq,r,k=map(int,h[1:5]);assert r==36
   M=list(map(int,h[5:50]));L=[tuple(map(int,next(f).split()))for i in range(k)];assert all(0<=s<54 and 0<=t<54 for u,s,t in L)
   ans.append((idx,seq,k,*check_deck(M,L)))
 assert ans==[(11231,1,3341,400,21),(12215,2,2771,400,3),(12215,3,2771,400,3)]
 print('three exact exterior tests:',ans)
 squarepack()
 print('PASS: heavy contact squares on each Fano are pairwise edge-disjoint; maximum heavy degree five.')

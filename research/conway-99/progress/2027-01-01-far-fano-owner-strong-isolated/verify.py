"""Replay only with Python stdlib and C++17 (+ unsigned __int128). No solver or theorem about two marked ends needed."""
from pathlib import Path
import argparse,tempfile,sys,os,subprocess,base64,gzip,hashlib,shutil
from itertools import combinations
from collections import Counter,defaultdict
HERE=Path(__file__).resolve().parent
def inp(s):
 return [list(map(int,l.split()))for l in Path(s).read_text().splitlines()]
def actual_gauges():
 L=[tuple(a)for a in inp('t0.dat')[:84]]
 A={tuple(x)for x in inp('maps168')};boards=[]
 with open('single.dat')as f:
  for l in f:
   if not l.startswith('CASE '):continue
   X=[list(map(int,next(f).split()))for _ in range(2)];M=[next(f).strip()for _ in L];boards.append((X,M))
 assert len(boards)==128
 classes={};summ=Counter(); reps=[]
 for i,(row,(X,M))in enumerate(zip(inp(HERE/'phys-gauge.raw'), boards,strict=True)):
  k,cl,*a=row;assert k==i and len(a)==101;p=a[:84];assert sorted(p)==list(range(84));iv=sorted(range(84),key=p.__getitem__)
  plus=[0]+[L[p[j]][0]for j in range(7)];minus=[0]+[L[p[j]][1]for j in range(7,14)]
  assert tuple(plus+minus)in A and all(L[y]==(plus[x0],minus[x1])for y,(x0,x1)in zip(p,L))
  sg=tuple(sorted((tuple(sorted(p[j]for j in x[:8])),tuple(sorted(p[j]for j in x[8:])))for x in X))
  m=tuple(''.join(M[x][y]for y in iv)for x in iv)
  if cl not in classes:classes[cl]=sg,m;reps.append(i)
  assert (sg,m)==classes[cl];summ[cl]+=1
  assert len(set(a[84:]))==17
  for u in a[84:]:
   v=u+1;assert L[u]==L[v] and all((u in x)==(v in x)for f in sg for x in f)
   assert all(m[u][j]==m[v][j] and m[j][u]==m[j][v]for j in range(84)if j not in (u,v))
 assert sorted(summ.values())==[8]*16 and reps==list(range(16))
 return boards
def missing(boards):
 out={};t=None
 def chk():
  if t is None:return
  edges={}
  for i,j in combinations(range(34),2):
   r=2-(g[i]>>j&1)-(g[i]&g[j]).bit_count()
   assert r>=0
   if r and not any((m>>i)&(m>>j)&1 for m in rows):edges[K[i],K[j]]=r
  out[t]=edges
 for l in open('columns.raw'):
  a=l.split()
  if a[0]=='CASE':
   chk();t=int(a[1]);K=list(map(int,a[2:]));rows=[]
  elif a[0]=='G':
   g=list(map(int,a[1:]));mg=boards[t][1]
   assert all(mg[K[i]][K[j]]==str(g[i]>>j&1)for i in range(34)for j in range(34)if i!=j)
  elif a[0]!='PORT':rows.append(int(a[0]))
 chk();assert set(out)==set(range(16));return out
def go(w,up,rev,early):
 os.chdir(w);sys.path.insert(0,str(up));import upstream,frontaudit
 for f in ['strong34','maps168']:shutil.copyfile(up/f,f)
 a=inp('maps168');assert len(a)==len({tuple(p)for p in a})==168
 for x in a:
  assert x[0]==x[8]==0 and sorted(x[:8])==sorted(x[8:])==list(range(8))
  for i in range(8):
   for j in range(8):
    assert x[i]^x[j]==x[i^j] and ((x[i]&x[8+j]).bit_count()^(i&j).bit_count())%2==0
 assert inp('strong34')==[[i,*upstream.board(1,p)]for i,p in enumerate(upstream.canon(1))]
 for src,dest in [(up/'singleticket.cpp','ticket'),(HERE/'embeddings.cpp','emb'),(HERE/'ticket34.cpp','cols'),(HERE/'physical.cpp','phys')]:
  subprocess.run(['g++','-O3','-std=c++17',str(src),'-o',dest],check=True)
 Path('t0.dat').write_bytes(gzip.decompress(base64.b85decode((up/'t0.dat.gz.b85').read_text().strip())))
 ff=frontaudit.main(str(w));assert len(ff)==len({x[0]for x in ff})==128
 def run(args,dest,src=None):
  with open(dest,'wb')as o:
   if src:
    with open(src,'rb')as f:subprocess.run(args,stdin=f,stdout=o,check=True)
   else:subprocess.run(args,stdout=o,check=True)
 run(['./ticket'],'single.dat','t0.dat')
 assert hashlib.sha256(Path('single.dat').read_bytes()).hexdigest()=='3f1de9525c652025ef19a31f20d166362f326ea0bd6343bdbc068cf3ba1b3f26'
 boards=actual_gauges()
 run(['./cols','t0.dat','single.dat',str(HERE/'phys-gauge.raw')],'columns.raw')
 dx=missing(boards);live={t for t,e in dx.items()if not e};assert live=={0,3,12,15};print('12 of 16 physical orbits have a missing named pair; surviving ticket hosts',sorted(live),flush=True)
 if early:return
 run(['./emb','t0.dat','single.dat','strong34','maps168',str(HERE/'phys-gauge.raw')],'all.raw')
 rows=inp('all.raw');assert len(rows)==21302 and len(set(map(tuple,rows)))==21302;sub=[a for a in rows if a[0]in live]
 assert Counter(a[0]for a in sub)=={0:1256,3:1294,12:1294,15:1322}
 def scan(rows,name,limit,z,reverse):
  Path('in-'+name).write_text(''.join(' '.join(map(str,r))+'\n'for r in rows))
  run(['./phys','single.dat','in-'+name,'0',str(limit),'1','1','.',str(z),str(reverse)],'out-'+name)
  seen={};total=0
  for l in open('out-'+name):
   a=l.split()
   if a and a[0]=='checked':total=int(a[1]);continue
   if len(a)!=4 or not all(x.isdecimal()for x in a):continue
   i,key,state,nodes=map(int,a);assert i not in seen and i in range(len(rows))and key==rows[i][-1];seen[i]=state
  assert len(seen)==total==len(rows);return [q for i,q in enumerate(rows)if seen[i]==0]
 rem=scan(sub,'shallow',120,0,0);assert Counter(q[0]for q in rem)=={0:16,3:6,12:12,15:19}
 print('physical 99-site domain 5166 ->',len(rem),'requiring induced 24-root test',flush=True)
 rem=scan(rem,'deep',40000 if rev else 3000,1,int(rev));assert not rem
 print('PASS 128 -> 16 -> 4 hosts; 34 charts x 2 orientations; 21,302 -> 5,166 -> 53 -> 0. No far-ticket owner has a strong neighbour.',flush=True)
if __name__=='__main__':
 pa=argparse.ArgumentParser();pa.add_argument('--workdir');pa.add_argument('--single',default=str(HERE.parent/'2027-01-01-strong-fano-far-single-signatures'));pa.add_argument('--reverse',action='store_true');pa.add_argument('--ticket-only',action='store_true');a=pa.parse_args();up=Path(a.single).resolve()
 if a.workdir:
  w=Path(a.workdir).resolve();w.mkdir(parents=True,exist_ok=True);assert not any(w.iterdir());go(w,up,a.reverse,a.ticket_only)
 else:
  with tempfile.TemporaryDirectory()as d:go(Path(d),up,a.reverse,a.ticket_only)

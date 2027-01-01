from pathlib import Path
import os,sys,json,hashlib,subprocess,tempfile,itertools,collections
from functools import lru_cache
u=Path(sys.argv[1]).resolve();p=Path(__file__).resolve().parent
def load():
 b=(u/'verify.py').read_bytes();assert hashlib.sha256(b).hexdigest()=='8640b330aab5b4304d934a8b8944e707702375f4906c7479763a042512539260'
 assert hashlib.sha256((u/'cat18.cjs').read_bytes()).hexdigest()=='213dd2d8136f1fd798a62d153c03578538158b484119e7e4fc8968ef68a78549'
 ns={};exec(compile(b.decode().split('\nwith tempfile.TemporaryDirectory() as td:')[0],str(u/'verify.py'),'exec'),ns)
 with tempfile.TemporaryDirectory() as t:
  subprocess.run(['node',str(u/'cat18.cjs')],cwd=t,check=True)
  boards=[ns['core'](c)for c in json.loads((Path(t)/'core18.json').read_text())]
 return ns,boards
ns,boards=load();sh=[ns['halves'](g)for g in boards];D=[]
for k,B in enumerate(boards):
 for L in itertools.combinations(range(len(sh[k])),3):
  if not all(ns['compat'](B,sh[k][i],sh[k][j])for i,j in itertools.combinations(L,2)):continue
  H=[sh[k][i][0]for i in L];m=H[0]&H[1]&H[2]
  if any(not (B[x]>>y&1)for x in ns['loc'](m&511)for y in ns['loc'](m&(511<<9))):continue
  if all((a&b).bit_count()!=4 for a,b in itertools.combinations(H,2)):
   assert all((a&b).bit_count()==2 and (a&b&511).bit_count()==1 for a,b in itertools.combinations(H,2))
   assert (H[0]|H[1]|H[2])==2**18-1 and not (H[0]&H[1]&H[2])
   assert all(sum((B[x]&h).bit_count()for x in ns['loc'](h&511))==11 for h in H)
   D.append((k,L))
assert D==[(13,(2,3,6)),(23,(0,3,4)),(23,(1,2,5))]
@lru_cache(None)
def get(k,i):return ns['charts'](boards[k],sh[k][i][0])

def neg(A):
 n=len(A);M=[[27*(i==j)+1-9*(A[i]>>j&1)for j in range(n)]for i in range(n)];d=1
 while M:
  if min(M[i][i]for i in range(len(M)))<0:return n+1-len(M)
  k=next((i for i in range(len(M)) if M[i][i]),None)
  assert k is not None
  p=M[k][k];v=[i for i in range(len(M))if i!=k];T=[]
  for i in v:
   row=[]
   for j in v:
    a=p*M[i][j]-M[i][k]*M[k][j];assert a%d==0;row.append(a//d)
   T.append(row)
  d=p;M=T
 raise AssertionError('PSD terminal: not excluded')

pc=int.bit_count
def loc(x):
 while x:
  y=x&-x;yield y.bit_length()-1;x-=y
def price(z,C):
 verbose=0;nv=z[0];assert nv==42;pp=z[1:13:2];mm=z[2:13:2];A=z[13:];base=[511,511<<9];P=[base[0]]+pp;N=[base[1]]+mm
 need={0:99-nv}
 for i in range(nv):
  need[1<<i]=14-pc(A[i])
  for j in range(i):need[1<<i|1<<j]=2-((A[i]>>j)&1)-pc(A[i]&A[j])
 assert min(need.values())>=0
 def okb(t):
  for i in loc(t):
   for j in loc(t&((1<<i)-1)):
    if not need[1<<i|1<<j]:return False
  return True
 B=[sum(1<<j for j in range(nv)if i!=j and need[1<<i|1<<j]==0)for i in range(nv)]
 def viable(t):
  return pc(t)<=14 and all(not (B[i]&t)for i in loc(t)) and all(pc(a&t)<=2-((t>>i)&1)for i,a in enumerate(A))
 high=[];bound=[3,2,2,2,3,3,3]
 for p,n,k in zip(P,N,bound):
  hi=sum(1<<j for j in range(nv)if not ((p|n)>>j&1)and pc(A[j]&p)==k)
  high.append(hi)
 def chk(t,i):
  p=pc(t&P[i]);return p==pc(t&N[i]) and (p<bound[i] or p==bound[i] and (not high[i] if bound[i]==3 else not(t&high[i])))
 ts=[t for t in range(1<<18)if chk(t,0) and viable(t)]
 if verbose:print('start',len(ts),flush=True)
 for idx in range(3):
  km=18+8*idx;opts=[v<<km for v in range(256)if viable(v<<km)]
  ts=[t|u for t in ts for u in opts if chk(t|u,1+idx)and chk(t|u,4+idx)and viable(t|u)]
  if verbose:print(idx,len(ts),flush=True)

 v=dict(C);assert len(v)==len(C) and set(v)<=set(need)
 def val(t):
  return v.get(0,0)+sum(v.get(1<<i,0)for i in loc(t))+sum(v.get((1<<i)|(1<<j),0)for i,j in itertools.combinations(loc(t),2))
 m=min(map(val,ts));tar=sum(need[k]*b for k,b in v.items());assert m>=0 and tar<0
 return len(ts),len(v),tar
E=[(0,1),(0,2),(1,2)]
@lru_cache(None)
def oldkeys(k,L):
 B=boards[k];H=[sh[k][j][0]for j in L];out=[]
 for perm in itertools.permutations(range(3)):
  J=[H[i]for i in perm];best=None
  for flip in [0,1]:
   gr=collections.defaultdict(list)
   for j in range(18):
    lab=8*((j//9)^flip)+sum(((r>>j)&1)<<i for i,r in enumerate(J))
    gr[lab].append(j)
   sizes=tuple(len(gr[i])for i in range(16))
   for V in itertools.product(*(itertools.permutations(gr[i])for i in range(16))):
    vs=sum(V,());r=tuple(sum(((B[i]>>j)&1)<<v for v,j in enumerate(vs))for i in vs)
    h=(sizes,r)
    if best is None or h<best:best=h
  out.append((perm,best))
 return out
def canon(k,L,b):
 return min((sum(((b>>E.index(tuple(sorted((v[i],v[j])))))&1)<<z for z,(i,j)in enumerate(E)),w)for v,w in oldkeys(k,L))
cases=collections.defaultdict(list)
for i,(k,L)in enumerate(D,1):
 for b in range(7):cases[canon(k,L,b)].append((i,b))
reps=[min(g)for g in cases.values()]
print('root relabelings',list(cases.values()),flush=True)
prices=json.loads((p/'prices.json').read_text());seen=set()
with tempfile.TemporaryDirectory() as t:
 t=Path(t);f=t/'boards'
 with f.open('w') as o:
  print(len(D),file=o)
  for k,L in D:
   print(*boards[k],file=o)
   for i in L:
    u=get(k,i);print(sh[k][i][0],len(u),file=o)
    for a,b in u:print(*a,*b,file=o)
 subprocess.run(['g++','-std=c++17','-O3',str(p/'join.cpp'),'-o',str(t/'check')],check=True)
 for i,b in reps:
  folder=t/(str(i)+'-'+str(b));folder.mkdir()
  with f.open()as o:subprocess.run([str(t/'check'),str(b),str(i)],cwd=folder,stdin=o,check=True)
  outf=folder/('mixed42-'+str(b)+'.txt');h=collections.Counter()
  records=[] if not outf.exists() else outf.read_text().splitlines()
  for line in records:
   r=list(map(int,line.split()));n=r[0];A=r[13:];assert len(A)==n==42-b.bit_count()
   assert all(A[i]>>i&1==0 and A[i]>>n==0 for i in range(n))
   assert all((A[i]>>j&1)==(A[j]>>i&1)for i,j in itertools.combinations(range(n),2))
   if b:h[neg(A)]+=1
   else:
    key=hashlib.sha256(','.join(map(str,r)).encode()).hexdigest();assert key not in seen;seen.add(key)
    col,terms,target=price(r,prices[key]);print('priced exterior',col,terms,target,flush=True)
  print('exclusions',i,b,len(records),sorted(h.items()),flush=True)
 assert seen==set(prices) and len(seen)==5
 print('PASS every trivalent 018 has an actual square on its center: all no-square cases excluded.',flush=True)

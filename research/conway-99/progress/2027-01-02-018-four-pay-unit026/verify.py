from pathlib import Path
from collections import Counter
from itertools import combinations, product
from functools import lru_cache
import json,sys,subprocess,tempfile,hashlib,importlib.util
here=Path(__file__).resolve().parent;up=Path(sys.argv[1]).resolve();ex=Path(sys.argv[2]).resolve()
src=(up/'verify.py').read_bytes()
assert hashlib.sha256(src).hexdigest()=='8640b330aab5b4304d934a8b8944e707702375f4906c7479763a042512539260'
assert hashlib.sha256((up/'cat18.cjs').read_bytes()).hexdigest()=='213dd2d8136f1fd798a62d153c03578538158b484119e7e4fc8968ef68a78549'
env={};exec(compile(src.decode().split('\nwith tempfile.TemporaryDirectory() as td:')[0],str(up/'verify.py'),'exec'),env)
assert hashlib.sha256((ex/'station.py').read_bytes()).hexdigest()=='3f348d1f7b66d65a9b4283f325087a703473cf88ebee0f4002d19a1f58a9bbc0'
spec=importlib.util.spec_from_file_location('station_real',ex/'station.py');S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
P=511;N=511<<9;pc=int.bit_count;loc=env['loc'];core=env['core'];halves=env['halves']
folder=tempfile.TemporaryDirectory();tmp=Path(folder.name)
subprocess.run(['node',str(up/'cat18.cjs')],cwd=tmp,check=True)
subprocess.run(['g++','-O2','-std=c++17',str(here/'pair32.cpp'),'-o',str(tmp/'pair32')],check=True)
data=json.loads((tmp/'core18.json').read_text());assert len(data)==26
cores=[core(b)for b in data];masks=[halves(A)for A in cores]
@lru_cache(None)
def get(k,i):return env['charts'](cores[k],masks[k][i][0])
@lru_cache(None)
def tags(k,l,ix,h):return ntags(get(k,l)[ix],h)
def ntags(ch,h):
 f,g=ch;out=set()
 for i in range(4):
  if (f[i]&P&~h)or(f[i]&N&h):continue
  for j in range(4):
   if not(g[i]>>j&1)or (f[j+4]&P&h)or(f[j+4]&N&~h):continue
   out.add((f[i],f[j+4]))
 return out
def arm(k,L):
 A=cores[k];U=masks[k];H=[U[i][0]for i in L]
 edges=[(i,j)for i,j in combinations(range(4),2)if pc(H[i]&H[j])==4]
 R={};adj={i:[]for i in range(4)}
 for i,j in edges:adj[i].append(j);adj[j].append(i)
 for i,l in enumerate(L):
  T=get(k,l);r=[]
  for ix,c in enumerate(T):
   z=[tags(k,l,ix,H[j])for j in adj[i]]
   if all(z):r.append((ix,dict(zip(adj[i],z))))
  if not r:return 0,edges,0
  R[i]=r
 while 1:
  ch=0
  for i,j in edges:
   a={u for ix,g in R[i]for u in g[j]};b={(v,u)for ix,g in R[j]for u,v in g[i]}
   z=a&b
   if not z:return 0,edges,0
   for v,w,swi in [(i,j,0),(j,i,1)]:
    q={(y,x)for x,y in z}if swi else z
    T=[]
    for ix,g in R[v]:
     a=g[w];gg=a&q
     if gg!=a:ch+=1;g[w]=gg
     if gg:T.append((ix,g))
    R[v]=T
  if not ch:break
 vals=[len(R[i])for i in range(4)]
 return 1,edges,[[ix for ix,g in R[i]]for i in range(4)]

def keep(k,ls,E,vs):
 A=cores[k];H=masks[k];v=[set(c)for c in vs];ed=set(tuple(a)for a in E);rels=[]
 if k==13:return []
 while ed:
  i,j=min(ed,key=lambda t:len(v[t[0]])*len(v[t[1]]));ed.remove((i,j))
  ix=ls[i];jx=ls[j];l=['%d %d %d'%(k,ix,jx),' '.join(map(str,A))]
  for code,vs0 in [(ix,v[i]),(jx,v[j])]:
   G=get(k,code);l.append('%d %d'%(H[code][0],len(vs0)))
   for ci in sorted(vs0):
    f,g=G[ci];l.append(' '.join(map(str,[ci]+list(f)+list(g))))
  inp='\n'.join(l)+'\n';sha=hashlib.sha256(inp.encode()).hexdigest()
  file=tmp/(sha+'.json')
  if not file.exists():
   q=subprocess.run([str(tmp/'pair32')],text=True,input=inp,capture_output=True,check=True)
   s=q.stdout.splitlines();assert s.pop()=='DONE';mat=[list(map(int,t.split()))for t in s];file.write_text(json.dumps(mat))
  else:mat=json.loads(file.read_text())
  rels.append((i,j,mat))
  while True:
   z=0
   for a,b,mt in rels:
    fit=[(u,w)for u,w in mt if u in v[a] and w in v[b]]
    if not fit:return []
    ag={u for u,w in fit};bg={w for u,w in fit};z+=len(v[a]-ag)+len(v[b]-bg);v[a]=ag;v[b]=bg
   if not z:break
 return [sorted(s)for s in v]
def digest(c):return hashlib.sha256(' '.join(map(str,list(c[0])+list(c[1]))).encode()).hexdigest()
proof={}
for f in sorted(here.glob('prices*.jsonl')):
 for line in f.read_text().splitlines():
  k,l,d,g=json.loads(line);key=(k,l,d);assert key not in proof;proof[key]=g
C=Counter();used=set()
def cert(B,h,fs,pre,r):
 assert set(r) in ({'P'},{'P','E'})
 need,hi,vs,ds=S.flags(B,h,fs,pre);assert hi>=0
 for x,g in r.get('E',[]):
  assert x in vs;cert(S.extend(B,x),h,fs,vs,g);vs.remove(x);C['new']+=1
 ub=0;pr=r['P']
 for m,w in pr:
  assert type(m)==type(w)==int and w
  if m==-1:assert w>=0;ub+=hi*w
  elif m in need:ub+=need[m]*w
  else:assert 0<=m<(1<<len(B)) and pc(m)==3 and w>0;ub+=w
 assert ub<0
 for v in vs:assert sum(w for m,w in pr if (m==-1 and ds[v])or(m>=0 and m&v==m))>=0
 C['prices']+=1;C['terms']+=len(pr);C['columns']+=len(vs)
for k,A in enumerate(cores):
 H=masks[k]
 for l in combinations(range(len(H)),4):
  if not all(env['compat'](A,H[i],H[j])for i,j in combinations(l,2)):continue
  if any(any(not (A[x]>>y&1)for x in loc(m&P) for y in loc(m&N))for i,j,s in combinations(l,3)for m in [H[i][0]&H[j][0]&H[s][0]]):continue
  C['four']+=1;ok,e,v=arm(k,l)
  if not ok:continue
  C['native-ok']+=1;t=keep(k,l,e,v)
  if not t:continue
  C['thirtytwo-ok']+=1
  ch=[[(k,i,digest(get(k,i)[j]))for j in g]for i,g in zip(l,t)]
  good=[ii for ii,ar in enumerate(ch)if set(ar)<=proof.keys()];assert good
  ii=good[0];i=l[ii];h=H[i][0];fs=[0]+[(1<<u)|(1<<v)for u in range(9)for v in range(9,18)]+env['setups'](A)[3]
  for j,key in zip(t[ii],ch[ii]):
   if key in used:continue
   used.add(key);f,g=get(k,i)[j];cert(S.board(A,h,list(f)+list(g)),h,fs,None,proof[key])
 if k in (0,1,3,7,9,11,15,25):print('board',k,dict(C),flush=True)
assert (C['four'],C['native-ok'],C['thirtytwo-ok'])==(115,67,9) and set(proof)==used
print('PASS all four-ten centers pay a genuine 026 mixed pair:',dict(C),'root prices',len(used))

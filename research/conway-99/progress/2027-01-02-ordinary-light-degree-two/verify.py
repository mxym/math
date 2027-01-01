from pathlib import Path
import os,subprocess,tempfile,sys,re,argparse,types,runpy,hashlib,json,gzip,base64,itertools
from collections import Counter
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from form import frames,model
def main(t,atlaspkg,edgespkg,ledger,frontonly,tailonly):
 os.chdir(t)
 cc=os.environ.get('CXX','g++')
 def cxx(file,name):subprocess.run([cc,'-O3','-std=c++17',str(file),'-o',str(t/name)],check=True)
 if not tailonly:
  atlas=types.SimpleNamespace(**runpy.run_path(str(atlaspkg/'atlas.py')))
  R,pp=atlas.make_host_atlas();assert len(R)==163
  cxx(atlaspkg/'simultaneous.cpp','simultaneous');cxx(atlaspkg/'receipts.cpp','receipts')
  cxx(edgespkg/'edges.cpp','edges');cxx(here/'emit.cpp','emit')
  def parse(l):
   v=l.split();assert v[0]=='C';h,*z=map(int,v[1:]);assert 0<=h<163 and all(0<=i<80 for i in z) and len(z)==len(set(z));return h,tuple(sorted(z))
  def fmt(u):h,z=u;return 'C '+str(h)+' '+' '.join(map(str,z))+'\n'
  def store(f,U):Path(f).write_text(''.join(fmt(u)for u in sorted(U)))
  K={(s,u,v):i for i,(s,u,v,*_)in enumerate(atlas.S)}
  def label(p,s,u,v):
   a,b=p[u],p[v]
   if a>=8:a,b=b,a
   return K[atlas.keyperm(s,p),a,b]
  acts=[tuple(label(p,s,u,v)for s,u,v,*_ in atlas.S)for p in pp];assert all(sorted(z)==list(range(80)) for z in acts)
  G=[[act for p,act in zip(pp,acts)if set(atlas.keyperm(m,p)for m in H)==set(H)]for H in R]
  def part(U):
   pi={}
   for h,a in sorted(U):
    if (h,a)not in pi:
     O={(h,tuple(sorted(perm[j]for j in a)))for perm in G[h]};assert O<=U;m=min(O)
     for v in O:pi[v]=m
   assert set(pi)==U;return pi
  def check(U,app):
   store('targets',U)
   out=subprocess.run([str(t/app),'targets'],capture_output=True,text=True,check=True)
   L={parse(l)for l in out.stdout.splitlines()}
   assert L<=U and len(L)==len(out.stdout.splitlines())
   log=out.stderr.strip().splitlines();assert log
   for l in log[:-1]:assert re.fullmatch(r'at [0-9]+ live [0-9]+ nodes [0-9]+',l),l
   assert re.fullmatch(str(len(U))+' checked; '+str(len(L))+r' survive; nodes [0-9]+ total( treeNodes [0-9]+ limits [0-9]+)?',log[-1]),log[-1]
   print(app,log[-1],flush=True);return L
  def phase(U,app):
   pi=part(U);P=check(set(pi.values()),app);L={v for v,r in pi.items()if r in P};print('labelled',len(U),len(L),flush=True);return L
  from itertools import combinations
  far={i for i,(_,a,b,*_)in enumerate(atlas.S)if not(atlas.A[a]>>b&1)};near=set(range(80))-far;assert len(far)==32
  N=phase({(h,(i,))for h in range(163)for i in near},'simultaneous');N=phase(N,'receipts')
  Q={(h,(i,j))for h,(i,)in N for j in sorted(near)if i<j and (h,(j,))in N and atlas.adj[i]>>j&1}
  P=phase(Q,'simultaneous');P=phase(P,'receipts')
  T=set(); supports=[p|n for _,_,_,p,n in atlas.S]
  for h,(i,j) in P:
   for k in near:
    if k>j and (h,(i,k))in P and (h,(j,k))in P and not supports[i]&supports[j]&supports[k]:T.add((h,(i,j,k)))
  rep=set(part(T).values());assert (len(T),len(rep))==(2728,1139)
  print('Three-near without common station, literal/orbits:',len(T),len(rep),flush=True)
  L=check(rep,'simultaneous');V=check(L,'receipts');W=check(V,'edges')
  assert [len(L),len(V),len(W)]==[1040,629,19]
  store('terminal-keys.txt',W);assert sha(t/'terminal-keys.txt')==ledger['keys']
  with open('near3emitall.raw','wb'):pass
  keep=check(W,'emit');assert not keep
  assert sha(t/'near3emitall.raw')==ledger['frames']
  print('All 19 terminal labelled slot triples expanded; 98 named assignments.',flush=True)
 if frontonly:return
 path=t/'near3emitall.raw';assert sha(path)==ledger['frames']
 cxx(here/'rupcheck.cpp','rupcheck');certs={}
 for bank in sorted((here/'banks').glob('*.b85')):
  for row in json.loads(gzip.decompress(base64.b85decode(bank.read_bytes()))):
   k=row[0];assert k not in certs;certs[k]=row[1:]
 seen=set();cnt=0;cla=0
 for i,(_,X,R,M,H)in enumerate(frames(path)):
  assert len(X)==3 and len(R)==6 and len(M)==len(H)==99
  for j in range(99):
   assert not(M[j]&~H[j]) and not(H[j]&(1<<j))
   assert all((M[j]>>k&1)==(M[k]>>j&1)and (H[j]>>k&1)==(H[k]>>j&1) for k in range(j))
  key=hashlib.sha256(json.dumps((X,R,M,H),separators=(',',':')).encode()).hexdigest();seen.add(key)
  cnf,vs,sz,packed=certs[key]
  f,_,_=model(X,R,M,H,1);assert(f.n,len(f.c))==(vs,sz)
  fn=t/'case.cnf';D=('p cnf %d %d\n'%(f.n,len(f.c))+''.join(' '.join(map(str,c))+' 0\n'for c in f.c)).encode();assert hashlib.sha256(D).hexdigest()==cnf;fn.write_bytes(D)
  proof=gzip.decompress(base64.b85decode(packed));v=subprocess.run([str(t/'rupcheck'),str(fn)],input=proof,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
  assert v.stdout.startswith(b'RUP verified ')
  cnt+=1;cla+=len(proof.splitlines())
  if cnt%10==0:print('RUP',cnt,'of 98',flush=True)
 assert cnt==98 and seen==set(certs)
 print('PASS 98 literal 99-site assignments, distinct frames',len(seen),'RUP additions',cla,flush=True)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
if __name__=='__main__':
 a=argparse.ArgumentParser()
 a.add_argument('--light-graph',type=Path,default=here.parent/'2027-01-01-ordinary-light-graph')
 a.add_argument('--degree-three',type=Path,default=here.parent/'2027-01-01-ordinary-light-degree-three')
 a.add_argument('--workdir',type=Path)
 a.add_argument('--front-only',action='store_true')
 a.add_argument('--tail-only',action='store_true')
 p=a.parse_args();L=p.light_graph.resolve();E=p.degree_three.resolve();ledger=json.loads((here/'ledger.json').read_text());assert not(p.front_only and p.tail_only)
 if p.workdir:
  w=p.workdir.resolve();w.mkdir(exist_ok=True,parents=True);main(w,L,E,ledger,p.front_only,p.tail_only)
 else:
  assert not p.tail_only
  with tempfile.TemporaryDirectory()as tmp:main(Path(tmp),L,E,ledger,p.front_only,False)

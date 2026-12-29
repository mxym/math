"""Replay either all eight initial singleton traces, the 70 native restart boards or the 403 final matrices."""
import argparse,base64,gzip,hashlib,json,os,subprocess as sp,sys,tempfile,zlib
from pathlib import Path as P
sys.path.insert(0,str(P(__file__).resolve().parent))
from check_gram import verify
ap=argparse.ArgumentParser();ap.add_argument('--strict',action='store_true');ap.add_argument('--restart',action='store_true');ap.add_argument('--trace',type=int);ap.add_argument('--unpack',type=P);c=ap.parse_args()
src=P(__file__).resolve().parent
def load(k):return json.loads(zlib.decompress(base64.b64decode((src/k).read_bytes())))
def hashf(p):return hashlib.sha256(P(p).read_bytes()).hexdigest()
meta=json.loads((src/'coverage.json').read_text());keys=[c.trace]if c.trace else sorted(map(int,meta))
def sources(T):
 for k,v in load('sources.b64').items():(T/k).write_text(v)
 for k,v in load('prices.b64').items():(T/k).write_text(json.dumps(v))
if c.unpack:c.unpack.mkdir(exist_ok=True);sources(c.unpack);sys.exit()
with tempfile.TemporaryDirectory()as d:
 dst=P(d);os.chdir(dst);print('work',dst,flush=True)
 def run(args,**kw):return sp.run(args,check=True,**kw)
 def build(p):run(['c++','-O3','-std=c++17',p+'.cpp','-o',p])
 def stream(p,fi,fo,*opts):
  with P(fi).open('rb')as f,P(fo).open('wb')as o:return run(['./'+p,*map(str,opts)],stdin=f,stdout=o,stderr=sp.PIPE).stderr.decode()
 if c.strict:
  for t,row in load('strict.b64').items():
   if int(t) not in keys:continue
   P('terms').write_text(row);assert hashf('terms')==meta[t]['f7'];print('integer ranks/non-PSD',t,verify('terms'),flush=True)
  print('PASS strict');sys.exit()
 sources(dst);build('mask35');build('end')
 if not c.restart:
  run(['node','cat16.cjs']);run(['node','cat18.cjs'])
  sys.path.insert(0,str(dst))
  import check21
  boards=[' '.join(map(str,[x,j,*f])) for x in (0,2)for j,(s,f,g)in enumerate(check21.fields(x))]
  P('embdata').write_text('\n'.join(boards)+'\n');check21.main()
  opts=[l for l in boards if int(l.split()[0])==2 and int(l.split()[1])in keys]
  for k in [8,9]:
   r=json.loads(P('core%d.json'%(2*k)).read_text());assert len(r)==(5 if k==8 else 26)
   if k==8:
    for m in r:
     mt=[sum(1<<i for i,b in enumerate(m)if b>>j&1)for j in range(8)]
     import itertools
     for v in (m,mt):assert all(max((v[a]&v[b]).bit_count()for a,b in itertools.combinations(z,2))>=2 for z in itertools.combinations(range(8),3))
   inp=[str(len(r))]+[' '.join(map(str,m))for m in r]+opts
   build('save'+str(k));run(['./save'+str(k)],input=('\n'.join(inp)+'\n').encode(),stdout=sp.DEVNULL)
  for p in ('joint','complete','isokeys','rangeall'):build(p)
 restarts=load('restart.b64')
 for t in keys:
  key=str(t);r=meta[key];name=f'2-{t}';nat='legal'+name
  if not c.restart:
   with open('partial','w')as f:p=run(['./joint','2',key],stdout=f,stderr=sp.PIPE,text=True)
   assert list(map(int,p.stderr.split('checked')[-1].split()))==r['glue'] and hashf('partial')==r['partial']
   if not r['glue'][-1]:print('trace',t,'no compatible halves',flush=True);continue
   for prog,fi,fo in [('complete','partial','full'),('isokeys','full','iso'),('rangeall','iso','rem')]:
    stream(prog,fi,fo,*([120] if prog=='rangeall'else []));assert [sum(1 for _ in open(fo)),hashf(fo)]==r['stage'][fo]
   if not r['stage']['rem'][0]:print('trace',t,'no full exterior',flush=True);continue
   P('rem').rename('chk'+name+'.rem');run([sys.executable,'-IB','nativefilter.py',name])
  elif key in restarts:P(nat).write_text(restarts[key])
  else:continue
  assert hashf(nat)==r['native'];stream('mask35',nat,'columns',120);assert hashf('columns')==r['mask']
  with open('ledger','wb')as f:run(['./end',nat,'columns','0','9999','graphs','terms'],stdout=f)
  for p,k in [('graphs','matrix'),('terms','f7'),('ledger','ledger')]:assert hashf(p)==r[k]
  rows=P('ledger').read_text().splitlines();saved=[l.split(' ',1)[1] for l in (src/'per-board.tsv').read_text().splitlines()if l.startswith(key+' ')]
  assert len(rows)==len(saved)
  with open('graphs','rb')as f:
   for s,z in zip(rows,saved):
    ni=list(map(int,s.split()));h=hashlib.sha256()
    for _ in range(ni[6]):
     b=f.read(1);assert b==b'-';g=f.read(360);assert len(g)==360;h.update(b+g)
    assert z==s+' '+h.hexdigest() and ni[-2:]==[0,0]
   assert not f.read(1)
  v=verify('terms');ni=[list(map(int,s.split()))for s in rows];assert v==sum(r[7] for r in ni)
  print('trace',t,len(rows),sum(r[6]for r in ni),v,'-> 0',flush=True)
 print('PASS',keys)

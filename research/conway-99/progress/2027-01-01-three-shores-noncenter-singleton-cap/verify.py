"""Exact all-rank c=0 singleton cap verifier; archive sources and per-shard fail-closed returns."""
from pathlib import Path
from tempfile import TemporaryDirectory
from concurrent.futures import ThreadPoolExecutor
import argparse,os,sys,subprocess,hashlib,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from auditflow import audit_stage,verify_chain
if not __debug__:raise SystemExit('Python -O/PYTHONOPTIMIZE is unsupported')

p=argparse.ArgumentParser()
p.add_argument('--center',type=Path,default=here.parent/'2027-01-01-three-shores-center-singleton-cap')
p.add_argument('--orbit',type=Path,default=here.parent/'2027-01-01-three-shores-two-blind-caps')
p.add_argument('--jobs',type=int,default=1)
p.add_argument('--workdir',type=Path,help='optional persistent replay directory; verified caches are source-fingerprinted')
p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int,default=1983)
p.add_argument('--strict-reference-flows',action='store_true',help='also require the same intermediate transfer counts as the discovery build; never used to remove a row')
p.add_argument('--prepare-only',action='store_true');args=p.parse_args()
center,orb=args.center.resolve(),args.orbit.resolve()
H=lambda b:hashlib.sha256(b).hexdigest()
def run(cmd,data=b''):
 return subprocess.run(list(map(str,cmd)),input=data,capture_output=True,check=True)
def verify():
 import gzip,base64
 rawreceipt=gzip.decompress(base64.b64decode((here/'shard-register.b64').read_bytes()))
 assert H(rawreceipt)=='b2b9d63adede330bc5f54b855abe311bcc162b45a920ed78782bd9360dd1c949'
 expected=json.loads(rawreceipt);assert len(expected)==1983
 src={}
 for line in (here/'base_hashes.txt').read_text().splitlines():
  h,p=line.split();nm=Path(p).name;b=(center/nm).read_bytes();assert H(b)==h,nm
  if nm=='capL31.cpp':
   assert b.count(b'if(c!=1)continue;')==1
   b=b.replace(b'if(c!=1)continue;',b'if(c!=0)continue;')
  src[nm]=b
 for nm in ('capLgram.cpp','capLwide.cpp','capLdirect.cpp','capLpregram.h','capLprojpair.h','capLbiggram.h','capLblind.h'):
  src[nm]=(here/nm).read_bytes()
 for nm,h in {'orbits.py':'df854aa7f2992f40e43bb0991ea3452ac1e212e15ad7200a81153e42de049c30','general.cpp':'cb559bff62025b7cc61b82329126292fc9adb3b5184caee9cfbe1ca3535e1ffd','frames.py':'739d0d2e7308170043180cfb709b3395a7c7e343d5637832213678084930bf6e','gframes.py':'88b0636fe295c7a535a179052ad22ce36262cf75e5ca9fb82725478c056bd493'}.items():
  b=(orb/nm).read_bytes();assert H(b)==h,nm;src[nm]=b
 key=H(b''.join(k.encode()+b'\0'+bytes.fromhex(H(v)) for k,v in sorted(src.items()))+(here/'verify.py').read_bytes()+(here/'auditflow.py').read_bytes())
 if Path('hash').exists():assert Path('hash').read_text().strip()==key,'different code; use an empty workdir'
 Path('hash').write_text(key)
 for nm,b in src.items():Path(nm).write_bytes(b)
 for nm in ('general','capL31','capLstar','capLdirect','capLgram','capLwide'):
  x=Path(nm)
  if x.exists():assert Path(nm+'.hash').read_text().strip()==H(x.read_bytes())
  else:
   run(['g++','-O3','-ffp-contract=off','-std=c++17',nm+'.cpp','-o',nm]);Path(nm+'.hash').write_text(H(x.read_bytes()))
 path=Path('roots')
 frontcheck=Path('verified-front')
 if not (path.exists() and frontcheck.exists()):
  run([sys.executable,'-IB','orbits.py'])
  Path('g1.rows').write_bytes(run(['./general',0,330,1]).stdout)
  sys.path.insert(0,str(Path.cwd()));from gframes import canon,graph,np
  f=canon(1);assert len(f)==5642
  c=''.join(' '.join(map(str,[i]+(graph(t)@(1<<np.arange(28))).tolist()))+'\n' for i,t in enumerate(f)).encode()
  assert H(c)=='2115692ac407671cf6c8fd8b77a48be45205342fd57662d6919af33118a0e15c'
  u=run(['./capL31',0,5642,'emit'],c);assert H(u.stdout)=='581d9eda9a353d763d20fa24261e3e059f6475e1d575e4e50c8f23566e1ca387'
  print('first core',u.stderr.decode().strip(),flush=True)
  from base64 import b64decode
  mask=b64decode((here/'star-keep.b64').read_bytes())
  assert H(mask)=='0716cd05f0d506085f11a4b318273bf1e83ac62c128b620d68c064583a6fe2c0' and len(mask)==22650
  uu=u.stdout.splitlines(keepends=True);assert len(uu)==181195
  kept=b''.join(t for i,t in enumerate(uu) if (mask[i//8]>>(i%8))&1)
  discarded=b''.join(t for i,t in enumerate(uu) if not ((mask[i//8]>>(i%8))&1))
  assert H(kept)=='93ef4ba1e7a9a7716d0bfc51b95215bd8b7bca4f11a4914502d83f0f9c876db0'
  q=run(['./capLstar',2000000,1,'emit'],discarded)
  front_end=q.stderr.decode().splitlines()[-1].split()
  assert front_end==['END','117769','18168','404','0','0','0','0'],front_end
  assert q.stdout==b'',('unjustified front removal',len(q.stdout.splitlines()))
  frontcheck.write_text(H(discarded)+' '+H(kept)+'\n');path.write_bytes(kept);print('checked every discarded root',q.stderr.decode().splitlines()[-1],flush=True)
 assert frontcheck.read_text()=='b8dab51ce099a2e730a21fba205997eacb82bbefa35d4fe4cc37a2d94b8290ff 93ef4ba1e7a9a7716d0bfc51b95215bd8b7bca4f11a4914502d83f0f9c876db0\n'
 raw=path.read_bytes();assert H(raw)=='93ef4ba1e7a9a7716d0bfc51b95215bd8b7bca4f11a4914502d83f0f9c876db0'
 rr=raw.splitlines(keepends=True);assert len(rr)==63426 and len(rr[1982*32:])==2
 if args.prepare_only:return
 def shard(j):
  block=b''.join(rr[j*32:j*32+32]);initial=block;logs=[]
  sched=[('capLdirect',25000)]+([('capLgram',500000)] if j<750 else [])
  # Match the archived discovery routing (the earliest 570 used 2M immediately).
  sched+=([('capLwide',2000000)] if j<570 else [('capLwide',150000),('capLwide',2000000)])+[('capLwide',30000000)]
  exes=sorted(set(nm for nm,g in sched))
  finger=[key,j,H(block),[Path(nm+'.hash').read_text().strip() for nm in exes]]
  name=Path('shard-'+str(j)+'.json')
  def compare(logs):
   rec=verify_chain(initial,logs,sched); ref=expected[j]
   if [z[:3] for z in rec]!=[z[:3] for z in ref]:
    print('FLOW-VARIATION (replayed to empty)',j,rec,ref,flush=True)
    if args.strict_reference_flows:raise AssertionError((j,rec,ref))
   elif rec!=ref:print('NODE-VARIATION',j,rec,ref,flush=True)
   return rec
  if name.exists():
   f,logs,hh=json.loads(name.read_text())
   assert f==finger and hh==H(json.dumps([f,logs]).encode())
   return j,compare(logs)
  for nm,g in sched:
   q=run(['./'+nm,g,'all'],block)
   logs.append(audit_stage(nm,g,block,q));block=q.stdout
   if not block:break
  assert not block,(j,len(block.splitlines()),'OPEN or guarded final roots')
  rec=compare(logs)
  hh=H(json.dumps([finger,logs]).encode())
  tmp=name.with_suffix('.tmp');tmp.write_text(json.dumps([finger,logs,hh]));tmp.replace(name)
  return j,rec
 assert 0<=args.start<args.stop<=1983
 with ThreadPoolExecutor(max_workers=max(1,args.jobs)) as ex:
  count=0
  for j,a in ex.map(shard,range(args.start,args.stop)):
   count+=a[0][0];print('SHARD',j,a,flush=True)
 if (args.start,args.stop)==(0,1983):assert count==63426
 print('DONE',args.start,args.stop,count,'open 0',flush=True)
if args.workdir:
 args.workdir.mkdir(exist_ok=True,parents=True);os.chdir(args.workdir.resolve());verify()
else:
 with TemporaryDirectory() as t:os.chdir(t);verify()


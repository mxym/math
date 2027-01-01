"""Independent all-frame replay for a three-hit singleton on a matched end. Every search budget counts as OPEN."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib,subprocess,sys,tempfile,os,argparse,json
H=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--upstream',type=Path,default=H.parent/'2027-01-01-three-shores-two-blind-caps');p.add_argument('--jobs',type=int,default=1);p.add_argument('--record',type=Path);opt=p.parse_args();U=opt.upstream.resolve();assert opt.jobs>0
if opt.record:opt.record=opt.record.resolve();opt.record.mkdir(exist_ok=True,parents=True)
sha=lambda a:hashlib.sha256(a).hexdigest()
def run(c,inp=None,out=None):
 with open(inp or os.devnull,'rb') as fi,open(out or os.devnull,'wb') as fo:return subprocess.run(list(map(str,c)),stdin=fi,stdout=fo,stderr=subprocess.PIPE,check=True).stderr
with tempfile.TemporaryDirectory() as td:
 os.chdir(td);run([sys.executable,'-IB',U/'orbits.py'])
 for b,name,s in [('general','general',U),('first','one-mixed-triple',H),('bd','mixedtri-blinds',H),('bc','mixedtri-core',H),('deep','mtdeep',H)]:run(['g++','-O3','-std=c++17',s/(name+'.cpp'),'-o',b])
 r=run(['./general','0','330','1'],out='g1.rows');assert r.split()[-5:]==[b'415800',b'19742',b'199813',b'34409',b'34335']
 sys.path.insert(0,str(U));from gframes import canon,graph,np
 fs=canon(1);assert len(fs)==5642
 with open('28','w') as fo:
  for i,f in enumerate(fs):
   K=graph(f);a=K[21:,21:].sum(1);assert a.max()==1;v=list(range(21))+[21+x for x in np.flatnonzero(a)]+[21+x for x in np.flatnonzero(a==0)];A=K[np.ix_(v,v)];print(i,*(A@(1<<np.arange(28))),file=fo)
 assert sha(Path('28').read_bytes())=='4289992f85f3567cc99a23db03773bff8680e821477df475644f361e741a2ba4'
 for b,inpf,out,h,v in [
 (['./first'],'28','marks','2df6b3e036fe563d3b9db8ceb8c93d3c15aa535dadc4d48da5174f4df2f92489',[112840,4124,287032,3228,3228,0,0,0,0,0]),
 (['./bd','28'],'marks','bdrows','7122b631567b7ae17172a446f3ce2a8676375cfced5fd8b3b21a08a73c94727b',[3228,3228,6238,6235,0,0,0,0,0]),
 (['./bc','show'],'bdrows','core','cda4298ac6bb495610c5f08b0547b72e6ddddb1b11592c308e5df6b295a916f8',[6235,5980,5894,15304944,654961,118127,0,0])]:
  z=run(b,inpf,out).split();assert z.pop(0)==b'END' and list(map(int,z))==v and sha(Path(out).read_bytes())==h;print('SOURCE',b,v,flush=True)
 data=Path('core').read_bytes().splitlines(True)
 bank=[json.loads(r) for r in (H/'register.jsonl').read_bytes().splitlines()]
 assert len(data)==118127 and [r[0] for r in bank]==list(range((len(data)+255)//256))
 def work(rec):
  i,h,known,oh=rec;buf=b''.join(data[i*256:i*256+256]);f=Path(f'{i}.src');o=Path(f'{i}.open');assert sha(buf)==h;f.write_bytes(buf)
  z=run(['./deep','2500'],f,o).split();assert z.pop(0)==b'END';v=list(map(int,z));assert v==known and len(v)==29 and v[0]==len(buf.splitlines()) and not any((v[1],v[-1],v[-2],o.stat().st_size)) and sha(o.read_bytes())==oh
  if opt.record:
   n=opt.record/f'{i:04d}.json';t=n.with_suffix('.tmp');t.write_text(json.dumps(rec)+'\n');t.replace(n)
  f.unlink();o.unlink();print('shard',i,*v[:3],flush=True);return v
 with ThreadPoolExecutor(opt.jobs) as ex:r=list(ex.map(work,bank))
 s=list(map(sum,zip(*r)));assert s[0]==118127 and s[1]==s[-2]==s[-1]==0;print('PASS all frames, all marked placements, all full B cores',s)


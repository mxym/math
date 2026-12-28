"""Rebuild the combinatorial ledger from scratch, use exact integer certificates only."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from collections import Counter
import os,sys,shutil,gzip,json,base64
src=Path(__file__).resolve().parent
def main():
 with TemporaryDirectory() as wd:
  os.chdir(wd)
  for f in src.iterdir():
   if f.suffix in ['.py','.cpp','.hpp']:shutil.copyfile(f,f.name)
  sys.path.insert(0,wd); from isomorphism import initial,validate_mothers,maps; from orbits import signatures,permute
  def cmd(*args,stdin=None,out=False):
   z=run(list(map(str,args)),stdin=stdin,capture_output=True)
   if z.returncode:print('ERR',args,z.stdout.decode()[-800:],z.stderr.decode()[-2500:]);z.check_returncode()
   return z.stdout.decode() if out else None
  def py(script,*args):return cmd(sys.executable,'-B',script+'.py',*args,out=True)
  def records(path,w):
   z=Path(path).read_bytes();assert len(z)%w==0;return [z[i:i+w]for i in range(0,len(z),w)]
  print('ledger',py('ledger').strip(),flush=True);g=initial();assert list(map(len,g))==[32,2] and [x[0] for x in g]==[0,16];validate_mothers(g);py('base',0,16)
  for b in (0,16):assert {tuple(p[i]for i in range(59))for p in permute(b)}=={tuple(p[i]for i in range(59))for p in maps(b,b)}
  prices=json.loads(gzip.decompress(base64.b64decode((src/'prices.b64').read_bytes())))
  for stem in ['stars','arc','bstar','extend8','lower','physical','caps','private','price']:
   cmd('c++','-O3','-std=c++17',stem+'.cpp','-o',stem)
  print('compiled',flush=True)
  checked=set(); tot=0;worst=10**40
  def prove(pr,fn):
   nonlocal tot,worst
   assert fn in prices and fn not in checked
   Path(fn+'.price').write_text(' '.join(map(str,prices[fn])))
   out=cmd('./price',pr,fn,out=True).strip().split()
   count,minimum,rhs=map(int,out[-3:]);assert minimum>=0 and rhs<0
   checked.add(fn);tot+=count;worst=min(worst,-rhs)
  for b,want,num in [(0,(20744,158,44,36),14466),(16,(613,83,63,43),42993)]:
   s='%02d'%b;pr='sb%d-6'%b;py('make_types',b,6);shutil.copyfile('sinput',pr+'.in')
   with open('sinput','rb')as h:cmd('./stars',pr+'.bin',stdin=h)
   ng=int(Path(pr+'.in').read_text().split()[0]);assert len(records(pr+'.bin',ng+1))==num
   cmd('./arc',s,pr);cmd('./bstar',s,pr,0,8,'bs');z=len(records('bs',8));assert z==want[0];print('raw eight stars',b,z,flush=True)
   cmd('./extend8',s,pr,'bs','kept');cmd('./lower',s,pr,'kept','fb',8);cmd('./physical',s,pr,'fb','fe',8)
   candidates,filtered,physical=map(lambda f:records(f,8),['kept','fb','fe']);assert tuple(map(len,[candidates,filtered,physical]))==want[1:]
   ors=signatures(b,'fe',8);assert len(ors)==11
   for ls in ors:
    z=physical[ls[0]];idx=filtered.index(z)+1;fn='dom-%s-8-%d.txt'%(s,idx)
    if fn in prices:prove(pr,fn);continue
    assert (b,idx)==(16,29)
    Path('seed').write_bytes(z);cmd('./caps',s,pr,'seed','tails',4);tls=records('tails',12);assert len(tls)==25
    cmd('./physical',s,pr,'tails','tailpass',12);pp=records('tailpass',12);assert len(pp)==25
    for v in pp:
     idx=tls.index(v)+1;key='dom-%s-12-%d.txt'%(s,idx)
     if idx!=14:prove(pr,key);continue
     cmd('./caps',s,pr,'seed','fullcaps',5);fc=records('fullcaps',13);assert len(fc)==185
     t5=[t for t in fc if t[:12]==v];assert len(t5)==11
     Path('target5').write_bytes(b''.join(t5));cmd('./physical',s,pr,'target5','one5',13);final=records('one5',13);assert final==t5[:1]
     finaldomain='dom-16-13-1.txt'
     cmd('./private',s,pr,'one5','extras',13,finaldomain,16);ex=records('extras',16);assert len(ex)==71
     cmd('./physical',s,pr,'extras','extra_ok',16);sur=records('extra_ok',16);assert len(sur)==30
     for vv in sur:
      ii=ex.index(vv)+1;prove(pr,'ax-16-16-%d.txt'%ii)
   print('verified',s,want,flush=True)
  assert checked==set(prices);print('PASS prices',len(checked),'columns',tot,'least strict',worst)
if __name__=='__main__':main()

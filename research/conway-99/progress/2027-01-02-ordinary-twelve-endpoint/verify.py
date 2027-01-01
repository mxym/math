"""Zhang, Yongxian. Two actual endpoint loads of a twelve-occupant ordinary edge."""
from pathlib import Path
import argparse,os,sys,inspect,subprocess,tempfile,json
from collections import Counter
from hashlib import sha256
here=Path(__file__).resolve().parent
def main():
 if not __debug__:raise RuntimeError('run with assertions')
 a=argparse.ArgumentParser()
 for k,name in [('up','2027-01-02-ordinary-coedge-cap-thirteen'),('nine','2027-01-02-ordinary-coedge-deficit-nine'),('prior','2027-01-02-ordinary-no-uniform-four-edge')]:a.add_argument('--'+k,type=Path,default=here.parent/name)
 a.add_argument('--checkpoint',type=Path,help='save the canonically relabelled finite-generator checkpoint')
 a.add_argument('--tail',type=Path,help='only replay the tail on a prior checkpoint (not a full proof)')
 a=a.parse_args();f=json.loads((here/'domains.json').read_text()); assert len(f)==11
 sys.path.insert(0,str(a.prior.resolve()));from port import port
 s=inspect.getsource(port);pat='if de<rows.get(key,(1000,))[0]:rows[key]=(de,c)'
 assert s.count(pat)==1;ns=port.__globals__.copy();exec(s.replace(pat,'rows.setdefault(key,[]).append((de,c))'),ns)
 expected={tuple(c[1:5]) for d,c in ns['port']()[12,0] if d>=24 and c[5]==0}
 last={(0,1,10,1),(0,0,12,0)};profiles=set()
 for size,norm,exc,_ in f:
  loads=exc+[norm]*(size-len(exc));profiles.add(tuple(loads.count(i)for i in range(1,5)));assert sum(loads)==36
 assert profiles.isdisjoint(last) and len(profiles)==11 and profiles|last==expected
 with tempfile.TemporaryDirectory()as td:
  p=Path(td);b=p/'current';c=p/'input';rem=p/'accepted'
  def build(n,src):
   subprocess.run(['c++','-std=c++17','-O3',str(src),'-o',str(p/n)],check=True)
  def run(n,*args,**kw):
   return subprocess.run([str(p/n),*map(str,args)],text=True,check=True,stderr=subprocess.PIPE,**kw)
  for n in ('gram','pole'):build(n,here/(n+'.cpp'))
  if not a.tail:
   raw=(a.up/'central.cpp').read_bytes();assert sha256(raw).hexdigest()=='2d2eec0e61fc37bb674f1db4e3648e030c0372effd00fe8500e15084a7da9fe1';txt=raw.decode();assert txt.count('b=n-9;')==1
   src=p/'base.cpp';src.write_text(txt.replace('b=n-9;','b=n-1-2*atoi(getenv("REGLOAD"));'));build('base',src)
   assert sha256((a.nine/'small.cpp').read_bytes()).hexdigest()=='a94fd1a4245b66ce3ce7646e94d4e5b9219204eabeb018fafb423c32e501d237';build('small',a.nine/'small.cpp')
   for n in ('rooted','screen','canon'):build(n,here/(n+'.cpp'))
   with rem.open('w')as joined:
    def filter(size):
     with b.open()as fd:r=run('screen',12,stdin=fd,stdout=subprocess.PIPE)
     n0,n1,n2=map(int,r.stderr.splitlines()[-1].split()[1:4]);assert n0+n1+n2==size and n1+n2==len(r.stdout.splitlines())
     for ln in r.stdout.splitlines():
      lab,*S=ln.split();assert lab in ('1','2') and len(S)==12;print(*S,file=joined)
     return n0,n1,n2
    for i,(s,g,exc,stats) in enumerate(f):
     r=s-len(exc);d=s-1-2*g
     with c.open('w')as fout:run('small',r,d,max(0,d-len(exc)),stdout=fout)
     with c.open()as fi,b.open('w')as fo:R=run('base',s,*exc,stdin=fi,stdout=fo,env=dict(os.environ,REGLOAD=str(g)))
     counts=list(map(int,R.stderr.split()[1::2]));assert [counts[j]for j in (0,2,3)]==stats,(i,counts,stats)
     print('missing graph',i,s,g,exc,stats,filter(stats[-1]),flush=True)
    for ls in sorted(last):
     with b.open('w')as fo:r=run('rooted',*ls,stdout=fo)
     z=list(map(int,r.stderr.split()[1::2]));assert z==([1,86079,90751,22924,22924] if ls==(0,0,12,0) else [2,194584,199517,63335,63335])
     print('rooted',ls,z,filter(z[-1]),flush=True)
   with rem.open()as fi:r=run('canon',stdin=fi,stdout=subprocess.PIPE)
   survivors=r.stdout
   if a.checkpoint:a.checkpoint.write_text(survivors)
  else:survivors=a.tail.read_text()
  assert len(survivors.splitlines())==58 and sha256(survivors.encode()).hexdigest()=='38960804bf1056f6360c6c4ae12b5371019afd606034fc7c2190bc66b1d9c7ab'
  c.write_text(survivors);t=run('gram',12,input=survivors,stdout=subprocess.PIPE);M=t.stdout
  assert len(M.splitlines())==165 and all(len(x.split()[1])==66 for x in M.splitlines())
  r=run('pole',c,input=M,stdout=subprocess.PIPE);out=[tuple(map(int,l.split()))for l in r.stdout.splitlines()]
  assert len(out)==165 and [o[0]for o in out]==list(range(165))
  hist=Counter(o[3]for o in out);assert hist=={4:2,5:60,6:103},hist
  print('PASS:',('checkpoint tail only' if a.tail else 'full 13-profile reduction'),'; 58 incidence frames, 165 finite Gram lifts; endpoint extras',dict(sorted(hist.items())),'; both endpoints have at most 18 ordinary lines.')
if __name__=='__main__':main()

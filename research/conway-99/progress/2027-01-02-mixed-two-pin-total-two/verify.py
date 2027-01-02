from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,hashlib,sys,importlib.util,argparse
from itertools import combinations
p=Path(__file__).resolve().parent
arg=argparse.ArgumentParser()
arg.add_argument('--base',type=Path,default=p.parent/'2027-01-02-orthogonal-fano-ordinary-two')
arg.add_argument('--atlas',type=Path,default=p.parent/'2027-01-02-mixed-path-four-one-orbit')
arg.add_argument('--geometry',type=Path,default=p.parent/'2027-01-02-mixed-path-four-unique-ordinary')
arg.add_argument('--four',type=Path,default=p.parent/'2027-01-02-mixed-two-pin-total-four')
arg.add_argument('--three',type=Path,default=p.parent/'2027-01-02-mixed-two-pin-total-three')
v=arg.parse_args()
def sh(x):return hashlib.sha256(x).hexdigest()
def read(q,h):
 b=q.read_bytes();assert sh(b)==h,(q,sh(b));return b
base=read(v.base/'verify.py','5b133f593fedf951c651a8a906432e7b19371e9a54afc2c6a43e4d0f40e0ba41');read(v.base/'enumerate.cpp','e612958b5ab829deb3fd644b074e343a8cbb53d1f7e56723a130a462892b4671')
sys.argv=[sys.argv[0],'--atlas',str(v.atlas.resolve())]
spec=importlib.util.spec_from_file_location('up',v.base/'verify.py');o=importlib.util.module_from_spec(spec);spec.loader.exec_module(o)
rec,ft=o.named();lines=[str(len(o.reps))];cnt={}
for h in sorted(o.reps):
 rs=sorted(rec[h]);cnt[h]=len(rs)
 H=o.H[h];cap=[2-(o.D[i//8]>>(8+i%8)&1)-sum((m>>(i//8)&1)*(m>>(8+i%8)&1)for m in H)for i in range(64)]
 lines.append(' '.join(map(str,(h,len(rs),*H,*cap))))
 for r in rs:
  ts=sorted(ft[h][r]);lines.append(' '.join(map(str,(len(ts),*r))))
  for t in ts:lines.append(' '.join(map(str,(-1-r[0],-1-r[1],*t))))
raw=('\n'.join(lines)+'\n').encode();assert sh(raw)=='4b3cd6188d37aa84b0a880505b88fa48d381df0ace9a4f10d4044a1af0a506f5'
g=read(v.geometry/'geometry.cpp','2abddba2d9e94887430d30d1a96fbb6355814e8438c808b9a4a7656111668eb8');old=b'return more(n,G,K,F,nf,Z);';assert g.count(old)==1

with TemporaryDirectory()as td:
 w=Path(td);c=w/'propagate.cpp';c.write_bytes(g.replace(old,b'return 1;'))
 def compile(source,name):
  exe=w/name;subprocess.run(['g++','-std=c++17','-O2',str(source),str(c),'-o',str(exe)],check=True);return exe
 read(v.four/'pairs.cpp','7bfd77bbffe45b62c874cdbb8e3ed38f4489cfcca4d6ccecc7b2c54b2c1012a2')
 exe=compile(v.four/'pairs.cpp','paired')
 fast=subprocess.check_output([exe,'1'],input=raw)
 assert sh(fast)=='9913bbf69939cbabb6b05395c678ddace2f150a57a5e7a4439c3b8bd7c2a4567'
 def clq(ad,q,vs,h):
  if len(q)==3:yield (h,*q);return
  while len(q)+vs.bit_count()>=3:
   z=vs&-vs;vs^=z;i=z.bit_length()-1;yield from clq(ad,q+[i],vs&ad[i],h)
 Q=[];E={}
 for l in fast.splitlines():
  t=l.split()
  if t[0]==b'HOST':h,n=map(int,t[1:]);ad=[0]*n
  elif t[0]==b'END':Q.extend(clq(ad,[],(1<<n)-1,h))
  else:
   i,j,m=map(int,t);E[h,i,j]=m
   if m&510:ad[i]|=1<<j;ad[j]|=1<<i
 assert len(Q)==7475 and len(set(Q))==7475
 def plan(file,x):file.write_text(''.join(' '.join(map(str,t))+'\n'for t in x))

 s4=read(v.three/'four.cpp','74ec3d8a499f6d5bf5a478bbe57507b4e7c8398ac4cce43017e508765b81c002')
 def go(a,exe,digest,num):
  plan(w/'plan',a);out=subprocess.check_output([exe,w/'plan','3'],input=raw);assert sh(out)==digest,(sh(out),digest)
  r=[tuple(map(int,l.split())) for l in out.splitlines()];assert [x[:-1]for x in r]==a and all(x[-1]in(0,1)for x in r)
  a=[x[:-1]for x in r if x[-1]];assert len(a)==num;return a
 marker=b'int cnt=0;';assert g.count(marker)==1
 c.write_bytes(g.replace(marker,b'if(!revise())return 0;return 1; '+marker))
 a=go(Q,compile(v.three/'four.cpp','first'),'1df1ec384e56e75c618531266447d84fdd1155e3c5551f02d48b8b31c77e28f1',36)
 x=b'if(!possible(n,G,K,FS,k,Z))return false;';y=b'bool dumpboard=false;';assert s4.count(x)==1 and s4.count(y)==1
 w4=w/'high.cpp';w4.write_bytes(s4.replace(y,(p/'high.inc').read_bytes()+y).replace(x,b'if(!possible(n,G,K,FS,k,Z)||!completeH(n,G,K,FS,k,Z))return false;'))
 a=go(a,compile(w4,'high'),'b103a864a74d03938f23ae580fb39ddd744a619611ffc1ebbec26450e0414495',2);assert a==[(170,0,4,7),(170,4,7,17)]
 c.write_bytes(g);a=go(a,compile(v.three/'four.cpp','full'),'ca49a506ae3fd0d166f5ca5b8828451a6a035e92fa96097f221c5f90b5d13b67',0)
 print('PASS 243 hosts, 6400 records, 7475 triples -> 36 -> 2 -> 0')

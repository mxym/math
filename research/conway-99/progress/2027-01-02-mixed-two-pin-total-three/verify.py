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

def psd(t):
 a=[r[:]for r in t];alive=list(range(len(a)));den=1
 while alive:
  for i in alive:
   if a[i][i]<0 or a[i][i]==0 and any(a[i][j]for j in alive):return False
  i=next((i for i in alive if a[i][i]>0),None)
  if i is None:return True
  alive.remove(i);v=a[i][i]
  for j in alive:
   for k in alive:
    w=a[j][k]*v-a[j][i]*a[i][k];assert w%den==0;a[j][k]=w//den
  den=v
 return True
with TemporaryDirectory()as td:
 w=Path(td);c=w/'propagate.cpp';c.write_bytes(g.replace(old,b'return 1;'))
 def compile(source,name):
  exe=w/name;subprocess.run(['g++','-std=c++17','-O2',str(source),str(c),'-o',str(exe)],check=True);return exe
 read(v.four/'pairs.cpp','7bfd77bbffe45b62c874cdbb8e3ed38f4489cfcca4d6ccecc7b2c54b2c1012a2')
 exe=compile(v.four/'pairs.cpp','paired')
 fast=subprocess.check_output([exe,'1'],input=raw)
 assert sh(fast)=='9913bbf69939cbabb6b05395c678ddace2f150a57a5e7a4439c3b8bd7c2a4567'
 def clq(ad,q,vs,h):
  if len(q)==4:yield (h,*q);return
  while len(q)+vs.bit_count()>=4:
   z=vs&-vs;vs^=z;i=z.bit_length()-1;yield from clq(ad,q+[i],vs&ad[i],h)
 Q=[];E={}
 for l in fast.splitlines():
  t=l.split()
  if t[0]==b'HOST':h,n=map(int,t[1:]);ad=[0]*n
  elif t[0]==b'END':Q.extend(clq(ad,[],(1<<n)-1,h))
  else:
   i,j,m=map(int,t);E[h,i,j]=m
   if m&510:ad[i]|=1<<j;ad[j]|=1<<i
 assert len(Q)==2795 and len(set(Q))==2795
 def plan(file,x):file.write_text(''.join(' '.join(map(str,t))+'\n'for t in x))
 plan(w/'plan',Q);exe=compile(p/'four.cpp','joint');ans=subprocess.check_output([exe,w/'plan','4'],input=raw)
 assert sh(ans)=='4fcf43d02da0c756efa5072e9bf0f6b49e055149de6fd99b41a886c1a20b036a'
 keep=[];ls=[tuple(map(int,l.split()))for l in ans.splitlines()]
 assert [t[:-1]for t in ls]==Q and all(t[-1]in(0,1)for t in ls)
 keep=[t[:-1]for t in ls if t[-1]];assert len(keep)==5
 picks=read(v.four/'picks.txt','76ab4e3d872c66a0b415999fdadface2daad5a7dd2825a10cc1a86a05bd4a930')
 P={tuple(map(int,s.split()))for s in picks.splitlines()}
 tail=[t for t in keep if not any((t[0],j,i)in P for i,j in combinations(t[1:],2))]
 assert len(tail)==4 and {t[0] for t in tail}=={210}
 plan(w/'tail',tail)
 out=subprocess.check_output([exe,w/'tail','4','boards'],input=raw)
 assert sh(out)=='2828bac7864b266d78efab5645e46c21a35db33ca062a5422f82389fa7b0c278'
 z=(p/'masks.txt').read_text().splitlines();zpool=[int(x,16)for x in z[:-1]];ind=list(map(int,z[-1].split()));assert len(zpool)==29 and len(ind)==1228
 cts=[];q=0;done=0
 for l in out.splitlines():
  if not l.startswith(b'B '):
   *t,end=map(int,l.split());assert tuple(t)==tail[len(cts)] and end==0;cts.append(q);q=0;continue
  n,*v=map(int,l.split()[1:]);assert n==52 and len(v)==2*n+56
  G=v[:2*n:2];K=v[1:2*n:2];I=zpool[ind[done]];assert I>>n==0 and all(K[i]&I==I for i in range(n)if I>>i&1)
  ids=[v[2*n+14*i:2*n+14*i+14]for i in range(4)]
  f=[[int(j in b[:7])-int(j in b[7:])for j in range(n)]for b in ids];assert all(sum(a*b for a,b in zip(F,G))==4 for F,G in combinations(f,2))
  J=[i for i in range(n)if I>>i&1];s={i:sum(b[i]for b in f)for i in J}
  L=[[130*(27*(i==j)+1-9*((G[i]>>j)&1))-63*(13*sum(b[i]*b[j]for b in f)-2*s[i]*s[j])for j in J]for i in J]
  assert not psd(L);q+=1;done+=1
 assert cts==[324,256,324,324]and done==1228
 print('PASS',len(Q),len(keep),len(tail),cts,done,len(zpool),min(x.bit_count()for x in zpool),max(x.bit_count()for x in zpool))

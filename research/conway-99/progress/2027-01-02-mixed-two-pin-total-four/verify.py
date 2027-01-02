from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,hashlib,sys,importlib.util,argparse
from itertools import combinations
p=Path(__file__).resolve().parent
arg=argparse.ArgumentParser()
arg.add_argument('--base',type=Path,default=p.parent/'2027-01-02-orthogonal-fano-ordinary-two')
arg.add_argument('--atlas',type=Path,default=p.parent/'2027-01-02-mixed-path-four-one-orbit')
arg.add_argument('--geometry',type=Path,default=p.parent/'2027-01-02-mixed-path-four-unique-ordinary')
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
P=[tuple(map(int,s.split()))for s in (p/'picks.txt').read_text().splitlines()];assert len(P)==len(set(P))==48
with TemporaryDirectory()as td:
 w=Path(td);progs=[]
 for name,source in [('fast',g.replace(old,b'return 1;')),('full',g)]:
  c=w/(name+'.cpp');c.write_bytes(source);exe=w/name
  subprocess.run(['g++','-O2','-std=c++17',str(p/'pairs.cpp'),str(c),'-o',str(exe)],check=True);progs.append(exe)
 fast=subprocess.check_output([progs[0],'1'],input=raw)
 assert sh(fast)=='9913bbf69939cbabb6b05395c678ddace2f150a57a5e7a4439c3b8bd7c2a4567'
 closed=subprocess.check_output([progs[1],'1',str(p/'picks.txt')],input=raw)
 def parse(text):
  allg={};h=None
  for line in text.splitlines():
   t=line.split()
   if t[0]==b'HOST':
    assert h is None;h,n=map(int,t[1:]);assert h in cnt and n==cnt[h] and h not in allg;e={}
   elif t[0]==b'END':
    assert h==int(t[1]);allg[h]=e;h=None
   else:
    i,j,m=map(int,t);assert h is not None and 0<=j<i<cnt[h] and 0<m<512 and (i,j)not in e;e[i,j]=m
  assert h is None;return allg
 E=parse(fast);C=parse(closed);assert set(E)==set(cnt)and set(C)=={h for h,i,j in P}
 assert not any(C.values());assert all((i,j)in E[h] for h,i,j in P)
 total=0;leased=set(P)
 def walk(h,q,possible):
  global total
  if len(q)==5:
   total+=1;assert any((h,j,i)in leased for i,j in combinations(q,2));return
  while len(q)+possible.bit_count()>=5:
   z=possible&-possible;possible^=z;i=z.bit_length()-1;walk(h,q+[i],possible&adj[i])
 for h,es in E.items():
  adj=[0]*cnt[h]
  for i,j in es:adj[i]|=1<<j;adj[j]|=1<<i
  walk(h,[],(1<<cnt[h])-1)
 assert total==1202
 print('PASS',len(E),sum(cnt.values()),total,len(P),sum(map(len,C.values())))

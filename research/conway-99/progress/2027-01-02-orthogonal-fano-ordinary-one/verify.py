from itertools import combinations,product,permutations
from pathlib import Path
from collections import Counter,defaultdict
from tempfile import TemporaryDirectory
import argparse,hashlib,subprocess,sys,importlib.util
p=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--source',type=Path,default=p.parent/'2027-01-02-orthogonal-fano-ordinary-two');ap.add_argument('--atlas',type=Path,default=p.parent/'2027-01-02-mixed-path-four-one-orbit')
ap.add_argument("--geometry",type=Path,default=p.parent/"2027-01-02-mixed-path-four-unique-ordinary");args=ap.parse_args();src=args.source.resolve();sys.argv=[sys.argv[0],'--atlas',str(args.atlas.resolve())]
for f,key in [('verify.py','5b133f593fedf951c651a8a906432e7b19371e9a54afc2c6a43e4d0f40e0ba41'),('enumerate.cpp','e612958b5ab829deb3fd644b074e343a8cbb53d1f7e56723a130a462892b4671')]:
 assert hashlib.sha256((src/f).read_bytes()).hexdigest()==key
spec=importlib.util.spec_from_file_location('upstream',src/'verify.py');o=importlib.util.module_from_spec(spec);spec.loader.exec_module(o)

import itertools,ctypes as ct
D,H,F=o.D,o.H,o.F
def align(t,u,cap):
 # common physical site IDs; negative trace keys encode a particular D vertex
 tbl=[(i,j)for i in range(14)for j in range(14)if t[i]==u[j]]
 pools=[[z for z in tbl if (z[0]>=7,z[1]>=7)==ss] for ss in itertools.product((False,True),repeat=2)]
 counts=Counter(t+u)
 for select in itertools.product(*pools):
  ii,jj=zip(*select)
  if len(set(ii))!=4 or len(set(jj))!=4:continue
  spend=Counter(t[i]for i in ii)
  if any(n-spend[v]>cap[v]for v,n in counts.items()):continue
  if any((F[i]>>j&1)!=(F[k]>>l&1) for (i,k),(j,l)in itertools.combinations(select,2)):continue
  yield dict((j,i)for i,j in select)
def boards(t,u,cap,hl):
 for matches in align(t,u,cap):
  loc={-(i+1):i for i in range(16)};loc.update({v:i+16 for i,v in enumerate(hl)});B=[D[i]for i in range(16)]+list(hl)
  ids=list(range(24));ms=[0]*16+list(hl);new=[]
  for w,ft in enumerate((t,u)):
   v=[]
   for j,col in enumerate(ft):
    if col in loc:idx=loc[col]
    elif w and j in matches:idx=new[0][matches[j]]
    else:idx=len(ms);ms.append(col);B.append(col)
    v.append(idx)
   new.append(v)
  for i in range(16,len(B)):
   for j in o.bits(ms[i]):B[j]|=1<<i
  for v in new:
   for a,i in enumerate(v):
    B[i]|=o.bit(v[l]for l in o.bits(F[a]))
  n=len(B);ss=[o.bit(q)for q in new];sh=[o.bit(q[:7])for q in new]
  if any((B[i]&((1<<16)-1))!=ms[i]for i in range(16,n)):continue
  if any(B[i]&0xff0000 for i in range(16,24)):continue
  if any(B[i]&s!=o.bit(v[j]for j in o.bits(F[x]))for s,v in zip(ss,new)for x,i in enumerate(v)):continue
  if any((B[i]&B[j]).bit_count()>2-(B[i]>>j&1)for i in range(n)for j in range(i)):continue
  if any((B[i]&a).bit_count()>1 for s,pp in zip(ss,sh)for a in (pp,s^pp)for i in range(n)if not(s>>i&1)):continue
  yield B,ms,new

def run():
 geom=args.geometry.resolve()/'geometry.cpp'
 assert hashlib.sha256(geom.read_bytes()).hexdigest()=='2abddba2d9e94887430d30d1a96fbb6355814e8438c808b9a4a7656111668eb8'
 gr,full=o.named();assert sum(map(len,gr.values()))==6400
 with TemporaryDirectory()as w:
  so=Path(w)/'geo.so';subprocess.run(['g++','-std=c++17','-O2','-shared','-fPIC',str(geom),'-o',str(so)],check=True);lib=ct.CDLL(str(so))
  U=ct.c_uint64;I=ct.c_int
  stat=[0]*5;digest=hashlib.sha256()
  for h in sorted(o.reps):
   cap=[2-(D[i//8]>>(8+i%8)&1)-sum((b>>(i//8)&1)*(b>>(8+i%8)&1)for b in H[h])for i in range(64)]
   one=o.bit(i for i,v in enumerate(cap)if v==1);cs={-(i+1):1 for i in range(16)}|{z:1 for z in H[h]}|{1<<(i//8)|1<<(8+i%8):d for i,d in enumerate(cap)}|{0:11}
   rs=sorted(gr[h]);f=list(map(o.cells,rs))
   for i,j in itertools.combinations(range(len(rs)),2):
    if not o.mayjoin(f[i],f[j],one):continue
    stat[0]+=1;exact=set()
    for t,u in itertools.product(full[h][rs[i]],full[h][rs[j]]):
     stat[1]+=1
     tt=tuple(-(z+1)for z in rs[i][:2])+t;uu=tuple(-(z+1)for z in rs[j][:2])+u
     for b,m,v in boards(tt,uu,cs,H[h]):
      exact.add((tuple(b),tuple(m),tuple(map(tuple,v))))
    if exact:stat[2]+=1
    for b,m,v in sorted(exact):
     stat[3]+=1;n=len(b);digest.update((' '.join(map(str,(h,i,j,n,*b,*m,*v[0],*v[1])))+'\n').encode())
     masks=[(1<<n)-1 if i<16 else 0xffffff if i<24 else 65535 for i in range(n)]
     for q in v:
      s=o.bit(q)
      for t in q:masks[t]|=s
     fs=[o.bit(a)for q in v for a in (q[:7],q[7:])]
     ok=lib.possible(n,(U*n)(*b),(U*n)(*masks),(U*4)(*fs),2,(I*4)(0,0,0,0))
     if ok:stat[4]+=1
  assert tuple(stat)==(2574,313214,1294,11968,0),stat
  assert digest.hexdigest()=='467b9e7a94ddfb9e0aafa1cd07a02e92be877e9b3346d92a73ca089e36b1cb46',digest.hexdigest()
  print('PASS',stat,digest.hexdigest())
if __name__=='__main__':run()

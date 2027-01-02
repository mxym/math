"""Full covers, with all integer dual multipliers read from a compact receipt."""
import argparse,base64,hashlib,itertools,json,lzma,os,shutil,subprocess,sys
from pathlib import Path
from tempfile import TemporaryDirectory
p=Path(__file__).resolve().parent
d=argparse.ArgumentParser()
d.add_argument('--atlas',type=Path,default=p.parent/'2027-01-02-mixed-path-four-one-orbit')
d.add_argument('--geometric',type=Path,default=p.parent/'2027-01-02-mixed-path-four-unique-ordinary')
d.add_argument('--up',type=Path,default=p.parent/'2027-01-02-mixed-two-pin-isolated-receipt')
d.add_argument('--front-only',action='store_true')
args=d.parse_args()
def h(a):return hashlib.sha256(a).hexdigest()
def read(digest,path):
 b=path.read_bytes();assert h(b)==digest,(path,h(b));return b
up,gm=args.atlas.resolve(),args.geometric.resolve()
read('e5fb281c50620e9704663d2414c2a6ae31b3d3eb75b05e6fca46df974d9bddbb',up/'atlas.py')
read('7ee0101f5b600999e66ac2d4e4f48a1acf491941dd2d407191810748dae297eb',up/'layer.py')
for name,key in [('project3.cpp','e25df8c8f9c9af56bb8bd7dbf4b7d5a60929697a5838963181983439052f3e29'),('prune.inc','50a02f0e5ba138c4afc48f8d9b3fc1ff3dae0fb27f980cc5c5ce1622f8e43a99'),('emitlp.cpp','8536c897219d05174d09ae74fc6e440623455585f406aa7c26a5a41f710c064f')]:read(key,args.up/name)
geom=read('2abddba2d9e94887430d30d1a96fbb6355814e8438c808b9a4a7656111668eb8',gm/'geometry.cpp')
sys.path.insert(0,str(up))
from atlas import graph,bit,autos
from layer import hist
D=graph([43,86,89,101,149,172,178,202]);F=graph([bit((i+j)%7 for j in (0,1,2,4)) for i in range(7)])
R=hist(D);A=autos(D);B=autos(F)
assert (len(R),len(A),len(B))==(1820,8,168)
fixed=[u for u in B if u[:2]==(0,1)]
assert fixed==[(0,1,2,3,4,5,6,7,8,9,10,11,12,13),(0,1,4,3,2,6,5,7,9,8,12,11,10,13),(0,1,5,3,6,2,4,11,8,9,12,7,10,13),(0,1,6,3,5,4,2,11,9,8,10,7,12,13)]
assert len({(u[0],u[1])for u in B})==42
M=sorted({min((u[i],u[j])for u in A)for i in range(8) for j in range(8,16)if not D[i]>>j&1})
assert M==[(0,10),(0,12),(0,14),(0,15)]
rr=[(k,x,y,*a) for x,y in M for k,(a,b) in enumerate(R)]
src=('\n'.join(' '.join(str(t) for t in r)for r in [D,F,[len(rr)],*rr])+'\n').encode()
assert h(src)=='be4c9f2c934e82f9235295440ffa1ba6c43fd043833c4d898cd4ec57637a8742'
rr=[r for r in rr if r[2]==15];assert len(rr)==1820
src=('\n'.join(' '.join(map(str,r))for r in [D,F,[len(rr)],*rr])+'\n').encode()
def vread(buf,k):
 v=q=0
 while True:
  w=buf[k];k+=1;v|=(w&127)<<q
  if w<128:return v,k
  q+=7
def prove(archive,live,exe):
 buf=lzma.decompress(base64.b85decode(archive));k=0
 short=terms=0;mind=None;ordered=[]
 for i,line in enumerate(live.splitlines(keepends=True)):
  raw=subprocess.check_output([exe],input=line);ordered.append(hashlib.sha256(raw).digest())
  r=raw.splitlines();tag,l,q,n=r[0].split();l,q,n=map(int,(l,q,n));assert tag==b'ROWS' and len(r)==1+l+q
  ub=[int(x.split()[1])for x in r[1:1+l]];aa=[0]*l;b=0
  count,k=vread(buf,k);last=-1;terms+=count
  for _ in range(count):
   delta,k=vread(buf,k);j=last+1+delta;last=j;v,k=vread(buf,k);z=-(v+1)//2 if v&1 else v//2
   assert z and 0<=j<q;s=list(map(int,r[1+l+j].split()));assert len(s)%2
   b+=z*s[0]
   for c,t in zip(s[1::2],s[2::2]):aa[c]+=t*z
  gap=b-sum(max(v,0)*u for v,u in zip(aa,ub));assert gap>0,(i,gap)
  mind=gap if mind is None else min(mind,gap);short+=count<=20
  if (i+1)%200==0:print('CHECKED',i+1,flush=True)
 assert k==len(buf)
 return terms,mind,short,h(b''.join(ordered))
with TemporaryDirectory()as td:
 w=Path(td);(w/'front.cpp').write_bytes(geom+(p/'front.cpp').read_bytes())
 for name in ('prune.inc','emitlp.cpp'):(w/name).write_bytes((args.up/name).read_bytes())
 (w/'project3.cpp').write_bytes((args.up/'project3.cpp').read_bytes()+(p/'partial.cpp').read_bytes())
 def c(*a):subprocess.run(['g++','-O2','-std=c++17',*a],check=True,cwd=w)
 c('-shared','-fPIC','project3.cpp','-Wl,-l:liblapack.so.3','-o','project3.so')
 c('front.cpp','-L.','-Wl,-rpath,$ORIGIN','-Wl,-l:project3.so','-o','front')
 assert h((w/'front.cpp').read_bytes())=='ff0c618e5a9bb26a6f1b36613b9a8647ca4286c34b653954d533ea4f32dae340'
 out=subprocess.run([w/'front','emit'],input=src,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True,env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'})
 print(out.stderr.decode(),end='',flush=True);lines=out.stderr.decode().splitlines()
 assert lines[-2:]==['CENSUS 315 4 0 300 6482 1916 3236 76 136 3186 1715 0 0 0', 'RESULT 1820 15792 7808 0 13448 13448 1208 302 162']
 live=out.stdout;assert h(live)=='7211d2a076645e362cfc9fb288687d2b0ebbb756e22e3a6893abcfbf411417e3' and len(live.splitlines())==315
 if args.front_only: print('Front only: 315 retained, not an exclusion.');sys.exit(0)
 c('emitlp.cpp','-Wl,-l:liblapack.so.3','-o','emitlp')
 archive=''.join(t.read_text().strip()for t in sorted(p.glob('price-*.txt')))
 got=prove(archive,live,w/'emitlp');assert got==(146080, 1, 0, 'e3a57d617dcde5bae67d820c23577a2c035196b6d40a27ec2269b11f4163cdfe'),got
 print('PASS 315 exact row prices',*got)

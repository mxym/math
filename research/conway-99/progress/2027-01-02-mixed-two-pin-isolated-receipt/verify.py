"""Full covers, with all integer dual multipliers read from a compact receipt."""
import argparse,base64,hashlib,itertools,json,lzma,os,shutil,subprocess,sys
from pathlib import Path
from tempfile import TemporaryDirectory
p=Path(__file__).resolve().parent
d=argparse.ArgumentParser()
d.add_argument('--atlas',type=Path,default=p.parent/'2027-01-02-mixed-path-four-one-orbit')
d.add_argument('--geometric',type=Path,default=p.parent/'2027-01-02-mixed-path-four-unique-ordinary')
d.add_argument('--front-only',action='store_true')
args=d.parse_args()
def h(a):return hashlib.sha256(a).hexdigest()
def read(digest,path):
 b=path.read_bytes();assert h(b)==digest,(path,h(b));return b
up,gm=args.atlas.resolve(),args.geometric.resolve()
read('e5fb281c50620e9704663d2414c2a6ae31b3d3eb75b05e6fca46df974d9bddbb',up/'atlas.py')
read('7ee0101f5b600999e66ac2d4e4f48a1acf491941dd2d407191810748dae297eb',up/'layer.py')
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
 for name in ('project3.cpp','prune.inc','emitlp.cpp'):(w/name).write_bytes((p/name).read_bytes())
 def c(*a):subprocess.run(['g++','-O2','-std=c++17',*a],check=True,cwd=w)
 c('-shared','-fPIC','project3.cpp','-Wl,-l:liblapack.so.3','-o','project3.so')
 c('front.cpp','-L.','-Wl,-rpath,$ORIGIN','-Wl,-l:project3.so','-o','front')
 assert h((w/'front.cpp').read_bytes())=='432286894e74bf1cd581b118f84edc58b3556e8bf8d60a92f5237452d4a3eeb9'
 out=subprocess.run([w/'front','emit'],input=src,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True,env={**os.environ,'BOTH':'1','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'})
 print(out.stderr.decode(),end='',flush=True);lines=out.stderr.decode().splitlines()
 assert lines[-2:]==['CENSUS 1146 93902 0 379 7993 1629 2575 16 205 1173 1930 0 0 0','RESULT 7280 167972 66360 0 812548 812548 214284 1412 626']
 live=out.stdout;assert h(live)=='ea793cc1bc20e3d37b1fa6892c131d78d9da05782420e23daa233bc18b9a2ed3' and len(live.splitlines())==1146
 if args.front_only: print('Front only: 1146 retained, not an exclusion.');sys.exit(0)
 c('emitlp.cpp','-Wl,-l:liblapack.so.3','-o','emitlp')
 archive=''.join(t.read_text().strip()for t in sorted(p.glob('price-*.txt')))
 got=prove(archive,live,w/'emitlp');assert got==(410409,1,185,'1607496c2bba9033cd7dab8f9ed0a0c89a740de84d7d709a05c3a47e3bb34abe'),got
 print('PASS 1146 exact row prices',*got)

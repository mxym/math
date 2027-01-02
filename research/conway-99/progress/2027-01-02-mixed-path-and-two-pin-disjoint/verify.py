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

rec,ft=o.named()
path=read(v.geometry/'verify.py','089ad989f829cbb3ba1158ab1b6ea792abb29357d5ffb015d06b8d820920b13d')
sys.argv=[sys.argv[0],str(v.atlas.resolve())]
spec=importlib.util.spec_from_file_location('pathsource',v.geometry/'verify.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
regs,paths=g.data();assert g.Foo==o.F and g.D==o.D
from collections import defaultdict
tr=defaultdict(set)
for h,lsl in paths.items():
 h0,auto=o.trans[h]
 for pin,f in lsl:
  for a in auto:
   t=[None]*14
   for j,i in enumerate(g.order):
    w=f[j];t[i]=-(a[w-65536]+1)if w>=65536 else o.rem(a,w)
   tr[h0].add(tuple(t))
lines=[str(len(o.reps))];cnt={}
for h in sorted(o.reps):
 aset=sorted({(-x-1,-y-1,*t)for r in ft[h]for x,y in [r[:2]] for t in ft[h][r]});bset=sorted(tr[h])
 H=o.H[h];cap=[2-(o.D[i//8]>>(8+i%8)&1)-sum((m>>(i//8)&1)*(m>>(8+i%8)&1)for m in H)for i in range(64)]
 lines.append(' '.join(map(str,(h,len(aset),len(bset),*H,*cap))));cnt[h]=len(aset),len(bset)
 for t in (*aset,*bset):lines.append(' '.join(map(str,t)))
raw=('\n'.join(lines)+'\n').encode()
assert sh(raw)=='27a1cfe5273e5415f66e82207c3315d9a13c0e437332abdb790277166cc18f87'
read(v.geometry/'geometry.cpp','2abddba2d9e94887430d30d1a96fbb6355814e8438c808b9a4a7656111668eb8')
with TemporaryDirectory()as td:
 exe=Path(td)/'cross'
 subprocess.run(['g++','-std=c++17','-O2',str(v.geometry/'geometry.cpp'),str(p/'cross.cpp'),'-o',str(exe)],check=True)
 ans=subprocess.check_output([exe,'1'],input=raw).decode().splitlines()
 total=0;assert len(ans)==len(cnt)==243
 for h,line in zip(sorted(cnt),ans):
  tag,*row=line.split();a,b=cnt[h];total+=a*b;assert tag=='HOST'and list(map(int,row))==[h,a,b,0,total],(h,line)
 assert total==881101
 print('PASS',len(cnt),total,'all nine sign-cell patterns, zero compatible A2/P4 pairs')

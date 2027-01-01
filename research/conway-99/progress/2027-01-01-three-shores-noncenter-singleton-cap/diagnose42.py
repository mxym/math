"""Optional reproduction of the architecture-dependent node count. Not a certificate input."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as S,sys,hashlib
if len(sys.argv)!=2:raise SystemExit('use: python3 -IB diagnose42.py prepared-workdir')
w=Path(sys.argv[1]).resolve();H=lambda x:hashlib.sha256(x).hexdigest()
r=(w/'roots').read_bytes()
assert H(r)=='93ef4ba1e7a9a7716d0bfc51b95215bd8b7bca4f11a4914502d83f0f9c876db0'
j42=r.splitlines(keepends=True)[42*32:43*32]
b,=[a for a in j42 if H(a)=='c01dcec3857d670f3e54f08bd6bbbc69ba2e7964f726b8b2f56563181b056c15']
src=(w/'capLgram.cpp').read_text();at='vector<int> ord(VData.size());'
diag=r'''for(int d=0;d<2;d++){auto &P=smallproj[d];unsigned long long h=0;for(int i=0;i<P.t;i++)for(int j=0;j<P.t;j++)h=1000003*h+(unsigned long long)P.N[i][j];cerr<<"AN "<<d<<" scale "<<P.D<<" N-check "<<h<<"\n";}
long long nc[]={0,0,0,0};for(int i=0;i<(int)fine.size();i++)for(int j=0;j<i;j++)nc[pairOK[i][j]]++;cerr<<"FINE "<<fine.size()<<" PAIR "<<nc[0]<<' '<<nc[1]<<' '<<nc[2]<<' '<<nc[3]<<'\n';'''
assert src.count(at)==1
with TemporaryDirectory() as t:
 t=Path(t);p=t/'diagnose.cpp';p.write_text(src.replace(at,diag+at))
 for tag,f in [('native',['-march=native']),('native-no-contract',['-march=native','-ffp-contract=off']),('generic',[])]:
  exe=t/tag;S.run(['g++','-O3','-std=c++17',*f,'-I',str(w),str(p),'-o',str(exe)],check=True)
  a=S.run([str(exe),'500000','all'],input=b,capture_output=True,check=True)
  z=a.stderr.decode().splitlines()
  assert not a.stdout and z[-1].split()[:4]==['END','1','0','0'],('not closed',tag,z)
  print(tag,*z,sep='\n',flush=True)


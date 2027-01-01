"""Regenerate the physical near pair and check all integer witnesses. No LP solver."""
from pathlib import Path
import os,sys,argparse,subprocess,shutil,tempfile,json,gzip,base64,hashlib,ctypes.util
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
import core,ports
import numpy as np
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def price(F,K,raw,p):
 ofs=np.arange(39);m=np.array(raw,dtype=np.int64);V=(m[:,None]>>ofs)&1;A=(np.array(K,dtype=np.int64)[:,None]>>ofs)&1
 eq=[];le=[]
 def e(w,r):eq.append((w,int(r)))
 def u(w,r):le.append((w,int(r)))
 e(np.ones(len(raw),dtype=np.int64),60)
 assert len(raw)==len(set(raw)) and min(v.bit_count()for v in raw)>=3
 for i in range(2,39):
  e(V[:,i],14-A[i].sum())
  for j in range(2,i):
   k=int(2-A[i,j]-A[i]@A[j]);s=V[:,i]*V[:,j]
   if k or s.any():e(s,k)
 for f in F:
  f=np.r_[np.array(f),np.zeros(13,dtype=np.int64)];he=V[:,f>0].sum(1);ht=A[:,f>0].sum(1);ht[f!=0]=-1
  assert np.array_equal(he,V[:,f<0].sum(1))
  hi=he==2;bl=he==0;e(hi,8-int(sum(ht==2)));e(bl,11-int(sum(ht==0)))
  for i in range(39):
   D=V[:,i]*hi;B=V[:,i]*bl;a=int(A[i,ht==2].sum());b=int(A[i,ht==0].sum());q=ht[i]
   if q<0:e(D,2-a)
   else:u(D,(5,3,0)[q]-a);u(B,(3,4,4)[q]-b);e(D-B,(2,-1,-4)[q]-a+b)
 w=np.zeros(len(raw),dtype=np.int64);r=0;z,gap=p;rows=eq+le
 assert len(z)==len({i for i,c in z}) and sum(abs(c)for i,c in z)<10**10
 for i,c in z:
  assert 0<=i<len(rows)and (i<len(eq)or c>=0)
  a,b=rows[i];w+=c*a;r+=c*b
 assert int(np.minimum(w,0).sum())-r==gap>0
 return gap
def go(out):
 os.chdir(out);cov=core.make();assert len(cov)==144
 cc=os.environ.get('CXX','g++')
 for s in ['near26save','near26mask','near39full','nearcanon39','near39sarc']:
  cmd=[cc,'-O3','-std=c++17',str(here/(s+'.cpp')),'-o',s]
  if s=='near39sarc':
   for lib in ('lapack','blas'):
    soname=ctypes.util.find_library(lib);assert soname
    cmd.append('-l:'+soname if soname.startswith('lib')and'.so'in soname else '-l'+lib)
  subprocess.run(cmd,check=True)
 def run(app,ain,output,args=()):
  with open(ain,'rb')as fi,open(output,'wb')as fo:
   v=subprocess.run(['./'+app,*args],stdin=fi,stdout=fo,stderr=subprocess.PIPE,check=True)
  return v.stderr.decode()
 run('near26save','near26hosts.raw','near26.complete')
 lines=Path('near26.complete').read_text().splitlines();summ=[l.split()for l in lines if not l.startswith('CORE ')]
 assert len(summ)==144 and [int(r[0])for r in summ]==list(range(144))and all(r[5:7]==['cap','0']for r in summ)
 assert sum(int(r[2])for r in summ)==20213 and sum(int(r[4])for r in summ)==971
 core.canon26(cov)
 run('near26mask','/dev/null','near26masks.raw')
 hist={};tot=0
 with open('ports.raw','w')as o:
  for i,h,j,K,ms,F in core.blocks():
   for p in ports.meet(K,ms,F):
    print(json.dumps([i,h,j,p],separators=(',',':')),file=o);tot+=1;hist[i]=hist.get(i,0)+1
 assert hist=={49:16,57:16,234:16,238:16} and tot==64
 print('Physical support 48 slots -> 6 roles; 144 glues, 20213 nodes -> 971; joint rare ports',hist,flush=True)
 run('near39full','ports.raw','complete39.raw')
 assert sha('complete39.raw')=='7a737e4f3f19cbefe0fe74f8c05383dc3ea5b63ac4422ab2c3b7c94cf3a0fb56'
 run('nearcanon39','complete39.raw','canonical39.raw')
 assert sha('canonical39.raw')=='1a0d94d5ee1bcccc57fb473665815ebe0472aec4b3cd101116090142b3ce7d1f'
 print('All 8746 complete 39-site boards -> 2331 explicit physical orbits.',flush=True)
 run('near39sarc','canonical39.raw','columns.raw',('100000','1','emit'))
 cs=[p for f in sorted((here/'banks').glob('*.b85'))for p in json.loads(gzip.decompress(base64.b85decode(f.read_bytes())))]
 assert [i for i,p in cs]==list(range(75))
 assert sha('columns.raw')=='e646a2aad08e73552550840bb4624ba83170d969a8353191a665756de78b33a5'
 gap=[];F=core.fieldrows()
 with open('columns.raw')as zz:
  for rid,p in cs:
   i,h,s,u,*K=map(int,next(zz).split());sh,*ms=next(zz).split();assert sh=='COL'and len(K)==39
   gap.append(price(F[h],K,list(map(int,ms)),p))
  assert not zz.read()
 print('PASS: 2331 -> 75 -> 0; strict integer terminal min gap',min(gap),flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--workdir',type=Path);a=ap.parse_args()
 if a.workdir:a.workdir.mkdir(parents=True,exist_ok=True);go(a.workdir.resolve())
 else:
  with tempfile.TemporaryDirectory()as t:go(t)

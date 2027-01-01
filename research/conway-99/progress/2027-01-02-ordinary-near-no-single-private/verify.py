"""All 39-site boards with one marked one-isolate role. No solver, no external data."""
from pathlib import Path
import os,sys,argparse,subprocess,hashlib,json,itertools,collections,tempfile,ctypes.util
import numpy as np
here=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def realfilter(inp,out):
 n=s=0
 with open(inp)as f,open(out,'w')as g:
  while ls:=list(itertools.islice(f,64)):
   K=np.array([list(map(int,l.split()[4:]))for l in ls],dtype=np.int64)
   M=1+27*np.eye(39,dtype=np.int64)[None,:,:]-9*((K[:,:,None]>>np.arange(39))&1)
   ev,X=np.linalg.eigh(M.astype(float));w=np.rint(20000*X[:,:,0]).astype(np.int64)
   assert np.max(np.abs(w))<=20001
   q=np.einsum('ij,ijk,ik->i',w,M,w)
   for l,kill in zip(ls,(ev[:,0]<-1e-6)&(q<0)):
    n+=1
    if not kill:g.write(l);s+=1
 return n,s
def main(t,cap,pr):
 os.chdir(t);sys.path.insert(0,str(cap));sys.path.insert(0,str(pr));import core,allports
 cov=core.make();assert len(cov)==144
 roles=[sum(not(core.A[j]&sum(1<<u for u in spec))for j in priv) for spec,_ff,priv in core.D.values()]
 assert roles==[1,0,1,2,2,2]
 cc=os.environ.get('CXX','g++')
 def run(s,inn,out,args=()):
  with open(inn,'rb')as fi,open(out,'wb')as fo:
   r=subprocess.run([str(t/s),*args],stdin=fi,stdout=fo,stderr=subprocess.PIPE,check=True)
  return r.stderr.decode()
 for s in ('near26save','near26mask','near39full','nearcanon39','search'):
  src=(here if s=='search'else cap)/(s+'.cpp');cmd=[cc,'-O3','-std=c++17',str(src),'-o',s]
  if s=='search':
   for l in ('lapack','blas'):
    z=ctypes.util.find_library(l);assert z;cmd.append('-l:'+z if z.startswith('lib')and'.so'in z else '-l'+l)
  subprocess.run(cmd,check=True)
 run('near26save','near26hosts.raw','near26.complete');core.canon26(cov);run('near26mask','/dev/null','near26masks.raw')
 assert sha('near26.complete')=='e9af956352e4fe606eb0db86caa74250bea4e60505eed8f841cc31339585535e'
 n=p=0
 with open('ports.raw','w')as o:
  for i,h,j,K,ms,F in core.blocks():
   if (roles[h//24]==1)==(roles[h//4%6]==1):continue
   n+=1
   for a in allports.meet(K,ms):
    p+=1;print(json.dumps([i,h,j,a],separators=(',',':')),file=o)
 print('Exactly one marked role: 26-site boards',n,'complete port lists',p,flush=True)
 st=run('near39full','ports.raw','complete39.raw');print(st.splitlines()[-1],flush=True)
 st=run('nearcanon39','complete39.raw','canonical39.raw');print(st.splitlines()[-1],flush=True)
 assert sha('canonical39.raw')=='9b1caa018fa0d7fc648ea2c4eb140348006ae505fc3a2c0a027fb1f570d37eb1'
 n,s=realfilter('canonical39.raw','positive.raw');assert (n,s)==(21405,7009)
 assert sha('positive.raw')=='2b6c05f917d9731f940c457e93257481138597fd8a9a3b8a63269972b6212179'
 print('Integer negative directions:',n,'->',s,flush=True)
 a=run('search','positive.raw','keep.raw',('999999','1','300'));assert a.splitlines()[-1]=='TOTAL 7009 good 42'
 assert sha('keep.raw')=='73c046beeba6dbcda7d25d17ac13a69baf30dc99194ef7de281ed071d685ef4e'
 print('Joint integer census:',a.splitlines()[-1],flush=True)
 b=run('search','keep.raw','last.raw',('999999','1','7500'));assert b.splitlines()[-1]=='TOTAL 42 good 0'and Path('last.raw').read_bytes()==b''
 print('PASS: all 42 hard boards excluded, no unresolved cases.',flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--cap',type=Path,default=here.parent/'2027-01-02-ordinary-near-cap-split');a.add_argument('--private',type=Path,default=here.parent/'2027-01-02-ordinary-near-private-site');a.add_argument('--workdir',type=Path);x=a.parse_args();cap=x.cap.resolve();pr=x.private.resolve()
 if x.workdir:
  w=x.workdir.resolve();w.mkdir(parents=True,exist_ok=True);main(w,cap,pr)
 else:
  with tempfile.TemporaryDirectory()as w:main(Path(w),cap,pr)

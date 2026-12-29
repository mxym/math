from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys,base64,zlib,json,hashlib
import numpy as np
R=Path(__file__).resolve().parent
def pack(s):h,l=s.split(':');return (int(h,16)<<64)+int(l,16)
def decode(path):
 F={}
 with open(path)as r:
  while x:=r.readline():
   z,n=map(int,x.split());f=[]
   for j in range(4):q,*a=map(int,r.readline().split());assert len(a)==99;f.append(a)
   F[z]=np.array(f,dtype=np.int64)
   for _ in range(99+2*n):assert r.readline()
 return F
def main(out,front,cert):
 fs=decode(front);cost={k:(z,i,sz,co,gap) for k,z,i,sz,co,gap in cert};seen=set()
 assert len(cost)==len(cert)==206
 w0=((np.arange(4096,dtype=np.int64)[:,None]>>np.arange(12))&1).astype(np.int64)
 cols=0;gl=[];cores=0
 for line in open(out):
  v=line.split();key=hashlib.sha256((' '.join([v[1]]+v[3:])).encode()).hexdigest();z,ix,sz,co,gap=cost[key]
  assert int(v[1])==z and key not in seen;seen.add(key)
  A=np.array([[(pack(k)>>j)&1 for j in range(99)]for k in v[3:]],dtype=np.int64);L,H=A[::2],A[1::2];assert not (L>H).any() and (L==L.T).all() and (H==H.T).all()
  f=fs[z];I=np.r_[np.arange(15),np.flatnonzero(f[ix,15:])+15];O=np.asarray([i for i in range(99)if i not in I]);C=np.zeros(99,dtype=np.int64);C[[0,15,59]]=1
  assert len(I)==27 and len(O)==72 and (L[I[:,None],I]==H[I[:,None],I]).all()
  V=L[I[:,None],I];aa,bb=np.triu_indices(27,1)
  target=np.concatenate((np.ones(72,dtype=np.int64),14-V.sum(1),2-V[aa,bb]-(V@V.T)[aa,bb],*[-2-4*u[I]-V@u[I] for u in f],4-4*C[I]-V@C[I],[22-C[I].sum()]))
  c=np.zeros(len(target),dtype=np.int64)
  for j,y in co:assert not c[j] and 0<abs(y)<10**9;c[j]=y
  assert len(target)<1000 and np.max(np.abs(target))<100 and -int(c@target)==gap>0
  deg=c[72:99];pair=c[99:450];wc=c[450:558].reshape(4,27);cc=c[558:585];assert len(c)==586
  for k,vtx in enumerate(O):
   w=w0[((w0>=L[vtx,I[15:]]) & (w0<=H[vtx,I[15:]])).all(1)]
   w=np.c_[np.tile(L[vtx,:15],(len(w),1)),w];w=w[w@f[ix,I]==-2-4*f[ix,vtx]]
   w=w[(w@V.T<=2-w).all(1)]
   # 27-site row is a physically allowed local candidate; no floating spectra are used.
   cnt=0
   for h in ((0,) if f[0,vtx] or f[1,vtx] or (L[vtx]*C).any() else (0,1)):
    a=w[w@C[I]<=(0 if h else 4)]
    if len(a):
     y=c[k]+a@(deg+f[:,vtx]@wc+h*cc)+(a[:,aa]*a[:,bb])@pair+h*c[-1]
     assert np.min(y)>=0
     cnt+=len(a)
   assert sz[k]==cnt and cnt>0
  cols+=sum(sz);gl.append(gap);cores+=len(O)
 assert len(seen)==206;print('PASS',len(seen),'complete cores,',cores,'named outside rows,',cols,'integer column costs; minimum contradiction',min(gl))
if __name__=='__main__':
 cs=json.loads(zlib.decompress(base64.b64decode((R/'cert.b64').read_bytes())))
 if len(sys.argv)==3:main(Path(sys.argv[1]),Path(sys.argv[2]),cs)
 else:
  with TemporaryDirectory()as root:
   tmp=Path(root);front=tmp/'front.in';raw=tmp/'rows';subprocess.run([sys.executable,'-IB',R/'front.py',front],check=True)
   subprocess.run(['c++','-O3','-std=c++17',R/'prop.cpp','-o',tmp/'prop'],check=True)
   with front.open('rb')as src,raw.open('wb')as dst:subprocess.run([tmp/'prop'],stdin=src,stdout=dst,check=True)
   main(raw,front,cs)

from importlib.util import spec_from_file_location as sp,module_from_spec as mod
from pathlib import Path
import sys
P=Path(sys.argv[1])
def load(n,p):
 s=sp(n,p);m=mod(s);s.loader.exec_module(m);return m
m=load('prior',P/'verify.py'); r=load('rad',Path(sys.argv[2])/'verify.py')
import inspect
z=inspect.getsource(r.orient).replace('32**','64**');exec(z,r.__dict__)
def make33():
 raw=list(r.uns(33,[0,0,0,0,0,33]));U=[];seen=set()
 for f in raw:
  li=[0]*24
  for v,c in f:li[r.PR.index(v)]=c
  t=tuple(li)
  if t in seen:continue
  orb={r.rotindex(t,j)for j in r.rot};seen.update(orb);U.append(min(orb))
 print('unor',len(raw),len(U),flush=True);bb=r.orient(U,m.db()['scalar']);print('boardcount',len(bb),flush=True);return bb


import numpy as np,json,zlib,base64
from collections import Counter
import inspect
src=inspect.getsource(m.data).replace('def data(board,aug=False,cond=None):','def raw(board,aug=False,cond=None):').replace('return E,r,K,d,meq','return E,r,K,d,meq,Q');exec(src,m.__dict__)
from math import isqrt
def amin(a,b):return max(0,a,-b)
def matreg(n,k,S=32):
 good={}
 def add(e,a,b):
  if e not in good:good[e]=[a,b]
  else:good[e]=[min(a,good[e][0]),max(b,good[e][1])]
 r=n-k-1;l0=27+n;best=-1;witness=None
 for e in range(n*l0//18+1):
  j=2*e//n;ml=(2*j+1)*2*e-n*j*(j+1)
  H=14*n-2*e;j=H//(99-n);sh=(2*j+1)*H-(99-n)*j*(j+1)
  mh=min((2*(2*l0-63)*9*e+n*l0*(63-l0))//81,((l0-36)*2*e+4*l0*n)//9,12*n-2*e+2*n*n-sh)
  if ml>mh:continue
  for u in range(max(0,2*e*S//n,isqrt(ml*S*S//n)),l0*S//9+1):
   v=u+1
   hi=min(mh,n*v*v//(S*S));hi-=hi%2
   if ml>hi:continue
   l1=4*k*S-v;h1=4*k*S-u
   l2=max(0,(2*e-16*k)*S*S-v*v);h2=(2*e-16*k)*S*S-u*u
   if l2>h2:continue
   V=r*h2-amin(l1,h1)**2
   if V<0:continue
   p0=12*r*S*S-S*l1-l2
   if p0<0:continue
   pp=[l1*l2,h1*l2,l1*h2,h1*h2];pm=min(pp);px=max(pp)
   for t in range(e//3+1):
    l3=(6*t+64*k)*S**3-v**3;h3=(6*t+64*k)*S**3-u**3
    mx=(3*hi-4*e-6*t-256*k)*S**4-u**4
    g1=amin(12*S*S*l1-S*h2-h3,12*S*S*h1-S*l2-l3)
    if not p0 and g1:continue
    mx=min(mx,12*S*S*h2-S*l3+(-(g1*g1//p0) if p0 else 0))
    D=r*mx-l2*l2;R=amin(r*l3-px,r*h3-pm)
    if D<0 or V*D<R*R:continue
    # additionally preserve the scalar localizing minors for x+4 and 3-x
    if (3*S*r-l1)*(3*S*h2-l3)<amin(3*S*l1-h2,3*S*h1-l2)**2:continue
    if (4*S*r+h1)*(4*S*h2+h3)<amin(4*S*l1+l2,4*S*h1+h2)**2:continue
    # Fourth moment test at the upper degree squared sum gives existence at this e (relax to all m geometrically possible).
    add(e,ml,hi);break
 return good

def ext(board,size,ank=(0,0),kdim=6,aug=True):
 E,b,K,d,ne,Q=m.raw(board,aug);N=np.array([a[2]for a in board],dtype=np.int16);l=len(N)
 e,ell=ank
 # p-count equals two at 36, otherwise two uncolored ordinary (not both s); at 35 all 2 treated as one group P, no exceptional singleton
 t=2;wz=size-35
 BB=[];KK=[];JJ=[];ZZ=[]
 for cc in range(2+wz): # 0 carry original, 1 outside zero recolored as P, 2 outside zero recolored as Z
  for j in range(3-(cc==1)):
   for z in range(1+wz-int(cc==2)):
    yes=(K==0) if cc else np.ones(len(K),dtype=bool);yes&=d+j+z<=14
    if size==36:
     if cc==0 and j==1:yes&=K!=0
     if cc==1:yes&=(j==e)&(d+j+z==14-ell)
    p=np.flatnonzero(yes)
    if len(p):
     BB.extend(p);KK.extend([cc]*len(p));JJ.extend([j]*len(p));ZZ.extend([z]*len(p))
 if not BB:return None
 bb=np.array(BB);cc=np.array(KK,np.int16);j=np.array(JJ,np.int16);z=np.array(ZZ,np.int16);d=d[bb];Q=Q[:,bb];K=K[bb];E=E[:,bb];ex=cc==1;ez=cc==2;S=(K!=0)|(cc!=0);ds=d+j+z;eq=[];be=[];ie=[];bi=[]
 def add(row,v):eq.append(row);be.append(v)
 add(ex,t);add(j,14*t);add(j*(j-1)+ex*j,2*t*(t-1))
 for i,n in enumerate(N):add((K==i+1)*j-ex*Q[i],0);add(Q[i]*j+ex*Q[i],2*t*n)
 if wz:
  add(ez,1);add(z,14);add(j*z+ex*z,2*t);add(ex*z-ez*j,0)
  for i,n in enumerate(N):add((K==i+1)*z-ez*Q[i],0);add(Q[i]*z+ez*Q[i],2*n)
 if size==36:add((~S)&(j==2),ell)
 el=S*ds;M=S*ds**2;opts=matreg(size,kdim,8);es=sorted(opts);ie.extend([el,-el]);bi.extend([2*min(es),-2*max(es)])
 # valid outward convex moment constraints, using small integer slope probes over complete admissible envelopes
 for slope in list(range(0,70,4))+[20,22,26,30]:
  vals=[2*opts[p][0]-slope*2*p for p in es];hi=[2*opts[p][1]-slope*2*p for p in es]
  ie.extend([2*M-slope*el,slope*el-2*M]);bi.extend([min(vals),-max(hi)])
 if size==35 and kdim==7:
  # at 35 real sites with 7 modes, e<=119 and T<=e-114; a site of internal degree d needs max(0,d-7) all-internal matched pairs
  ie.extend([el,3*el-2*S*np.maximum(ds-7,0)]);bi.extend([228,684])
 EE=np.vstack([E[:ne],eq,E[ne:],ie]);v=np.r_[b[:ne],be,b[ne:],bi].astype(np.int64)
 return EE,v,ne+len(eq),int(len(bb))

PRICE=json.loads(zlib.decompress(base64.b64decode('eNq9VFtu3DAMvMt+SwDfEnuVIicJevdyKG/qBGiQjyAw1svnkCJHfn2w5OPX78lBPqb7ojF3powZwfXWZfVmInozXcrxrHQdwepjpw64CsAyd+tTnOlpDYkqYUtGMg9eEqUZqqrYYOGClsoxcSsx1I5BVj6NWiWy4rLk5WilBCE0otWzBtrXOtKp4xvoESdY0c8OnMNp7M5PrlCp0GlaYVp46Qw0K9UXbA5kc+Th3FcjmUMUM2u9s3mjbsaFCLAIQoMCNXRs2kNY19HK0Rlmz4KdHOJoinA2dICk08U8kzRMjmHdABYspYOEsT14Lwntsb2Lu3lRheMWR/95jKL/pc57t0vt4orQj8JPP/6vsPt+GQ9WArEDfGECmQ4R9Klq0t3TqlgOEC9zHYWbutgnzK0xxsWHJYdV4C5WAl2wWGyufgnWbSBRDu19Fe+xzBZPApIbsvmJZWEbMNoCIw4UFxFsg2j1YkZoQtrV3SpSXUaEzdin96m4GLgrSn259kDXkUeeS8Eb5C5cBgCihFQG4roUsqUhgAVkqxV36inRyBiL9gV2zMFxZO4uUAb1MAre753UN7jvQQ/Dbwlvzs92ztXB1xmiX7R9Mxvr8/Xy5y9O/gZs')))
def verify():
 bb=make33();assert len(bb)==134 and set(PRICE)=={'129','130'}
 for key,v in PRICE.items():
  M,b,ne,nc=ext(bb[int(key)],35,(0,0),7);w=np.array(v,dtype=np.int64);assert len(w)==M.shape[0]
  assert np.max(abs(w))*len(w)*int(abs(M).max()) < 2**62
  assert np.min(w[ne:])>=0 and np.max(w@M)<=0 and w@b>0
  print(key,'expanded columns',nc,'strict margin',int(w@b))
if __name__=='__main__':verify()

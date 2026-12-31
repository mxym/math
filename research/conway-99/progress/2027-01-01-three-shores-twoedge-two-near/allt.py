import numpy as np,sys,subprocess
from pathlib import Path
from collections import Counter
from gramwire import gram,positive
from cells41 import make

import m35
T35=[(27,-9,1),(44,11,-2)]
def coreprojs(raw):
 A,V,vg,B,C,W=raw;D={}
 for I,J,K in T35:
  T=I*np.eye(35,dtype=int)+J*A+K;ii,rr,N,den=gram(T)
  h=(K+J*V[:,ii]).astype(object);coef=h@N;dres=den*int(T[0,0])-np.sum(coef*h,axis=1)
  assert min(dres)>=0;D[I]=(h,coef,dres,den)
 return D
def tail(A,folder=None,consumer=None):
 raw,_=m35.get(A,80,retrows=True);assert raw is not None
 raw=(A,)+raw;A0,V,vg,B,C,W=raw;idx={int(k):i for i,k in enumerate(vg)}
 G=coreprojs(raw);makecols=make(raw)
 tr=list(range(23))+list(range(28,35))+list(range(23,28))+list(range(35,41));bin35=(1<<np.arange(35))
 ins='K '+' '.join(str(sum((int(u)<<j) for j,u in enumerate(row))) for row in A)+'\n'
 proc=subprocess.run(['./right','show'],input=ins,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
 assert proc.stderr.split()==['F','roots','13','13','13','13','13','0','106','12068','0']
 counts=Counter();stage=Counter();F=Counter();fs=0;uk=0;tot=0
 for lin in proc.stdout.splitlines():
  if not lin.startswith('K '):continue
  tot+=1;row=list(map(int,lin.split()[1:]));w=np.array(row,dtype=np.int64);H=((w[:,None]>>np.arange(41))&1)[np.ix_(tr,tr)].astype(np.int16)
  ix=[idx.get(int(x),-1) for x in H[35:,:35]@bin35];assert np.array_equal(H[:35,:35],A0)
  if min(ix)<0:counts['right-col']+=1;continue
  if np.min(2+12*np.eye(41,dtype=int)-H-H@H)<0:raise AssertionError
  x1=H[35:,35:];subs=[];bad=False
  for I,J,K in T35:
   h,cf,dr,D=G[I];f=h[ix];R=D*(I*np.eye(6,dtype=object)+J*x1.astype(object)+K)-cf[ix]@f.T
   if positive(R) is None:bad=True;break
   subs.append(R)
  if bad:counts['joint-Gram']+=1;continue
  counts['principal']+=1;t=makecols(row,True)
  if isinstance(t,str):stage[t]+=1;continue
  v,a,b,T,iv=t;assert np.array_equal(T,H);keep=np.ones(len(a),dtype=bool)
  for (I,J,K),S in zip(T35,subs):
   J0,R0,NI,den=gram(S);h,cf,dr,D=G[I];c=D*(K+J*v[:,35:].astype(object))-cf[iv]@h[ix].T
   z=c[:,J0]@NI;keep&=np.sum(c[:,J0]*z,axis=1)<=dr[iv]*den
   if R0:keep&=(z@S[np.ix_(J0,R0)]==c[:,R0]*den).all(axis=1)
  from cells41 import perfect
  if not perfect(a[keep],b[keep]):stage['second-Gram']+=1;continue
  z=(v[keep],a[keep],b[keep],T)
  if consumer is not None:consumer(lin,z)
  else:
   from pairschur import pairbudget
   nn,steps=pairbudget(*z);assert nn==0,(tot,nn);F[str(steps)]+=1
  fs+=1
  if fs%150==0:print('41 joint',tot,dict(counts),dict(stage),dict(F),flush=True)
 assert tot==12068
 assert sum(counts.values())==tot and sum(stage.values())+fs==counts['principal'] and sum(F.values())==fs
 print('41 sum',tot,dict(counts),dict(stage),'two-slot paid',fs,dict(F),flush=True)

"""Source domains for the e(I)=3 exclusion. Inputs: previous source directories, not labelled kernel lists."""
from pathlib import Path
import collections,hashlib,itertools,subprocess,sys,tempfile,importlib.util
import numpy as np
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
import rows as rr
IDS=(2555,2675,2677,2687,2693,2938,2951,2953,2957,2959,2978)


def load(name,f):
 s=importlib.util.spec_from_file_location(name,f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def banks(tmp,seven,old,target):
 k=load('old_kernels',seven/'kernels.py');m=load('old_seven',seven/'verify.py');pc=int.bit_count
 a=[]
 for sh,K in enumerate(k.allK()):
  ne=sum(map(pc,K))//2
  if ne not in (14,15):continue
  bank=[]
  for sp in k.specs(K):
   z=k.hist(K,sp)
   if z and k.sig(K,sp,z[0]):bank.append((sp,z[0]))
  a.append((sh,K,list(m.marks(K)),bank))
 # Both-six and mixed; both orientations are marked by the physical source corners.
 cub=((0,1,-1),(0,-1,1))
 a.append((25,k.Kc,list(m.marks(k.Kc)),[(cub,k.hist(k.Kc,cub)[0])]))
 cs=collections.defaultdict(list)
 for j,K,sp,p,O in k.candidates():
  if j==0:
   y=sp[1][0]
   if pc(y&31)!=1 or pc(y>>5)!=2 or any(pc(y&K[i])+((y>>i)&1)>2 for i in range(10)):continue
  cs[j].append((sp,p))
 for j,K in enumerate((k.Kc,k.Kn)):a.append((20+j,K,list(m.marks(K)),cs[j]))
 fn=tmp/'requests'
 with fn.open('w')as w:
  print(1,file=w);print(0,len(target),file=w)
  for (r,x,y),n in sorted(target.items()):print(*r,x,y,n,file=w)
  print(len(a),file=w)
  for sh,K,ms,ba in a:
   print(sh,*K,len(ms),len(ba),file=w)
   for mark in ms:print(*mark,file=w)
   for sp,p in ba:
    print(len(sp),*(x for z in sp for x in z),len(p),file=w)
    for (mk,h,j),n in p.items():print(mk,h,j,n,file=w)
 with fn.open()as f:o=subprocess.run([str(tmp/'marks')],stdin=f,capture_output=True,text=True,check=True).stdout
 rows={sh:(K,b)for sh,K,_,b in a};out={};per={}
 for line in o.splitlines():
  _,sh,_,bk,a,b,c,d,*_=line.split();sh,bk,a,b,c,d=map(int,(sh,bk,a,b,c,d));K,bank=rows[sh];_,p=bank[bk];ord=[a,b,c,d];side=a//5
  for z in (side,1-side):ord+=sorted(set(range(5*z,5*z+5))-set(ord),key=lambda v:m.move(K[v],ord[:4]))
  ord=tuple(ord)
  if ord not in per:per[ord]=[m.move(x,ord)for x in range(1024)]
  tb=per[ord];key=tuple(tb[K[v]]for v in ord),tuple(sorted((tb[mk],j if side else h,h if side else j,n)for(mk,h,j),n in p.items()));out[key]=sh
 print('common 5/5, mixed and 6/6 K inventories',len(out),collections.Counter(out.values()),flush=True)
 assert len(out)==3912
 return [(sh,*key)for key,sh in sorted(out.items())]

def make(tmp,pole,chart,opp,core,seven,r):
 sys.path.insert(0,str(core));sys.path.insert(0,str(opp));import cores
 subprocess.run(['g++','-std=c++17','-O3',str(seven/'marks.cc'),'-o',str(tmp/'marks')],check=True)
 if not r:
  r=tmp/'pole-rows';subprocess.run([sys.executable,'-IB',str(pole/'verify.py'),str(r)],check=True)
 cores.init(pole,chart,r);target=None
 for i in IDS:
  sig=collections.Counter()
  for s,n in cores.old[i].items():
   x=s[0]+s[2];y=s[1]+s[3];t=x-y+s[4]+s[6]-s[5]-s[7];sig[tuple(s[:4]),x-t,y+t]+=n
  assert target is None or target==sig;target=sig
 gs=banks(tmp,seven,core,target)
 for i in IDS:
  ctx=rr.prepare(i,cores);z,F,fix,ls=rr.opts(i,ctx);f,n,E,B,k0,org,_=ctx;idx=np.r_[org,z];qty=n.copy()
  for u in idx:qty[u]-=1
  W=f[:,4:8].sum(1)-f[:,:4].sum(1); wing=(f[:,:4]<0)@(1<<np.arange(4)); bm=(f[:,4:8]<0)@(1<<np.arange(4))
  I=np.flatnonzero((W==-2)&(np.arange(len(W))<k0))
  def typ(u):
   if wing[u] in (1,4):return (1,1 if wing[u]==1 else -1)
   if wing[u] in (2,8):return (2,1 if wing[u]==2 else -1)
   if not wing[u] and bm[u] in (3,5,6,9,10,12):return (min(bm[u],15^bm[u]),1 if bm[u]<8 else -1)
   return (0,0)
  for u in I:
   for v in I:
    if (u!=v or n[u]>1) and E[u,v]&2:
     gu,sg=typ(u);gv,dv=typ(v);assert gu==gv and sg and sg==-dv
  for h in (4,7):
   c=org[h];mate=org[11-h];assert not wing[c] and bm[c]^bm[mate]==15
   assert sum(int(n[u])for u in I if not wing[u] and int(bm[u])==(15^int(bm[c])))==1
  with (tmp/f'e2class-{i}.in').open('w')as w:
   print(len(f),k0,B,file=w);print(*idx,file=w)
   for j in range(len(f)):print(qty[j],*f[j],*E[j,idx],file=w)
  with (tmp/f'word-{i}').open('w')as w:
   print(i,*z,file=w);print(*(F[:,[0,2,4,6]].sum(1)-F[:,[1,3,5,7]].sum(1)),file=w);print(*(fix@(1<<np.arange(8))),file=w)
   for t,v in enumerate(ls):print(len(v),*(x<<(6 if t<6 else 0) for x in v),file=w)
  mk=rr.kmarks(i,ctx,gs);groups={}
  for l in mk:
   ts,fp,A=l[:12],l[12:26],l[26:];fac=[tuple((x>>j)&1 for x in fp)for j in range(12)];key=tuple(A),tuple(sorted(zip(z,ts,fac)));groups.setdefault(key,l)
  with (tmp/f'uk-{i}.in').open('w')as w:
   for l in groups.values():print(*l,file=w)
  print('Gen',i,len(mk),len(groups),flush=True)

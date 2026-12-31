"""End-to-end exact e(I)=2 absence. Inputs: previous source directories, not labelled kernel lists."""
from pathlib import Path
import collections,hashlib,itertools,subprocess,sys,tempfile,importlib.util
import numpy as np
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
import rows as rr
IDS=(2555,2675,2677,2687,2693,2938,2951,2953,2957,2959,2978)
WORDS=(21864,0,0,0,13775,0,8352,8780,8780,8848,8848)
KMARK=(3016,0,0,0,656,0,2968,2980,2980,2960,2960)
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
def main():
 pole,chart,opp,core,seven=map(lambda x:Path(x).resolve(),sys.argv[1:6])
 # Some upstream modules import their siblings by name.
 sys.path.insert(0,str(core));sys.path.insert(0,str(opp));import cores
 with tempfile.TemporaryDirectory()as s:
  tmp=Path(s)
  for src in(seven/'marks.cc',D/'words.cc',D/'extend.cc'):
   subprocess.run(['g++','-std=c++17','-O3',str(src),'-o',str(tmp/src.stem)],check=True)
  r=Path(sys.argv[6]).resolve()if len(sys.argv)>6 else tmp/'pole-rows'
  if len(sys.argv)<7:subprocess.run([sys.executable,'-IB',str(pole/'verify.py'),str(r)],check=True)
  cores.init(pole,chart,r);tot=0;target=None
  for i in IDS:
   sig=collections.Counter()
   for s,n in cores.old[i].items():
    x=s[0]+s[2];y=s[1]+s[3];t=x-y+s[4]+s[6]-s[5]-s[7];sig[tuple(s[:4]),x-t,y+t]+=n
   assert target is None or target==sig;target=sig
  gs=banks(tmp,seven,core,target)
  for ix,i in enumerate(IDS):
   ctx=rr.prepare(i,cores);z,F,fix,ls=rr.opts(i,ctx);f,n,E,B,k0,org,_=ctx;idx=np.r_[org,z];qty=n.copy()
   for u in idx:qty[u]-=1
   with (tmp/'roles').open('w')as w:
    print(len(f),k0,B,file=w);print(*idx,file=w)
    for j in range(len(f)):print(qty[j],*f[j],*E[j,idx],file=w)
   with (tmp/'word-in').open('w')as w:
    print(i,*z,file=w);np.savetxt(w,fix,fmt='%d');np.savetxt(w,F,fmt='%d');print(*map(len,ls),file=w)
    for v in ls:print(*v,file=w)
   with (tmp/'word-in').open()as f1,(tmp/'word-out').open('w')as f2:subprocess.run([str(tmp/'words')],stdin=f1,stdout=f2,check=True)
   na=len((tmp/'word-out').read_text().splitlines());assert na==WORDS[ix];tot+=na
   if not na:continue
   mk=rr.kmarks(i,ctx,gs);assert len(mk)==KMARK[ix],(i,len(mk))
   with (tmp/'k-in').open('w')as w:
    for row in mk:print(*row,file=w)
   out=subprocess.run([str(tmp/'extend'),*[str(tmp/k)for k in ('word-in','word-out','k-in','roles')]],capture_output=True,text=True,check=True)
   print(out.stderr.strip(),flush=True)
   assert not out.stdout.strip()and ' win 0 'in out.stderr and out.stderr.rstrip().endswith('words live 0')
  assert tot==79247
  print('PASS all eleven e(I)=2 absent; e(I)=3..6 still open',flush=True)
if __name__=='__main__':main()

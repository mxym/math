from pathlib import Path
import sys,os,json,subprocess,itertools,hashlib
from collections import Counter
here=Path(__file__).resolve().parent;os.chdir(here);sys.path.insert(0,str(here))
from mothers import *
def reps(rr):
 K={}
 for i,(t,pm,h,n,d,U) in enumerate(rr):
  nr=board(t,pm);sig,gs=maps(nr,n);zs=labels(nr,n,d,U,h)
  for j,zp in enumerate(product(*zs)):
   zz=tuple(v for ar,ts in zp for v in ar)
   key=sig,min(tuple(sorted(g[v]for v in zz))for g in gs)
   K.setdefault(key,[]).append([i,j])
 return list(K.values())
def data(row,j,m):
 t,pm,h,n,d,U=row;nr=board(t,pm);zp=list(product(*labels(nr,n,d,U,h)))[j];xs=[h,n,U,m,*nr]
 for zs,ts in zp:xs+=list(zs)+[len(ts)]+[x for f in ts for x in f]
 return ' '.join(map(str,xs))+'\n'
if __name__=='__main__':
 rr=catalog();can=reps(rr);print('domain',len(rr),len(can),Counter(map(len,can)),sum(map(len,can)),flush=True)
 assert len(rr)==146 and len(can)==154 and sum(map(len,can))==530
 if '--domain'in sys.argv:sys.exit()
 subprocess.run(['g++','-O3','-std=c++17','tree.cpp','-o','kernel'],check=True)
 stat=Counter();sums=[0]*8;opens=[]
 for i,orb in enumerate(can):
  a,b=orb[0]
  for m in (1,2):
   res=subprocess.run(['./kernel','0'],input=data(rr[a],b,m),capture_output=True,text=True,check=True).stdout.splitlines()
   nums=list(map(int,res[-1].split()[2:]));assert len(nums)==8 and nums[5]==len(res)-1
   for k,v in enumerate(nums):sums[k]+=v
   if nums[5]:
    for y in res[:-1]:
     ks=list(map(int,y.split('masks ')[-1].split()));assert len(ks)==15;opens.append([i,a,b,m,ks])
   stat[bool(nums[5])]+=1
   print('case',i,a,b,m,nums,flush=True)
 print('exhausted',stat,'counter sums',sums,'necessary opens',len(opens),'distinct',len({str(q)for q in opens}),flush=True)
 if '--domain' not in sys.argv:
  from tailrows import embed,columns
  ci,ri,z,m,ms,ncols,gap,mx,pr=json.loads(Path('tailprice.json').read_text())
  assert opens==[[ci,ri,z,m,ms]],(len(opens),opens[:1])
  assert sums==[8044,360224,38650,3722278,1051,1,4796,4]
  a,b,c=embed(rr[ri],z,ms);h,cols=columns(a,b,c);y=dict(pr)
  assert len(y)==len(pr) and all(0<=v<len(h)for v in y)
  hist=[sum(y.get(k,0)*d for k,d in col)for col,_ in cols];upper=max([0]+hist)
  assert len(hist)==ncols and upper==mx and sum(h[k]*v for k,v in y.items())-56*upper==gap>0
  print('PASS complete all-rank mixed 0/1 s11 exclusion; last',ncols,'columns, max',mx,'exact gap',gap,flush=True)

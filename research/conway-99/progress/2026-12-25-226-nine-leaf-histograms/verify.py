from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
from hashlib import sha256
import sys,json
p=Path(sys.argv[1]);assert sha256(p.read_bytes()).hexdigest()=='c54cb924751b7ca83bfec38b5032e3514b83a542820985ff9284916190a31ab5'
ss=spec_from_file_location("three",p);src=module_from_spec(ss);ss.loader.exec_module(src);profiles=src.profiles
from itertools import product,combinations_with_replacement
from functools import lru_cache
# groups P,H,M,A,Bg,B0,Dg,D0
def solve(H,receipt):
 aa,bb,dd=H
 types0=[(0,2,2),(1,6,2),(2,0,4)]+[(3,d,n)for d,n in enumerate(aa)if n]+[(4,1,8)]+[(5,d,n)for d,n in enumerate(bb)if n]+[(6,0,10)]+[(7,d,n)for d,n in enumerate(dd)if n]
 gr=[x[0]for x in types0];D=[x[1]for x in types0];ns=[x[2]for x in types0];l=len(ns);out=[];ks=list(combinations_with_replacement(range(l),2))
 @lru_cache(None)
 def parts(dom,limit,k):
  if len(dom)==0:return [()] if k==0 else []
  return [(i,)+v for i in range(max(0,k-sum(limit[1:])),min(k,limit[0])+1)for v in parts(dom[1:],limit[1:],k-i)]
 for ix,(g,d,n) in enumerate(types0):
  if g in (0,1,2,4,6):
   rows=[{0:(0,2,2,10,0,0,0,0),1:(2,0,2,0,4,6,0,0),2:(1,1,0,1,0,1,0,10),4:(0,1,0,2,1,2,0,8),6:(0,0,0,4,0,4,0,6)}[g]]
  else:
   p,h=int(g==3),int(g==5);rows=[]
   for m in range(5):
    t=[p,h,m,4-p-2*h-m,d-m,4-h-2*p-d,4+h-p-d];t.append(14-sum(t))
    if min(t)>=0:rows.append(t)
  for row in rows:
   opts=[]
   for gg,k in enumerate(row):
    inds=tuple(i for i,j in enumerate(gr)if j==gg);lim=tuple(int(ns[t]-(t==ix))for t in inds);o=parts(inds,lim,k)
    opts.append((inds,o))
   for v in product(*(o for ii,o in opts)):
    nv=[0]*l
    for (ii,_),tt in zip(opts,v):
     for j,k in zip(ii,tt):nv[j]=k
    if sum(a*b for a,b in zip(nv,D))!=24-d+12*(g in(2,4)):continue
    out.append((ix,nv))
 ids={i for i,r in out}
 if 'missing' in receipt:
  assert receipt['missing'] not in ids
  return len(out),0
 y=receipt['y'];rhs=ns[:]
 for a,b in ks:
  if a!=b:rhs.append(0)
  rhs.append(2*ns[a]*ns[b]+12*(a==b)*ns[a])
 assert len(y)==len(rhs);sums=sum(i*j for i,j in zip(y,rhs));mx=[None]*l
 for r,row in out:
  k=l;s=y[r]
  for a,b in ks:
   if a!=b:
    s+=y[k]*(int(a==r)*row[b]-int(b==r)*row[a]);k+=1
   s+=y[k]*(row[a]*row[b]+int(a==r)*row[b]);k+=1
  mx[r]=s if mx[r] is None else max(s,mx[r])
 margin=sums-sum(n*m for n,m in zip(ns,mx));assert margin==receipt['margin'] and margin>0
 return len(out),margin
if __name__=='__main__':
 assert __debug__
 hs=profiles();xs=json.loads(Path(__file__).with_name('prices.json').read_text());kk=[i for i in range(len(hs))if str(i)not in xs]
 assert kk==[0,1,20,21,24,30,31,32,34]
 checks=[solve(hs[int(i)],r)for i,r in xs.items()]
 assert sum(bool(sc)for _,sc in checks)==5
 print('35 -> 9: 21 empty root strata, five integer prices; strict margins',[r for _,r in checks if r])
 print('remaining (A,B0,D0) degree profiles:',[(i,hs[i])for i in kk])
 print('PASS: every B0 and D0 sees L; at most one positive V outside P, and it is dark.')

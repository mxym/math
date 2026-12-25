from itertools import product
from functools import lru_cache
from math import comb
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from importlib.util import spec_from_file_location,module_from_spec
from subprocess import run
import sys
assert __debug__
base=Path(sys.argv[3])
assert sha256((base/'frames.py').read_bytes()).hexdigest()=='8f0023f93c41be5f71bef68ec13f4db0b6925922091ed364a35aa153adf226de'
sp=spec_from_file_location('frame',base/'frames.py');fr=module_from_spec(sp);sp.loader.exec_module(fr)
T=fr.pr.Tu
@lru_cache(None)
def cand():
 return [a for a in product(range(7),repeat=6)if sum(x*x for x in a)%7==4 and sum(a[:4]) and not (sum(x>0 for x in a[:4])==1 and sum(a[:4])==2)]
def four(d,p,c,h):
 u=17;cap=41;D=[1+z for z in d];coins=cap-sum(z*(z+1)for z in d);q=[p,c,h];base=[1+d[0],2+sum(d[:2]),3+3*d[0]]
 def out(q):
  p,c,h=q;return max(T(p+c+h,4),comb(p,2)-p//2+T(c,4)+T(h,4)+p*c)
 V=[]
 for a in cand():
  s0=sum(a[:4]);k=min(s0-1,2);w=sum(x*y for x,y in zip(D,a));nz=[i for i,x in enumerate(a[:4])if x]
  if q[k] and w+sum(x*y for x,y in zip(q,base))-base[k]+out(q)<=coins:V.append((k,w,a,min(17,D[nz[0]])if len(nz)==1 else 17))
 V.sort();n=len(V);w=[[4*sum(x*y for x,y in zip(a[2],b[2]))%7 for b in V]for a in V];bad=[[not w[i][j]and sum(not(x or y)for x,y in zip(V[i][2][:4],V[j][2][:4]))>=3 for j in range(n)]for i in range(n)]
 co=[x[1]for x in V];ct=[0]*n;hist=[];ans=[];nodes=0
 def go(st,q,bb):
  nonlocal nodes
  nodes+=1
  if not sum(q):
   ans.append((tuple(V[j][2]for j in hist),bb));return
  ids=[j for j in range(st,n)if q[V[j][0]] and ct[j]<V[j][3] and co[j]<=bb and not any(bad[i][j] for i in hist)]
  buckets=[[j for j in ids if V[j][0]==k]for k in range(3)]
  mm=[min((co[j]for j in b),default=10000)for b in buckets]
  if sum(x*y for x,y in zip(q,mm))+out(q)>bb:return
  aux=[sorted(co[i]+2*t for i in b for t in range(min(q[k],V[i][3]-ct[i]))) for k,b in enumerate(buckets)]
  if any(len(v)<z for v,z in zip(aux,q)) or sum(sum(v[:z])for v,z in zip(aux,q))>bb:return
  for i in ids:
   l=V[i][0];price=co[i];q[l]-=1
   if price+sum(x*y for x,y in zip(q,mm))+out(q)<=bb:
    ct[i]+=1;hist.append(i)
    for j in range(i,n):co[j]+=w[i][j]
    go(i,q,bb-price)
    for j in range(i,n):co[j]-=w[i][j]
    hist.pop();ct[i]-=1
   q[l]+=1
 go(0,q,coins)
 return nodes,ans
def charts41():
 fb=fr.fb
 six=fb.six(17,41);assert [(ns,h,c)for ns,h,c in six if h>1]==[((1,1,1,1,3,3),7,41)]
 digs=[y for y in product(range(7),repeat=6)if sum(x*x for x in y)%7==4 and sum(x>0 for x in y)>1]
 out=set()
 for ns,off,c in six:
  if off>1:continue
  for ng in product(*(range(n//2+1)for n in ns)):
   co=sum(n*(n-1)+3*j*(n-j)for n,j in zip(ns,ng))
   if co>41 or any(ns[i]==ns[i+1]and ng[i]<ng[i+1]for i in range(5)):continue
   for y in digs if off else [(0,)*6]:
    if co+sum((n-j)*d+j*(-d%7)for n,j,d in zip(ns,ng,y))>41:continue
    out.add((off,tuple(sorted((n-j,j,min(d,-d%7)if n==2*j else d)for n,j,d in zip(ns,ng,y)))))
 assert len(out)==43
 return [f'16 17 5 203 41 47 {len(out)}']+[' '.join(map(str,(off,*(i for triple in z for i in triple))))for off,z in sorted(out)]

def main():
 a=list(fr.cases4(17,41));assert len(a)==52
 n0=sum(fr.four_rows(17,41,d,p,h)for d,p,c,h in a if not c);assert n0==46710
 special=[four(d,p,c,h)for d,p,c,h in a if c];assert len(special)==14 and sum(n for n,v in special)==1201 and not any(v for n,v in special)
 b=list(fr.fb.cases(17,41));assert len(b)==69 and sum(fr.fb.enumeration(17,41,*r)for r in b)==15966
 assert [y for y in product(range(7),repeat=6)if sum(x*x for x in y)%7==4 and sum(x>0 for x in y)>1 and sum(x*z for x,z in zip(y,(1,1,1,1,3,3)))<=4]==[(1,1,1,1,0,0)]
 # n>=1, each nonempty color block I+J loses at most one dimension modulo seven.
 assert T(17,3)==40 and 17-3-2>6
 # Row sums / authentic source cap. With no bads the cost21 extremum is excluded by the physical hats.
 def l22(z):
  m=22
  return 14*comb(m,2)+(m-1)*z-T(z,2)-min(T(t,4)+T(16*m+2*z-t,20)+T(8*m+4*z-t,20)+T(9*m-5*z+t,51) for t in range(4*m+1))
 assert l22(0)==21 and max(l22(z)for z in range(1,23))==17 and 4*42+5*7==203
 with TemporaryDirectory() as tmp:
  exe=Path(tmp)/'batch';run(['c++','-std=c++17','-O3',str(Path(__file__).with_name('batches.cpp')),'-o',str(exe)],check=True)
  rows=charts41();z=run([str(exe)],input='\n'.join(rows)+'\n',text=True,capture_output=True,check=True).stdout.splitlines()
 tab={int(x.split()[1]):tuple(map(int,x.split()[2:])) for x in z if x.startswith('L ')}
 want={21:4,23:251,24:410,25:12164,26:654,27:21290,28:54,29:9326,30:152,31:5543,32:1339,33:1308,34:216,35:239,36:9,37:33,39:63}
 assert tab=={k:(v,0)for k,v in want.items()} and sum(want.values())==53055
 assert z[-1]=='PASS mode 16, 43 native mother frames, 3523 switching patterns, 2740 retained, 206071 exact branch nodes.'
 print('PASS whole rank38, any colors, mixed hats and actual radii: 17 groups have at most four toggles; all 53055 full leaves cost at least 21>20. N22>=6, N23>=7.')
if __name__=='__main__':main()

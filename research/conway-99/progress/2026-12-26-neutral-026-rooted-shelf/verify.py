"""Exact rooted-stock and charge-one four-family price checks on all original 221 columns."""
from pathlib import Path
from types import ModuleType
from fractions import Fraction as F
from math import comb
import sys,json,hashlib

def cone(data,base,oldfile,domain):
 assert hashlib.sha256(oldfile).hexdigest()=='20229b035cdf14d8e3d265988a0b49a7ade88faafcbcc31817c00d705a8c8dca'
 m=ModuleType('published_three_stock');exec(compile(oldfile,'three-stock.py','exec'),m.__dict__)
 R,K,ar,D,N,a,b,x,vs,L,o=m.replay(data,base,None)
 g=ar['G121'];B=ar['G337'];T=L[26]-4*g
 R['mixed024new']=L[24]+1386*o-g-b[4];R['noangle6']=-b[6]
 assert domain in ['N','NB']
 K['N absent']=N
 for i,v in a.items():K['noa'+str(i)]=v
 for i,v in x.items():K['nox'+str(i)]=v
 for (tr,k),v in vs.items():
  if isinstance(tr,tuple):K['nobox'+str((tr,k))]=v
 if domain=='NB':K['B absent']=B
 return R,K,{'goal':16*D+18*N+2*T+B-55440*o},o

def beta(v,t):
 if t<=0:return 0 if v==0 else 10**9
 k,s=divmod(v,t);return t*k*(k-1)//2+s*k

def local():
 for k in range(3):
  f=30+10*k
  for x in range(-99,100):
   for h,c in [(-3,2),(-1,0),(1,0)]:assert x*x>=h*x-c
  assert 15+(-3*(-24-4*k)+(12+4*k))//2-2*(6-k)==45+10*k
  assert (99-(45+10*k))//2==27-5*k
 for m,cap in [(18,3),(19,4),(23,5)]:
  assert max(r for r in range(1,m+1)if beta(4*r,m-r)+beta(10*r,m+11)<=r*(r-1))==cap
 five=set()
 for m in range(5,24):
  for A in range(m//2+1):
   for B in range((m+11)//2+1):
    k=11+2*m+2*(A+B)
    if 45<=k<=85 and beta(20,m-2*A-5)+beta(50,m+11-2*B)<=20:five.add((m,A,B,k))
 assert five=={(22,0,0,55),(23,0,0,57),(23,1,0,59),(23,0,1,59)}
 print('PASS literal far integer prices; same-line radii 27/22/17; independent invoice capacities 3/4/5; five-ticket narrow shelves',sorted(five))
def run(args):
 data,base,old=[Path(k).read_bytes()for k in args];p=Path(__file__).resolve().parent
 for dom in ['N','NB']:
  R,K,f,o=cone(data,base,old,dom);v=f['goal'];c=json.loads((p/(dom+'.json')).read_text())
  acc=F(c['value'])*o;seen=set();npos=0
  assert c['domain']==dom and c['form']=='goal'
  for ty,key,sw in c['rows']:
   w=F(sw);assert w and (ty,key)not in seen;seen.add((ty,key))
   if ty=='i':assert w>0;acc=acc+w*R[key];npos+=1
   else:assert ty=='e';acc=acc+w*K[key]
  assert acc==v and len(v)==221
  val=F(c['value']);rd=1 if dom=='N' else 2;lb=-((-val)//rd)*rd
  print('PASS',dom,len(v),'coordinates',len(seen),'priced rows',npos,'positive',val,'integer minimum',lb)
  assert lb==({'N':28437,'NB':98344}[dom])
if __name__=='__main__':
 local()
 if len(sys.argv)>1:run(sys.argv[1:])

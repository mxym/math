from fractions import Fraction as F
from pathlib import Path
import sys,json,hashlib
def check(parent,args,note):
 verify=parent.read_bytes();assert hashlib.sha256(verify).hexdigest()=='3f80158b08dc0b1b4272487bc87d9db57954ed2a4708874431566e29c4e818c3'
 ns={'__name__':'pinned_unroll'};exec(compile(verify,'empty-cell-parent','exec'),ns)
 p,h,d,b,s=args
 R,K,so,eq,o,C,g=ns['build']([(p/k).read_bytes()for k in ('source.zip','base.py','replay.tar.gz')]+[(h/'joint.b64').read_bytes()],(b/'verify.py').read_bytes(),(s/'verify.py').read_bytes(),(d/'verify_prices.py').read_bytes(),(d/'certificates.json').read_bytes())
 cert=json.loads(note)
 # Do not import a single case-specific inequality. The rows below are arbitrary signed affine terms, not presumed positive.
 diff={'16paid':R.pop('16paid'),'physicalW':R.pop('physicalW'),'121all':R.pop('121all')}
 for k in diff:so.discard(k)
 # The source parent was built at a named parameter value; its four named rows are now indeterminates.
 diff.update({k:K.pop(k)for k in ('Dfield','Nfield','Edata','LF')})
 for k in diff: eq.discard(k)
 so.discard('fourFields')
 spec={}
 for tag,target in [('g',g),('lo',C),('hi',-C)]:
  obj=target;pp=cert[tag];rr={}
  for typ,tab,valid in [('i',R,so),('e',K,eq)]:
   assert len(dict(pp[typ]))==len(pp[typ]); 
   for k,p in pp[typ]:
    w=F(p)
    if k in diff:obj-=w*diff[k];rr[k]=w
    else:assert k in valid and (typ=='e' or w>0);obj-=w*tab[k]
  assert obj==F(pp['v'])*o;spec[tag]={'one':F(pp['v']),**rr};print('PASS global coefficient identity',tag,rr)
 return spec
def value(spec,tag,n,d,l,e,u,g,wgap):
 data={'one':1,'Dfield':d-386,'Nfield':n-4,'Edata':e,'LF':l-8,'16paid':u-n-16,'121all':2772-g,'physicalW':wgap}
 return sum(x*data[k]for k,x in spec[tag].items())

def cd(x):return -((-x.numerator)//x.denominator)
def fd(x):return x.numerator//x.denominator
def scan(spec):
 for d,L,p,minu,maxu in [(386,9,20,24,31),(386,10,24,28,39),(387,4,0,4,10)]:
  upper=(1694*d+700*L-657641)//82
  assert upper<=maxu or (d,L)==(387,4)
  live=[]
  for u in range(4+p,upper+1):
   for g in range(2772,-1,-2):
    if g<value(spec,'g',4,d,L,0,u,g,0):break
    lo=cd(value(spec,'lo',4,d,L,0,u,g,0));hi=fd(-value(spec,'hi',4,d,L,0,u,g,0))
    live += [(u,g,c)for c in range(lo,hi+1)]
  print('necessary integer states',d,L,len(live),live)
  assert len(live)=={(386,9):11,(386,10):21,(387,4):4}[d,L]
  if (d,L)==(387,4):assert set(live)=={(4,2772,359),(4,2772,360),(5,2772,359),(6,2772,359)}
if __name__=='__main__':
 from sys import argv
 pp=Path(argv[1]);sc=check(pp/'verify.py',[Path(a)for a in argv[2:]],(pp/'certificates.json').read_bytes())
 scan(sc)

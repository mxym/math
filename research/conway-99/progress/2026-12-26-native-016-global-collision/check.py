from pathlib import Path
from fractions import Fraction as F
from math import comb
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import core
def limits(z=447,cap=33):
 emin,dmmax,b4max=99,0,0
 for e in range(1,44):
  r=44-e
  single=15*r*(r+2)//(46-r)
  if r<16:single=min(single,15*r//(16-r))
  for k in range(1,e+1):
   dm=e+k+single
   for m in range(2,cap+1):
    extra=e-(m-1)-(k-1)
    if not 0<=extra<=(k-1)*(m-2):continue
    zmax=comb(m,2)
    for i in range(k-1):
     a=min(m-2,extra);extra-=a;zmax+=comb(2+a,2)
    if zmax<z:continue
    emin=min(emin,e);dmmax=max(dmmax,dm);out=dm-m
    q=out if m<=7 else min(out,3*(m+7)//(m-7))
    b4max=max(b4max,comb(out,2)+m*q)
 return emin,dmmax,b4max
def cone(data,base,domain):
 assert domain=='NT';core.audit()
 R,K,obj,o=core.cone(data,base,domain); _,_,ar,D,N,a,b,x,vs,L,_=core.m.replay(data,base,None)
 e,dm,b4m=limits();assert (e,dm,b4m)==(30,136,5584)
 R['Dbig']=dm*o-D;R['Pbig']=(dm-1)*D-2*sum(b.values());R['b4big']=b4m*o-b[4]
 return R,K,obj,o
target=core.target
def check(zp,bp,cert):
 columns=221;R,K,objs,o=cone(Path(zp).read_bytes(),Path(bp).read_bytes(),'NT')
 c=json.loads(Path(cert).read_text());assert c['domain']=='NT' and c['form']=={'zmax':1}
 y=F(c['value']);assert 2000-y<447;v=y*o
 for t,k,raw in c['rows']:
  p=F(raw);assert t=='e' or(t=='i'and p>=0);v+=p*(K if t=='e' else R)[k]
 assert len(v)==columns and list(v)==list(objs['zmax'])
 print('PASS 221 columns,',len(c['rows']),'real prices, 447 assumption forces z <=',2000-y)
if __name__=='__main__':check(*sys.argv[1:])

#!/usr/bin/env python3
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,sys
def stock(src,args,old,oldcert,cert):
 assert hashlib.sha256(src).hexdigest()=='b8d558157885cbe330a2bee27a038225ba89b2d723faf1cb927169b9b6660901'
 src=src.decode();key='    seen=set()';assert src.count(key)==1
 src=src.replace(key,'    return R,K,so,eq,rows,N,D,o,ar,E,J\n'+key)
 ns={'__name__':'nine_parent'};exec(compile(src,'pinned-parent','exec'),ns)
 R,K,so,eq,rows,N,D,o,ar,E,J=ns['verify'](*args,old,oldcert,[])
 for key in ('Ylo','upperIso','holes'):R[key]=rows[key];so.add(key)

 import base64,gzip
 assert hashlib.sha256(args[3]).hexdigest()=='8e60bf1c277ab47c3f7127010e742d264992c77bee981b5a5e684f2c90fcb19d'
 joint=json.loads(gzip.decompress(base64.b64decode(args[3])))
 chosen=["allfourth/((2, 28), 'W')/Bmin/3","allfourth/((0, 22), 'W')/Bmax/4","allfourth/((0, 22), 'W')/Bmax/6"]
 for name in chosen:
  terms=joint[name][0]
  assert terms and all(v==int(v) for v in terms.values())
  R[name]=sum((int(v)*R['atom'+str(i)] for i,v in terms.items()),0*o);so.add(name)
 eq.update(('Nfield','Dfield','Edata'))
 K.update(Nfield=N-4*o,Dfield=D-384*o,Edata=E)
 ell=ar['G014']/2;C=ar['C028']/2;U=ar['G123']-99*o-14*ell;g=ar['G121']
 I=98406*R['atom1023'];Q0=8316*R['atom3084']
 W=49896*R['atom1913']+16632*R['atom2837']
 R['physicalW']=W-264*N-20*J
 R['fourFields']=4*(390861061*o-1000000*D-874992*ell)+2000000*o+744792*(U-N)
 so.update(('physicalW','fourFields'))

 cd=lambda n,d:-((-n)//d)
 # Dark J=0 gives the weakest price; the true J bit only tightens it.
 def dark(d,l):return max(0,cd(120000000*d+105000000*l-46900592004,83289468))
 ec=[[(23210148,81789852,46456262496),(14389476,90610524,46359339624)],[(22708884,82291116,46490019276),(16143900,88856100,46417898232)]]
 def bright(d,l):return min(max(0,*[cd(120000000*(d-2)+(a+b)*l-B,b) for a,b,B in rr]) for rr in ec)
 def check(tag,obj,d=None,l=None):
  good=set(so);eqs=set(eq);eqs.discard('Dfield')
  if d is not None:K['Dfield']=D-d*o;eqs.add('Dfield')
  if l is not None:K['LF']=ell-l*o;eqs.add('LF')
  R['paid']=U-N;good.add('paid')
  pf=cert[tag];x=0*o
  for kind,allowed,tab in [('i',good,R),('e',eqs,K)]:
   assert len(dict(pf[kind]))==len(pf[kind])
   for k,c in pf[kind]:
    r=F(c);assert k in allowed and (kind=='e' or r>0),(tag,k);x+=r*tab[k]
  val=F(pf['v']);assert len(o)==221 and obj-x==val*o;print('PASS',tag,val,len(pf['i']),len(pf['e']));return val
 assert check('upperAcross',1694*D+700*ell-82*U)==657641
 low=check('m388',C,388,1);high=-check('M388',-C,388,1);assert 355<low<=high<356
 assert set(cert)=={'upperAcross','m388','M388'}
 # Signed 4-Y Cauchy proof of the forty-ticket obstruction uses only the published support Gram.
 for t in range(1,12):
  m=t*(36-t)//18
  assert 1624*(2*t*t+12*t+4*m)<9*280**2
 for d in range(385,391):
  valid=[];keep_b=[];all_ten=[]
  # dark(d,L) is nondecreasing and already exceeds ten (the universal clique cap) at L=60.
  assert dark(d,60)>10
  for l in range(60):
   u=(1694*d+700*l-657641)//82
   x=dark(d,l);y=bright(d,l);states=[]
   if x<=min(l,10) and 4*x<=u-4:states.append((False,4*x))
   if d<387 and max(x,y)<=min(l,10) and 3*x+y<=u-4:states.append((True,3*x+y))
   if (d,l)==(388,1):states=[]
   if l<=11:states=[(flag,p) for flag,p in states if p<40]
   if states:
    valid.append(l)
    if any(br for br,_ in states):keep_b.append(l)
    if all(p==40 for _,p in states):all_ten.append(l)
  print('N4',d,'L',valid,'bright-still-possible',keep_b,'all-four-pay-ten',all_ten)
  expect={385:(12,14),386:(7,13),387:(4,12),388:(2,10),389:(0,9),390:(0,4)}
  assert valid==list(range(expect[d][0],expect[d][1]+1)),(d,valid)
if __name__=='__main__':
 import base64,gzip
 if len(sys.argv)!=7:raise SystemExit('usage: verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py')
 cert={k:json.loads(gzip.decompress(base64.b64decode(s))) for k,s in json.loads(Path(__file__).with_name('certificates.b64.json').read_text()).items()}
 h=Path(sys.argv[5]);stock(Path(sys.argv[6]).read_bytes(),[Path(x).read_bytes()for x in sys.argv[1:5]],(h/'verify_prices.py').read_bytes(),(h/'certificates.json').read_bytes(),cert)
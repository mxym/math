from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,json,inspect
def view(src):assert hashlib.sha256(src.rstrip(b'\n')).hexdigest()=='6d5d59fc1a5f07840a1deee1f708e39810004bfda15edc7969f6a1ab6ee70f84';env={'__name__':'pinned_four_layer'};exec(compile(src,'four-layer-parent','exec'),env);return env
def new_cuts(paths,parent,phase):
 ns=view((parent/'verify.py').read_bytes());base=json.loads((phase/'certificates.b64.json').read_text());cut=ns['unroll'](paths,base)
 R,K,so,eq,N,D,o,ar,E,J,L,C,U,g,I,Q=ns['run'](paths,base)
 rec=json.loads((parent/'extra.json').read_text());obj=ar['C339']-231*o
 assert K['Q0ledger']==Q-obj+I+N+E
 R['Ule5']=5*o-U;K.update(LF=L-2*o,Dfield=D-388*o,rawC=C-358*o)
 difI={'physicalW','truepay','121all','Ule5'};difE={'Nfield','Dfield','LF','Edata','rawC','saturated'};so-=difI|{'fourFields'};eq-=difE;cap={}
 for tag,target in [('339l',obj),('339u',-obj)]:
  z=0*o;cf={'k':F(rec[tag]['v'])}
  for typ,tb,valid,x in [('i',R,so,difI),('e',K,eq,difE)]:
   for nm,v in rec[tag][typ]:
    v=F(v)
    if nm in x:cf[nm]=v
    else:assert nm in valid
    assert typ=='e' or v>0;z+=v*tb[nm]
  assert target-z==cf['k']*o and len(o)==221;cap[tag]=cf
 print('PASS two 339 prices lifted independently of N,D,L,E,U,g,C,W.')
 src=(parent/'verify.py').read_text();st=src.index('def boolcheck(');en=src.index('def scan(cut',st);f=src[st:en]
 a=' for I,q,h0 in product';assert f.count(a)==1
 f=f.replace(a," ext2=ext|{'Dfield':d-388,'LF':l-2,'rawC':C-358,'Ule5':5-u}\n ubc=fd(-val(cap['339u'],ext2));lbc=cd(val(cap['339l'],ext2))\n"+a)
 a='  ext.update(noI=I,noQ=q,noH=h0)';assert f.count(a)==1
 f=f.replace(a,'  if not lbc<=I+q+n+E<=ubc:continue\n'+a);ns['cap']=cap;exec(compile(f,'four-layer-plus-c339','exec'),ns)
 return ns,cut
if __name__=='__main__':
 pa,ph,*paths=map(Path,sys.argv[1:]);ns,cut=new_cuts(paths,pa,ph)
 co,live=ns['scan'](cut,4,387,5,0);assert len(co)==14 and live==[(8,2772,361),(9,2772,361)]
 print('PASS N4 D387 L5: every prior scalar state but two eliminated; U<=9')

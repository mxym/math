"""Exact 221 original coordinates plus one actual-invoice counter. No optimizer."""
from pathlib import Path
from fractions import Fraction as F
import gzip,base64,json,sys,hashlib,runpy
from math import ceil
def check(loader,data,P):
 assert hashlib.sha256(Path(loader).read_bytes()).hexdigest()=='654d8e1a92730edb55fcee0f28e639e575069bb0bd07834d5245eb5b6adb6c60'
 R,K,ar,D,vs,L,o,b,fan,old,jrows,atoms=runpy.run_path(str(loader))['verify'](*data,{})
 co={'cone/'+json.dumps(lab[1],separators=(',',':')):dr for proof in old for lab,dr,_ in proof['i']if lab[0]=='cone'}
 A=344*ar['U125']; U=344*ar['U228'];E=344*693*R['atom468']; sigma=4*(2772*o-ar['G121'])+3*(ar['G222']-ar['G014'])
 R['U']=U;R['L22real']=L[22];K['no230']=ar['U230'];K['D130']=D-130*o;K['one']=o
 okR={'121all','Fano112','FanoCoc','rawedgebase','U','L22real'}
 expected={'lo/0':18286,'lo/1':18295,'130/0':18284,'130/1':18291,'hi/0':18302,'hi/1':18303}
 assert set(P)==set(expected)
 for name,c in sorted(P.items()):
  m,alt=name.split('/');pc=json.loads(gzip.decompress(base64.b64decode(c)));t=0*o;tS=F(0);v=None
  for tag in ('e','i'):
   for k,w0 in pc[tag]:
    w=F(w0);assert w!=0;s=0
    if tag=='i':
     assert w>0
     if k.startswith('cone/'):x=atoms(co[k])
     elif k.startswith('allfourth/'):x=atoms(jrows[k][0])
     elif k.startswith('fan/i:'):x=atoms(fan[k[4:]])
     elif k=='S':x,s=0*o,1
     elif k=='Dcut':assert m!='130';x=129*o-D if m=='lo' else D-131*o
     elif k=='physical':
      assert m in ('130','hi'); x,s=(E+2*L[22]-12*o if m=='130' else E+2*L[22]-32*D+4158*o),1
     else:assert k.startswith('atom') or k in okR,k;x=R[k]
    else:
     assert k.startswith("['color'") or k in ('abs18','absT','no230','one') or k=='D130' and m=='130',k
     x=K[k]
     if k=='one':assert v is None;v=w
    t+=w*x;tS+=w*s
  assert t==(A-5*U+2*E-sigma if alt=='0' else A-3*U-sigma) and tS==2 and len(o)==221
  assert ceil(v)==expected[name]
  print('PASS',name,'positive',len(pc['i']),'signed',len(pc['e']),'integer bound',ceil(v))
if __name__=='__main__':
 check(Path(sys.argv[1]),[Path(t).read_bytes() for t in sys.argv[2:6]],{k+'/'+str(j):Path(__file__).with_name('opposite-'+k+str(j)+'.b64').read_text() for k in ('lo','130','hi') for j in (0,1)})

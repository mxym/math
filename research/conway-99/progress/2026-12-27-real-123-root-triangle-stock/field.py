"""Exact caps for ordinary (not native) genuine 123 inventory; two live no-230 supports."""
import sys,hashlib,base64,gzip,json,runpy
from pathlib import Path
from fractions import Fraction as F
def check(loader,dat,books):
 assert hashlib.sha256(loader.read_bytes()).hexdigest()=='654d8e1a92730edb55fcee0f28e639e575069bb0bd07834d5245eb5b6adb6c60'
 R,K,ar,D,vs,L,o,b,fan,old,jrows,atom=runpy.run_path(str(loader))['verify'](*dat,{})
 co={'cone/'+json.dumps(lab[1],separators=(',',':')):row for book in old for lab,row,_ in book['i'] if lab[0]=='cone'}
 for k,v in vs.items():
  if k[0] in ('a','x') or k[0]=='t' and k[1] in (3,5,6,8) or k==('b',5):K[str(k)]=v
 K['no230']=ar['U230'];K['no228']=ar['U228'];K['one']=o
 assert set(books)=={'abs','plus'}
 for lab,enc in books.items():
  rec=json.loads(gzip.decompress(base64.b64decode(enc)));tot=[F(0)]*223
  def aug(x,i=0,j=0):return list(x)+[i,j]
  z=0*o;U=344*ar['U228'];extra={'D141':aug(141*o-D)} if lab=='abs' else {'K1s':aug(z,1),'228rec':aug(U,-1,-1),'localD':aug(2277*o-16*D,2,3),'localDodd':aug(2268*o-16*D,4,6)}
  for tag in ('i','e'):
   for k,w in rec[tag]:
    w=F(w);assert w and (tag=='e' or w>0)
    if tag=='e':
     assert k.startswith(("['color'","('a',","('x',","('t',","('b',")) or k in ('abs18','absT','no230','one') or lab=='abs' and k=='no228',k
     row=aug(K[k])
    elif k in extra:row=extra[k]
    elif k.startswith('cone/'):row=aug(atom(co[k]))
    elif k.startswith('allfourth/'):row=aug(atom(jrows[k][0]))
    elif k.startswith('fan/i:'):row=aug(atom(fan[k[4:]]))
    else:
     assert k.startswith('atom') or k in ('121all','FanoCoc','rawedgebase'),k
     row=aug(R[k])
    assert len(row)==223
    for i,u in enumerate(row):
     if u:tot[i]+=w*u
  assert tot==aug(-ar['G123']+99*o+7*ar['G014'])
  val=-F(dict(rec['e'])['one']);cap=val//1;assert cap=={'abs':89,'plus':91}[lab]
  print('PASS',lab,'221 original coordinates plus two physical receipts',len(rec['i']),len(rec['e']),'genuine 123 upper',cap)
if __name__=='__main__':check(Path(sys.argv[1]),[Path(x).read_bytes()for x in sys.argv[2:6]],json.loads(Path(sys.argv[6]).read_text()))

"""Verify original 221 physical coordinates and three-variable integer consequences."""
import base64,gzip,json,sys,hashlib,runpy
from fractions import Fraction as F
from math import ceil
from pathlib import Path
def check(loader,data,blob,mind):
 assert hashlib.sha256(loader.read_bytes()).hexdigest()=='654d8e1a92730edb55fcee0f28e639e575069bb0bd07834d5245eb5b6adb6c60'
 R,K,ar,D,vs,L,o,b,fan,old,jrows,atom=runpy.run_path(str(loader))['verify'](*data,{})
 co={'cone/'+json.dumps(lab[1],separators=(',',':')):row for rec in old for lab,row,_ in rec['i'] if lab[0]=='cone'}
 C=json.loads(gzip.decompress(base64.b64decode(blob)))
 for k,r in vs.items():
  if k[0] in ('a','x') or k[0]=='t' and k[1] in (3,5,6,8) or k==('b',5):K[str(k)]=r
 K['no230']=ar['U230'];K['no228']=ar['U228'];K['one']=o;K['Deq']=D-139*o
 assert len(C['i'])==78 and len(C['e'])==59
 y=0*o
 for k,w in C['i']:
  w=F(w);assert w>0
  if k.startswith('cone/'):r=atom(co[k])
  elif k.startswith('allfourth/'):r=atom(jrows[k][0])
  elif k.startswith('fan/i:'):r=atom(fan[k[4:]])
  else:assert k.startswith('atom') or k in ('121all','FanoCoc','rawedgebase');r=R[k]
  y+=w*r
 for k,w in C['e']:
  assert k.startswith(("['color'","('a',","('x',","('t',","('b',")) or k in ('abs18','absT','no230','no228','one','Deq'),k
  y+=F(w)*K[k]
 assert len(y)==221 and y==(32*139-4158)*o-2*L[22]
 e=dict(C['e']);v=F(e['one']);c=32+F(e['Deq']);b=F(e['no228'])/344
 assert 68<v<69 and 24<c<25 and 2<b<3
 floor=lambda d,u,e:ceil(v+c*(d-139)+b*u-e)
 assert [floor(d,0,0)for d in range(137,142)]==[19,44,69,94,119]
 assert [floor(d,1,1)for d in range(137,142)]==[20,45,70,95,120]
 assert hashlib.sha256(mind).hexdigest()=='f6903d0b75d581e4aafe31b97e4b3237004fd5b8c5b120d6231a9aff31413527'
 mp=json.loads(gzip.decompress(base64.b64decode(mind)));a=F(mp['v']);h=F(dict(mp['e'])['no228'])/344
 cond=[(u,d)for u in range(162)for d in range(108,159)if d>=a+h*u and floor(d,u,u)<=0]
 assert max(d for _,d in cond)==136 and max(u for u,_ in cond)==77 and [x for x in cond if x[0]==77]==[(77,132)]
 print('PASS 221/221: positive 78; named terms 59, of which one, Deq and U are moved to the objective.')
 print('S+E >= ceil(v+c(D-139)+bU), v,c,b =',v,c,b);print('D 137..141:',[floor(d,0,0)for d in range(137,142)])
 print('Conditional only, if S=0: D<=136, U<=77. No global claim that S=0.')
if __name__=='__main__':
 check(Path(sys.argv[1]),[Path(z).read_bytes()for z in sys.argv[2:6]],Path(__file__).with_name('opposite-D139.b64').read_bytes(),Path(sys.argv[6]).read_bytes())
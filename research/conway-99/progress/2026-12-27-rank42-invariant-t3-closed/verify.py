from pathlib import Path
from functools import cache
import json,zlib,base64,sys
def run(SIX,T3):
 I={};exec((T3/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],I);R=I['deps'](SIX);I['ref']=R
 Z=json.loads(zlib.decompress(base64.b64decode((T3/'prices.b64').read_text())))
 p,S,P=I['run'](lambda k,A:k in Z)
 assert not P and len(p)==99 and len(S)==34
 res={}
 for key in S:
  _,delta,e,T,_,_=map(int,key.split(','))
  if (e,T)not in res:
   R['offset']=0;R['erange']=[e]
   openpairs=[r-3*T for _,m,c,r in R['both'](36,7,T,32) if R['walkcut'](36,7,e,T,m,c)]
   assert openpairs;res[e,T]=max(openpairs)
  assert res[e,T]<27-delta
 assert res=={(118,6):0,(119,6):15,(119,7):2,(120,8):3,(121,9):5}
 print('PASS: all 34 invariant-shore residuals closed even in 36-site projection.',res)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))

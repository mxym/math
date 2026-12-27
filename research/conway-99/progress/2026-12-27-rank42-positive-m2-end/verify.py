from pathlib import Path
import sys,json,zlib,base64
import numpy as np
from scipy.sparse import vstack,csr_matrix
here=Path(__file__).parent
pp={'__name__':'previous','__file__':str(Path(sys.argv[4])/'verify.py')}
exec((Path(sys.argv[4])/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],pp);globals().update({k:v for k,v in pp.items()if not k.startswith('__')})
exec((here/'chart.py').read_text())
def run():
 data={}
 for file in here.glob('prices-*.json'):data.update(json.loads(file.read_text()))
 seen=set();metrics=[];physical=[];signs=list(roots14(2,1,1));assert len(signs)==6
 e,T,m=120,6,2
 xx=spect(7,e,T);A=generic(7,4,0,-1,0,e,T,(min(z[0]for z in xx),max(z[0]for z in xx)),max(z[2]for z in xx));U=uniqueM(A,3,2,1)
 def check(key,W):
  E,b,L,d=W;pr=json.loads(zlib.decompress(base64.b64decode(data[key])));M=vstack([E,-L],format='csr',dtype=np.int64);bc=np.r_[b,-np.asarray(d,np.int64)];y=np.zeros(len(bc),dtype=np.int64)
  for i,n in pr:assert type(i)is int and type(n)is int and n and 0<=i<len(bc)and not y[i];y[i]=n
  assert len(bc)*max(abs(int(v))for v in y)*max(int(abs(M).max()),int(abs(bc).max()))<2**62
  assert np.min(y[len(b):],initial=0)>=0 and max(y@M)<=0 and int(y@bc)>0
  seen.add(key);metrics.append((M.shape[1],int(y@bc)))
 for t in [5,6]:
  S=signednear(A,U,e,T,2,1,4,1,1,14,t,True)
  for i,sg in enumerate(signs):
   su=[sg[j^1]for j in range(14)if sg[j]in(3,4)]
   if t==6 and any(su[2:]):physical.append(i);continue
   W=physA(A,S,2,1,t,sg)
   if t==5 and i<5:check(f'{t}/{i}/root',W[0]);continue
   for nu in product((0,1),repeat=2):
    if su[0]==su[1]and nu==(1,0):continue
    hot=(0,)if t==5 else(0,1);assert t!=5 or su[2]==su[3]
    check(f'{t}/{i}/'+''.join(map(str,nu)),hotSelect(W,hot,nu))
 assert physical==[0,1,3] and seen==set(data) and len(seen)==18
 print('PASS both positive-m2 triangle counts: tau=5 five coarse + three private matches; tau=6 three positive-U4 roots impossible + ten private matches. 18 strict certificates, columns and min margin:',sum(k for k,_ in metrics),min(v for _,v in metrics))
if __name__=='__main__':run()

from pathlib import Path
import sys,json
if not __debug__:raise RuntimeError('assertions required')
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
from moments import strong
from model import model
P=json.loads((D/'prices.json').read_text())
spec=[([1,1,8],1,1,0,18,54),([1,1,8],0,16,1,29,256),([1,8,8],1,29,1,39,396),([1,8,8],0,30,1,43,418)]
assert len(P)==len(spec)
for (ks,z,f,s,ls,lc),rec in zip(spec,P):
 assert rec[:4]==[ks,z,f,s]
 L,b,C,n=(strong if s else model)(3,ks,z,f);v={tuple(k):x for k,x in rec[-1]}
 assert n==ls and len(C[0])==lc and len(v)==len(rec[-1]) and set(v)<=set(L) and all(k[0]!='bound'for k in v)
 def value(c):return sum(y*v.get(k,0)for y,k in zip(c,L))
 gap=-value(b);assert gap>0 and min(map(value,zip(*C)))>=0
 print(ks,z,f,'physical stars',n,'columns',lc,'terms',len(v),'strict gap',gap)
print('PASS.')

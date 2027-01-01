"""Deterministic reconstruction; no optimizer is used."""
from pathlib import Path
import hashlib,json,runpy,sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import core
from math import comb
from functools import lru_cache
from collections import Counter
import numpy as np
rec=json.loads((HERE/'proof.json').read_bytes())
seen=set();cols=0;margins=[];sizes={}
for r in (2,3):
 n,p,gs=core.boards(r);assert (n,p,len(gs))==((544,152,16)if r==2 else(64,60,3))
 # The second level is justified only after the first rejects every inter-A edge.
 for j,(c,e) in enumerate(gs):
  if r==2 and not e:continue
  w=rec[f'{r}:{j}'];seen.add(f'{r}:{j}');assert w['kind']=='cert'
  K,rhs=core.rows(c,e,core.core(c,e))
  v=[0]*len(rhs)
  for i,t in w['v']:
   assert 0<=i<len(v) and v[i]==0 and t;v[i]=t
  mv=int(np.max(abs(K)));mr=int(np.max(abs(rhs)))
  assert sum(map(abs,v))*max(mv,mr)<2**62
  z=np.array(v,dtype=np.int64)
  val=z@K
  assert min(val)>=0 and -int(z@rhs)==w['rhs']>0 and K.shape[1]==w['cols']
  cols+=K.shape[1];margins.append(w['rhs'])
 sizes[r]=len(gs)
assert set(rec)==seen and len(seen)==16 and min(margins)==19 and cols==5222
print('Pair boards 544→152→16; 13 with a cross-edge strictly rejected. Triple 64→60→3→0.')
print('Negative target prices',len(margins),'columns (including slack)',cols,'least margin',min(margins))

# Integer projection of the unchanged original-221 supporting planes
p=Path(sys.argv[1])if len(sys.argv)>1 else HERE.parent/'2027-01-02-native339-gram-interval'/'census.py'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='b69a69157d750bcc555c07be554d45e9b30eb843da66971b0eb46aa10ab381db'
g=runpy.run_path(str(p))
@lru_cache(None)
def local(a,g1,g2,g3,q):
 if a<4:return 0
 r=(a-2)//2
 H=[0]
 for n,maximum in [(g1,2),(g2+q,8),(g3,12)]:
  if not n:continue
  costs=[]
  for t in range(maximum+1):
   J=[j for j in range(t+1) if t+j+(t+2)//3+(t-j+r-1)//r<=a-1]
   if J:costs.append(max(J))
   else:break # lower t always possible if a higher t is
  for _ in range(n):
   N=[-999999]*(len(H)+len(costs)-1)
   for t,j in enumerate(costs):
    for k,h in enumerate(H):
     N[k+t]=max(N[k+t],h+j)
   H=N
 for b in range((len(H)-1)//4,-1,-1):
  if H[4*b]<2*b:continue
  if 3*b>min(comb(a,2)-2*a+9,3*a*a//8):continue
  if 9*b+(2*b+2)//3+4*((b+r-1)//r)+2*int(a%3!=0)>a*(a+1):continue
  return b
 raise AssertionError
def survives(n,f):
 for row in g['rows'](n,f):
  _,_,_,delta,d,M,a,q,gen,c,old,il,_=row
  k=c-2*a;h=M-a-k;j=k-h;x=gen-k
  assert min(x,j,h)>=0 and x+j+h+q==a
  b=min(old,local(a,x,j,h,q))
  if max(gen,il)<=2*b+gen+min(delta-M,2*(d-c)):return True
 return False
prev=[704,701,699,697,694,692,690,687,685]
z=[next(n for n in range(k,k+9) if survives(n,f)) for f,k in enumerate(prev)]
assert z==[704,702,699,697,695,692,690,687,686]
print('T=H=0 original-stock projection; first retained integer per F (not constructions):',z)


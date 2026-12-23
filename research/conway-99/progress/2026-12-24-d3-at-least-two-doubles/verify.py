# Standard library (no rank constraint, no absence assumption, no root existence).
import json,zlib,base64
PRICE=json.loads(zlib.decompress(base64.b64decode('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')))
from itertools import product,combinations
from collections import defaultdict,Counter

from time import time

ZERO=json.loads(zlib.decompress(base64.b64decode('eJzdV22K4zAMvUrp7xr0LXmvUnqSZe++stNmhtk4zTYpw65RIGBZkqX3pOTnGc4/Tle5nErtCy6naz6HS8G+3mD5X5fCDuzfHcX/LLfb5XTGhnPFO9BV6dJhv12ODcrRcYseKT4HB2P4OrXQw90Oih1RmGK3meIoqrNR5mDur0pIq+5Nt7oXCNnCrdaenOdgotow60yUkT6xpqvVLSKBdXS9UI/D8bZJOlGoEaW36saUqJA7V0y6vPq8FowgYexBLIUk6p+6YaH1Yr4gqDyoP4fAyymZpZBAM5OodaQJqEpcp93qWrnRZN77U0LtKy+IAmWUcGREmA+IQMUeBzP4CMj3kxZh08nyEeNyFcon5cHFw4PT4cNxuV92QRUNYMhTywx+I8e4c4zpPo3ctHEsk7VZNrrDCIL1An3khKXSbBoriNt+rI7EK5uOt1lRfFQhamff/S0pzFStAcmVtWHOQCKad2LbYqGISW00QzfHOuIW12wWc43UBdrFixHycHYVqQYzuClp02ZnIc20Lp5Bypk2dcPyUF+2bFi9hYMQRlW6/nTxBeXgVOo6w6T8DQQPls41mbhmd65RzZtc89kuC/dGUmhrsZ45/OVLetf0j5Ilv9slEcFDULBk6443Ma7wlJ0+TwKq9j5voq17UzbxytMHmrUJNO+oglYdNaiujROP9JH4z+9OffX/L31aGtz2+yphXSvbU46n5j0qLX/FPKpVHmcKQ6PvqOcV8lzRRpeOo82+wKDa25bm548uNgOWoB1Q2SW326/fH/3G4A==')))
def go(t,ds,sgn=1,exact=False,want_cols=False):
 expected,total,L=PRICE['%s,1'%t] if sum(ds[0]) else ZERO[str(t)]
 S=list(product([-1,1],repeat=3)); V=S+[tuple(a*(i==j) for i in range(3)) for j in range(3) for a in (-2,2)]+[(0,0,0)]
 O=36-4*sum(ds[0]);N=[(O-2*(y-x))//2 for x,y in ds];M={(i,j):(N[i]+N[j])//2-O//4 for i,j in combinations(range(3),2)}
 def siz(s):
  J=[j for j in range(3) if s[j]>0]
  if len(J)==3:return t
  if len(J)==2:return M[tuple(J)]-t
  if len(J)==1:
   k,=J;return N[k]-sum(b for j,b in M.items() if k in j)+t
  return O-sum(N)+sum(M.values())-t
 sizes=[siz(s) for s in S]+[m for pair in ds for m in pair]+[99-O-3*sum(ds[0])]
 if min(sizes)<0:return
 NN=15; ids=range(15); Nr=range(14); axes=list(combinations(range(3),2)); roots=[(i,j,h) for i,j in axes for h in [1,-1]]
 rv=[[ (s[i]+h*s[j])//2 for i,j,h in roots] for s in V]; idx=lambda i,j,h:roots.index((i,j,h))
 faces=[]
 for a,b in product([-1,1],repeat=2): # directional face (v0-a v1)/2, (a v1-b v2)/2, (v0-b v2)/2; these sum, up to sign
  faces.append([idx(0,1,-a),idx(1,2,-a*b),idx(0,2,-b)])

 KEYS={}; ub=[];rhs=[]
 def key(tag,b,upper=False):
  n=len(KEYS);KEYS[tag]=n;ub.append(upper);rhs.append(b)
 for i in ids:key(('n',i),sizes[i])
 for i,j in combinations(ids,2):key(('edge',i,j),0)
 for i in Nr:
  for j in range(i,14):key(('A2',i,j),12*sizes[i]*(i==j)+2*sizes[i]*sizes[j])
 for h in range(6):key(('high',h),1,True)
 for a in range(4):key(('face',a),1,True)
 # exactly two distinct faces both paying with edge 01 root shared; pin which sign line and two complementary faces
 root0=idx(0,1,sgn)
 for a,F in enumerate(faces):
  if root0 in F:key(('root',a),1)
 seg=defaultdict(list)
 for z in product(*[range(s+1) for s in sizes[:8]]):
  if sum(z)>14:continue
  u=tuple(sum(x*s[k] for x,s in zip(z,S)) for k in range(3))
  seg[u].append(z)
 dI=[];rows=[];cols=[];dat=[];colwords=[]
 def add(i,word):
  cc=word
  if cc[i]>sizes[i]-1:return
  pos=[sum(cc[j] for j in ids if rv[j][l]==1) for l in range(6)];neg=[sum(cc[j] for j in ids if rv[j][l]==-1) for l in range(6)]
  for l in range(6):
   if rv[i][l]==0:
    if pos[l]!=neg[l] or pos[l]>3:return
   elif rv[i][l]>0:
    if pos[l] or neg[l]!=4:return
   elif neg[l] or pos[l]!=4:return
  ts=[]
  for a,F in enumerate(faces):
   live=[l for l in F if rv[i][l]]; xx=[l for l in F if rv[i][l]==0]
   if len(live)==2 and all(not pos[l] and not neg[l] for l in xx):ts.append((a,root0 in live))
  e={('n',i):1}
  for j in ids:
   if j!=i and cc[j]:e[('edge',min(i,j),max(i,j))]=(1 if i<j else -1)*cc[j]
  ones=[p for p in Nr if cc[p]]
  for j in ones:
   for k in ones:
    if k>=j:e[('A2',j,k)]=cc[j]*cc[k]
  if i<14:
   for j in range(i,14):
    if cc[j]:e[('A2',i,j)]=e.get(('A2',i,j),0)+cc[j]
  for j in range(6):
   if pos[j]==3 and rv[i][j]==0:e[('high',j)]=1
  for a,rr in ts:
   e[('face',a)]=1
   if ('root',a) in KEYS and rr:e[('root',a)]=1
  c=len(colwords);colwords.append((i,word))
  assert sum(L[KEYS[k]]*v for k,v in e.items())>=0
 for i,s in enumerate(V):
  if not sizes[i]:continue
  for d in product(*[range(1+sizes[j]) for j in range(8,14)]):
   if any(abs(3*(i==9+2*k)-d[2*k+1]-s[k])>1 for k in range(3) if ds[k][1]==2):continue
   if i<8 and any(d[2*k+(s[k]==1)] for k in range(3)):continue
   if 8<=i<14 and (d[(i-8)^1]!=sizes[8+((i-8)^1)] or sum(d)!=d[(i-8)^1]):continue
   target=tuple(-4*s[k]-2*(d[2*k+1]-d[2*k]) for k in range(3))
   for z in seg.get(target,[]):
    if sum(z)+sum(d)>14:continue
    if i<8 and any(x and sum(a!=b for a,b in zip(s,S[j]))<2 for j,x in enumerate(z)):continue
    if 8<=i<14 and (sum(z)!=8-2*sum(d) or any(x and s[(i-8)//2]*S[j][(i-8)//2]>0 for j,x in enumerate(z))):continue
    add(i,tuple(z)+d+(14-sum(z)-sum(d),))

 assert all(L[r]==0 for k,r in KEYS.items() if k[0] not in ('n','edge','A2'))
 assert len(colwords)==expected and sum(x*y for x,y in zip(L,rhs))==total<0
 print(sum(ds[0]),t,expected,total,flush=True)
for t in range(5):go(t,((0,0),)*3)
for t in range(8):go(t,((0,1),)*3)
print('PASS: a physical three-axis D3 has at least two doubled sites per axis.')


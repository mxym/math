# Python standard library. Six physical 018 lines; no assumed paid ticket.
import json,base64,zlib
PRICE=json.loads(zlib.decompress(base64.b64decode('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')))
from itertools import product,combinations
from collections import defaultdict,Counter

from time import time
t0=time()
def go(t,sgn=1,exact=False,want_cols=False):
 expected,tot,L=PRICE[str(t)]
 S=list(product([-1,1],repeat=3)); V=S+[tuple(a*(i==j) for i in range(3)) for j in range(3) for a in (-2,2)]+[(0,0,0)]
 sizes=[[6-t,1+t,5-t,t][s.count(1)] for s in S]+[1,2]*3+[66]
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
   if any(abs(3*(i==9+2*k)-d[2*k+1]-s[k])>1 for k in range(3)):continue
   if i<8 and any(d[2*k+(s[k]==1)] for k in range(3)):continue
   if 8<=i<14 and (d[(i-8)^1]!=sizes[8+((i-8)^1)] or sum(d)!=d[(i-8)^1]):continue
   target=tuple(-4*s[k]-2*(d[2*k+1]-d[2*k]) for k in range(3))
   for z in seg.get(target,[]):
    if sum(z)+sum(d)>14:continue
    if i<8 and any(x and sum(a!=b for a,b in zip(s,S[j]))<2 for j,x in enumerate(z)):continue
    if 8<=i<14 and (sum(z)!=8-2*sum(d) or any(x and s[(i-8)//2]*S[j][(i-8)//2]>0 for j,x in enumerate(z))):continue
    add(i,tuple(z)+d+(14-sum(z)-sum(d),))

 assert len(colwords)==expected and sum(x*y for x,y in zip(rhs,L))==tot<0
 assert min(v for u,v in zip(ub,L) if u)>=0
 assert all(L[i]==0 for k,i in KEYS.items() if k[0]=='root')
 print(t,expected,tot)
for t in (0,1,3,4,5):go(t)
print('PASS: every d=3 no022 D3 has exactly two all-majority triple signs.')


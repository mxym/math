# Standard library (no rank constraint, no absence assumption, no root existence).
import json,zlib,base64
PRICE=json.loads(zlib.decompress(base64.b64decode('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')))
from itertools import product,combinations
from collections import defaultdict,Counter

from time import time

def go(t,ds,sgn=1,exact=False,want_cols=False):
 mcount=sum(y==2 for x,y in ds)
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
 if (mcount,t) in [(0,3),(0,4),(1,3)]:return
 expected,total,L=PRICE['%s,%s'%(mcount,t)]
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
 print(mcount,t,expected,total,flush=True)
for m in range(4):
 for t in range(9):go(t,tuple([(0,2)]*m+[(1,1)]*(3-m)))
print('PASS d=2/no022: only (0,3), (0,4), (1,3) remain, first two equivalent by a sign flip.')


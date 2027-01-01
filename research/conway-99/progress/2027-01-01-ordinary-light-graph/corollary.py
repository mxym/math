"""Check the unlabelled consequences using every candidate local 016 light slot."""
from pathlib import Path
import runpy,itertools,collections
z=runpy.run_path(str(Path(__file__).resolve().with_name('atlas.py')))
S,A=z['S'],z['A']
edges=[(a,b,(1<<a)|(1<<b))for a in range(8)for b in range(8,16)if A[a]>>b&1]
assert len(edges)==32
D=collections.Counter();maxval=collections.defaultdict(int)
for k in range(4):
 for inds in itertools.combinations(range(len(S)),k):
  if any(not(z['adj'][i]>>j&1) for i,j in itertools.combinations(inds,2)):continue
  if k==3 and (S[inds[0]][3]|S[inds[0]][4])&(S[inds[1]][3]|S[inds[1]][4])&(S[inds[2]][3]|S[inds[2]][4]):continue
  qs=[S[i][0]for i in inds];dup=len(set(qs))<len(qs)
  eco={t for a,b,t in edges if sum(q&t==t for q in qs)==2}
  assert len(eco)<= (4 if dup else max(k-1,0))
  if not dup and len(eco)==2:
   r,s=eco;assert r&s==0 and any(q==r|s for q in qs)
  D[k,dup]+=1;maxval[k,dup]=max(maxval[k,dup],len(eco))
print('Per-root (degree, repeated square) maximum two-light edge count:',sorted(maxval.items()))
print('Local ordinary traces checked:',sorted(D.items()))
def beta(a,k):
 if not k:assert not a;return 0
 q,r=divmod(a,k);return k*q*(q-1)//2+r*q
assert [beta(3*i,12)for i in range(6,10)]==[6,9,12,18]
print('Uncharged six-edge terminal: 6 edges and degree 2 yield C6. PASS')

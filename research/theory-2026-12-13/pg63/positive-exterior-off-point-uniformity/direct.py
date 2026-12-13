"""Check the stored clique rows by direct projective secants in seven coordinates."""
from verify import *
from pathlib import Path
from functools import lru_cache
import json
assert __debug__
@lru_cache(None)
def line(x,y):
 assert len(x)==len(y)==7 and x!=y
 return tuple(norm(tuple((u+c*v)%3 for u,v in zip(x,y)))for c in (1,-1))
V=list(product(range(3),repeat=5))
pi=[(1,1),(1,2)]
pools=[[norm(y+e) for y in V]for e in pi]
def build(j,m,s):
 p=P[j];d=p.index(1);pts=[]
 for i,x in enumerate(Hill):
  if m>>i&1:continue
  r=dot(p,x)
  if bool(r)!=any(s):continue
  y=x[:d]+x[d+1:]
  if r:y=tuple(q*r%3 for q in y)
  pts.append(norm(y+s))
 return pts
def check():
 banks={};A0=[]
 for line0 in Path('verify.log').read_text().splitlines():
  if line0.startswith('ROW '):A0.append(int(line0.split()[1]))
  if line0.startswith('REP '):
   key=tuple(map(int,line0.split()[1:4]));banks[key]=A0;A0=[]
 assert len(banks)==13
 rows=json.loads(Path('flags.json').read_bytes())
 tasks=sorted({(tuple(k),h,j)for src,seq in rows for p,k,h in seq for j in range(len(banks[tuple(k)]))})
 D=json.loads(Path('joint.json').read_bytes())
 assert tasks==[(tuple(key),h,j)for key,h,j,c,z,cl in D]
 F=Counter();pairs=0
 for (d,i,k),M,j,c,z,cl in D:
  m=banks[d,i,k][j]
  assert m&allcuts[d]==M&allcuts[d]==(1<<i)|(1<<k)
  K=build(d,M,(0,0));A=build(d,M,(1,0));B=build(d,m,(0,1))
  assert len(K)==18 and len(A)==28 and len(B)==27 and build(d,m,(0,0))==K
  fixed=set(K+A+B)
  assert len(fixed)==73
  # The fixed points have transverse coordinates in {0,e,f};
  # only e versus f pairs can forbid points in the two residual rays.
  taken={p for x in A for y in B for p in line(x,y)}
  C,Z=[[v for v in group if v not in taken]for group in pools]
  assert len(C)==c and len(Z)==z
  J=C+Z
  assert sorted(v for Q in cl for v in Q)==list(range(c+z))
  for Q in cl:
   for a,b in combinations(Q,2):
    assert any(x in fixed for x in line(J[a],J[b]));pairs+=1
  F[len(cl)]+=1
 assert max(F)==39 and len(tasks)==1344
 print('CHECK',len(D),sorted(F.items()),pairs)
 print('PASS')
if __name__=='__main__':check()

"""Independent verifier: fix one point on the second strong edge, NOT both; exhaust its possible partners."""
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import os
def dot(x,y):
 return (x[0]*y[0]+x[1]*y[1]+x[2]*y[2]+3*x[3]*y[3])%7
def solve():
 X=[(t,v)for t in (3,4) for v in product(range(7),repeat=4) if (dot(v,v)+4*t)%7==0];n=len(X);assert n==700
 b=[0]*n;h=[0]*n
 for i,(t,v)in enumerate(X):
  for j in range(i):
   z,w=X[j];s=(2*(t+z)+dot(v,w))%7
   if s in(2,5):b[i]|=1<<j;b[j]|=1<<i
   if s in(3,4):h[i]|=1<<j;h[j]|=1<<i
 def ids(m):
  while m:
   x=m&-m;yield x.bit_length()-1;m^=x
 ct=[0]*8;node=[0]*8
 def visit(c,k,stack):
  node[k]+=1
  if k==7:raise AssertionError(stack)
  if c.bit_count()<2*(7-k):return
  ct[k]+=1
  while c:
   u=c&-c;c^=u;i=u.bit_length()-1
   for j in ids(c&h[i]):
    visit(c&b[i]&b[j],k+1,stack+[(i,j)])
 for t in (3,4):
  i=next(k for k,(s,_)in enumerate(X)if s==t)
  for j in ids(h[i]):visit(b[i]&b[j],2,[(i,j)])
 print('fixed one nonanchor point per norm; nodes by pair count:',node[2:8],'; internal:',ct[2:7],flush=True)
 assert node[2:8]==[406,101444,117039,25064,0,0] and ct[2:7]==[406,15428,10225,0,0]
 def first_six(c,k,stack):
  if k==6:return stack
  if c.bit_count()<2*(6-k):return
  while c:
   u=c&-c;c^=u;i=u.bit_length()-1
   for j in ids(c&h[i]):
    found=first_six(c&b[i]&b[j],k+1,stack+[(i,j)])
    if found:return found
 for i in (0,350):
  for j in ids(h[i]):
   found=first_six(b[i]&b[j],2,[(i,j)])
   if found:
    assert len(found)==5 and all(h[v]>>w&1 for v,w in found)
    assert all(b[x]>>y&1 for s,A in enumerate(found) for B in found[s+1:] for x in A for y in B)
    print("finite six-pair witness (first pair implicit):",found,flush=True)
    return
 raise AssertionError('missing a six-pair finite witness')
if __name__=='__main__':
 solve()
 with TemporaryDirectory()as d:
  exe=Path(d)/'census'
  run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(Path(__file__).resolve().with_name('verify.cpp')),'-o',str(exe)],check=True)
  ans=run([str(exe)],capture_output=True,text=True,check=True).stdout.strip()
  assert ans=='starts 10 10 7182 49582 41048 10360 0 0 0 0 0';print(ans,flush=True)

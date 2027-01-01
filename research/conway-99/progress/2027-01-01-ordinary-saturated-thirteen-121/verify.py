from itertools import product
from math import comb
from pathlib import Path
from functools import lru_cache
import tempfile,sys,subprocess,os
if not __debug__:raise RuntimeError("enable assertions")
base=Path(__file__).resolve().parent
def hist(P):
 for k in range(39):
  for u in range(39-k):
   for v in range(39-k-u):
    t=1+2*k+u-2*v
    w=38-k-u-t-v
    if min(t,w)>=0 and u+3*w+6*t+10*v==P:
     assert k+2*u+3*w+4*t+5*v==115
     yield k,u,w,t,v
def types(H,p):
 L=lambda t:comb(t,2)-max(0,t-6)
 for c in range(2,13-p):
  for r in range(p,13-p-c):
   for h1,h2,h4,h5 in product(*(range(min(c,H[i])+1)for i in (0,1,3,4))):
    h3=c-h1-h2-h4-h5
    if h3<0 or h3>H[2]:continue
    h=(h1,h2,h3,h4,h5)
    if p and h5>1:continue
    v=[i for i,n in enumerate(h,1)for _ in range(n)]
    total=sum(v)+r
    if total%3:continue
    a=total//3
    if not 1<=a<=23 or r>a or not p and a<11:continue
    if 3*a>L(c+r) or 3*a-2*r>L(c):continue
    x=[max(0,2*t+1-c,t-a+r)for t in v]
    if any(w>min(r,t)for w,t in zip(x,v)):continue
    plus=sorted(max(0,2*t+2-c-w)for w,t in zip(x,v)if 2*t+2-c<=min(r,t))
    f=max(0,2*(c-6))
    if len(plus)<f or sum(x)+sum(plus[:f])>2*r:continue
    # a full edge of load 5 must meet the lone tip.
    yield (a,r,c,h1,h2,h4,h5)

# Partition the paired tips into multisets. Reject only by exact bounds
# on the specified linear forms over all remaining individual types.
def cols(t):
 a,r,c,h1,h2,h4,h5=t
 return (*t,3*a+r+4*h1+2*h2-2*h4-4*h5,a-r,3*a+r,2*c-a+r)
def sub(t,u):return tuple(a-b for a,b in zip(t,u))
def populations(H):
 U=list(types(H,0)); T=list(types(H,1))
 T.sort(key=lambda t:(-sum(t[3:]),-cols(t)[7],t))
 V=list(map(cols,T))
 bounds=[[(min(L),max(L))for L in zip(*V[i:])]for i in range(len(V))]
 @lru_cache(None)
 def rec(n,i,z):
  if n==0:return ((),) if not any(z)else ()
  if i==len(T)or any(x<n*l or x>n*h for x,(l,h)in zip(z,bounds[i])):return ()
  other=rec(n,i+1,z)
  w=sub(z,V[i])
  if min(w[:7])<0:return other
  return other+tuple((T[i],)+r for r in rec(n-1,i,w))
 total=(92,46,76,2*H[0],2*H[1],2*H[3],2*H[4])
 for t in U:
  if t[-1]==H[4]:
   for r in rec(12,0,cols(sub(total,t))):yield(t,)+r
 rec.cache_clear()
def put(H,z,d):
 idx={}
 def key(p,t):return idx.setdefault((p,)+t,len(idx))
 def row(x):return ' '.join(map(str,x))+'\n'
 s=''.join(row([key(int(i>0),t)for i,t in enumerate(r)])for r in z)
 f=d/'types'
 with f.open('w') as out:
  for (p,a,b,c,n1,n2,n4,n5),u in idx.items():
   out.write(row([u,p,12-p-c-b,a,b,c,n1,n2,n4,n5]))
 assert len(idx)<900
 return s

def main(d):
 exe=d/'check'
 subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++17',
                 '-fsanitize=undefined,bounds','-fno-sanitize-recover=all',
                 base/'rows.cpp','-o',exe],check=True)
 for P in range(119,121):
  for H in hist(P):
   z=list(populations(H))
   inp=put(H,z,d)
   r=subprocess.run([exe,d/'types'],input=inp,text=True,stdout=subprocess.PIPE,check=True)
   count,passed,nodes,leaves=map(int,r.stdout.split())
   assert count==len(z) and leaves==0
   print(P,H,'populations',count,'after local propagation',passed,
         'nodes',nodes,'unexcluded',leaves,flush=True)
if __name__=="__main__":
 with tempfile.TemporaryDirectory()as td:main(Path(td))
 print('PASS')


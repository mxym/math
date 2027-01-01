from itertools import product
from math import comb
from pathlib import Path
from functools import lru_cache
import tempfile,sys,subprocess,os
if not __debug__:raise RuntimeError("enable assertions")
base=Path(__file__).resolve().parent
def types(H,p):
 L=lambda t:comb(t,2)-max(0,t-6)
 for c in range(2,13-p):
  for r in range(0,13-p-c):
   for h1,h2,h4,h5 in product(*(range(min(c,H[i])+1)for i in (0,1,3,4))):
    h3=c-h1-h2-h4-h5
    if h3<0 or h3>H[2]:continue
    h=(h1,h2,h3,h4,h5)
    if p and h5>1:continue
    v=[i for i,n in enumerate(h,1)for _ in range(n)]
    total=sum(v)+r
    if total%3:continue
    a=total//3
    if not 1<=a<=23 or r>a or not p and a<8:continue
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
 total=(88,44,76,2*H[0],2*H[1],2*H[3],2*H[4])
 for t in U:
  if t[-1]==H[4]:
   for r in rec(12,0,cols(sub(total,t))):
    if sum(q[1]==0 for q in r)<=2:yield(t,)+r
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

def main():
 H=(0,4,34,0,0)
 with tempfile.TemporaryDirectory()as td:
  d=Path(td)
  Z=list(populations(H))
  assert len(Z)==330142
  data=put(H,Z,d).splitlines(True)
  del Z
  subprocess.run([os.environ.get('CXX','g++'),'-std=c++17','-O3',base/'rows.cpp','-o',d/'test'],check=True)
  a=[0]*5
  for i in range(0,len(data),512):
   b=data[i:i+512]
   r=subprocess.run([d/'test',d/'types'],input=''.join(b),text=True,capture_output=True,check=True)
   t=list(map(int,r.stderr.split()))
   assert len(t)==5 and len(b)==t[0] and not r.stdout and t[3:]==[0,0]
   a=[w+v for w,v in zip(a,t)]
   if not i%8192:print('checked',a,flush=True)
  print('PASS 22 lines, 13 tips, 38 pairs; at least 107 collisions',a,flush=True)
if __name__=='__main__':main()


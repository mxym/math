from itertools import product,permutations
from collections import defaultdict
def autos(rows):
 n=[set() for _ in range(24)]
 for i,r in enumerate(rows):
  for j in range(12):
   if (r>>j)&1:n[i].add(12+j);n[j+12].add(i)
 ends=[0,1,12,13]
 def go(v,old):
  a=[v];u=v
  while 1:
   nx=sorted(n[u]-{old})
   if not nx:return a
   w=nx[0]
   if w==v:return a
   a.append(w);old,u=u,w
 paths={u:go(u,-1) for u in ends}
 used=set().union(*paths.values())
 cyc=[]
 while len(used)<24:
  c=go(min(set(range(24))-used),-1);cyc.append(c);used.update(c)
 gs=[]
 for t,z in product(range(2),repeat=2):
  dest={v:((v%12)^z)+12*((v//12)^t) for v in ends}
  pi={};ok=True
  for v in ends:
   a,b=paths[v],paths[dest[v]]
   if len(a)!=len(b) or b[-1]!=dest[a[-1]]:ok=False;break
   pi.update(zip(a,b))
  if not ok:continue
  for turn in permutations(range(len(cyc))):
   if any(len(cyc[i])!=len(cyc[j]) for i,j in enumerate(turn)):continue
   opts=[]
   for i,j in enumerate(turn):
    a=cyc[i];b=cyc[j];L=len(a);opts.append([[(a[m],b[(r+s*m)%L]) for m in range(L)] for r in range(L) if ((b[r]//12)^t)==a[0]//12 for s in(-1,1)])
   for vals in product(*opts):
    g=dict(pi)
    for v in vals:g.update(v)
    assert sorted(g.values())==list(range(24))
    assert all({g[y] for y in n[x]}==n[g[x]] for x in range(24))
    gs.append((t,z,[g[i]%12 for i in range(24)]))
 assert len(set((t,z,tuple(p)) for t,z,p in gs))==len(gs)
 return gs
def main():
 import sys
 for s in open('shapes'):
  h,r=s.split(';');k=int(h.split()[0]);g=autos(list(map(int,r.split())))
  print(k,len(g))
  for t,z,p in g: print(t,z,*p)
if __name__=='__main__':main()

import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fields import *
def connected_bip(es):
 A=defaultdict(set)
 for a,b in es:A[a].add(b);A[b].add(a)
 z={};nb=0
 for a in A:
  if a in z:continue
  nb+=1;z[a]=0;Q=[a]
  while Q:
   x=Q.pop()
   for y in A[x]:
    if y not in z:z[y]=1-z[x];Q.append(y)
    elif z[y]==z[x]:return False
 return nb==1
def summary(e):
 A=defaultdict(set)
 for x,y in e:A[x].add(y);A[y].add(x)
 cap=[x for x in A if len(A[x])!=2];out={}
 for x in cap:
  for y in A[x]:
   prev=x;z=y;count=1
   while z not in cap:
    prev,z=z,next(v for v in A[z]if v!=prev);count+=1
   if x<z:
    assert (x,z)not in out;out[x,z]=count
 assert len(cap)==4 and len(out)==6 and set(out.values())=={1,2}
 return tuple(sorted(sum(v==2 and x in t for t,v in out.items())for x in cap))
def allq(n):
 alive=[];stats=Counter()
 for j,(es,w,deg)in enumerate(shapes(n)):
  if n==6 and deg[:4]!=(3,3,3,3):continue
  stats['root shapes']+=1
  if any(not any(x)for x in w)or any(w[i]==w[j] and set(es[i])&set(es[j])for i in range(len(es))for j in range(i)):
   stats['zero or repeated']+=1;continue
  if connected_bip(es):
   alive.append((j,es,deg));continue
  assert len(w[0])==2 and all(int(t)==t for v in w for t in v)
  ww=[tuple(map(int,v))for v in w];E=dict(zip(es,ww));gcount=0
  for g in grams(es,ww):
   gcount+=1;U=cells(E,g)
   assert not U or not opts(E,g,U),(n,j,g)
  stats['cell-checked shapes']+=1;stats['labelled Grams']+=gcount
 print('root n=',n,dict(stats),'remaining bipartite shapes',[(j,e)for j,e,d in alive])
 if n==7:assert [j for j,e,d in alive]==[17,25]
 else:assert [j for j,e,d in alive]==[10]
 for j,e,d in alive:
  if d[0]==3:assert summary(e)==((1,1,1,1)if n==6 else(0,2,2,2))
 return alive
allq(6);allq(7)
out=[]
for n in range(78):
 D=114+2*n
 if D<132:continue
 for u in range(n+1):
  for v in range(n//2+1):
   z=n-u-2*v
   if z<0 or z%3:continue
   w=z//3;L=20*u+30*v+30*w
   if L>D:continue
   if D==132 and w>=3:continue # no double-full vertices, so three disjoint marked grids
   extra=(3*D-396)//2;N2=D-L
   out.append((n,u,v,w,99-extra-3*N2))
print('all G=135 inventories with guaranteed special root count',out)
assert min(z[-1]for z in out)==24
print('PASS at a no-full D=4 root only 2 bipartite shapes; 135 grids require >=24 true subdivided-K4 roots.')

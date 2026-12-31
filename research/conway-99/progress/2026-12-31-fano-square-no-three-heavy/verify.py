"""From-zero physical three-arm, square-cap and full center-star enumeration."""
from collections import defaultdict
from itertools import combinations,permutations,product
from collections import Counter
import sys,time
# indices 0,1,2,3 central positive1,2 negative3,7. 10 sites per arm ordered by sign, private at index4 each.
A,B=[4,7,5,6,3],[1,5,2,6,4]
C=[1,2,3,7]
def hit(x,y):return (x&y).bit_count()%2
def base(n):
 G=[0]*(4+10*n)
 def edge(i,j):
  G[i]|=1<<j;G[j]|=1<<i
 for i,j in product(range(2),range(2,4)):edge(i,j)
 for z in range(n):
  i0=4+10*z
  for i in range(5):
   for j in range(2):
    if hit(A[i],C[j+2]):edge(i+i0,j+2)
    if hit(B[i],C[j]):edge(i+5+i0,j)
   for j in range(5):
    if hit(A[i],B[j]):edge(i+i0,j+5+i0)
 return G
def ruled(G):
 for i in range(len(G)):
  for j in range(i):
   if (G[i]&G[j]).bit_count()+(G[i]>>j&1)>2:return True
 return False
def edge(G,i,j):G[i]|=1<<j;G[j]|=1<<i
def arms(G,i,j,a,b,t):
 G=G.copy();p=4+i*10;q=4+j*10
 for h,k in enumerate(a):edge(G,p+h,q+k)
 for h,k in enumerate(b):edge(G,p+5+h,q+5+k)
 if not t:
  edge(G,p+4,q+9);edge(G,p+9,q+4)
 return G
def pairs(t):
 G=base(2);out=[]
 for a,b in product(permutations(range(4 if t else 5)), repeat=2):
  g=arms(G,0,1,a,b,t)
  if ruled(g):continue
  out.append((a,b))
 return out
def amap():
 A0=[1,2]+A;B0=[3,7]+B;em=(0,1,4,5,6,7,8);en=(2,3,9,10,11,12,13)
 L=[];groups=defaultdict(list)
 for flip in (0,1):
  tarA,tarB=(en,em) if flip else (em,en)
  a,b=(B0,A0)if flip else(A0,B0)
  for c in permutations(range(1,8),3):
   if c[0]^c[1]==c[2]:continue
   cv=[(c[0] if t&1 else 0)^(c[1] if t&2 else 0)^(c[2] if t&4 else 0)for t in range(8)]
   invd=[next(y for y in range(8) if all(hit(z,x)==hit(cv[z],y)for z in (1,2,4)))for x in range(8)]
   p=[-1]*14
   for j,x in zip(em,A0):p[j]=tarA[a.index(cv[x])]
   for j,x in zip(en,B0):p[j]=tarB[b.index(invd[x])]
   if max(p[:4])>3:continue
   groups[tuple(p[:4])].append(p)
 return groups
def canon(t):
 P=pairs(t);maps=amap();S=set(P);O=[]
 for a,b in P:
  if (a,b)not in S:continue
  O.append((a,b));e=[(i,j)for i,j in enumerate(a)]+[(i+5,j+5)for i,j in enumerate(b)]
  for gs in maps.values():
   for m,n in product(gs,repeat=2):
    for sw in (0,1):
     ee=[(m[i+4]-4,n[j+4]-4)for i,j in e]
     if sw:ee=[(j,i)for i,j in ee]
     ee.sort();s0=tuple(j for i,j in ee if i<5);s1=tuple(j-5 for i,j in ee if i>=5)
     S.discard((s0,s1))
 assert not S
 return O
def tables(t):
 ps=pairs(t);z={p:i for i,p in enumerate(ps)}
 gs=amap();first=canon(t)
 ab=dict(enumerate(gs));assert len(ab)==8
 maps={};inv={}
 for i,(a,b) in enumerate(ps):
  c=[0]*len(a);d=c.copy()
  for k,v in enumerate(a):c[v]=k
  for k,v in enumerate(b):d[v]=k
  inv[i]=z[(tuple(c),tuple(d))]
 for w,gg in ab.items():
  for x,y in product(range(2),repeat=2):
   data=[]
   for a,b in ps:
    m,n=gs[gg][x],gs[gg][y]
    E=[(m[i+4]-4,n[j+4]-4)for i,j in enumerate(a)]+[(m[i+9]-4,n[j+9]-4)for i,j in enumerate(b)]
    E.sort();data.append(z[(tuple(j for i,j in E if i<5),tuple(j-5 for i,j in E if i>=5))])
   maps[w,x,y]=data
 return ps,z,first,maps,inv
def canon_tri(ts):
 t0,t1,t2=ts;D={t:tables(t)for t in set(ts)}
 perms3=list(permutations(range(3)))
 pairlist=list(combinations(range(3),2))
 def ar(p):
  return [(pairlist.index(tuple(sorted((p[i],p[j])))), p[i]>p[j])for i,j in pairlist]
 perms3=[ar(p)for p in perms3 if [ts[i]for i,_ in ar(p)]==list(ts)]
 ims=[]
 for a in perms3:
  for w in range(8):
   for s in product(range(2),repeat=3):
    arr=[]
    for ij,flip in a:
     i,j=pairlist[ij];T=ts[ij];mp=D[T][3][w,s[i],s[j]]
     if flip:mp=[D[T][4][v]for v in mp]
     arr.append((ij,mp))
    ims.append(arr)
 return D,ims
def reps():
 D,ims=canon_tri((1,1,1));ps,z,first=D[1][:3]
 S=set()
 rr={};n=0
 for line in open('tri34.exact'):
  d=line.split()
  if d[0]!='v':continue
  a,b,c=map(int,d[1:]);num=(z[first[a]],b,c);n+=1
  if num in S:continue
  imgs={tuple(m[num[j]]for j,m in arr)for arr in ims}
  S.update(imgs);rr[min(imgs)]=(a,b,c,len(imgs))
 return rr,n,len(S)
from subprocess import run
from pathlib import Path
from tempfile import TemporaryDirectory
import os
def main():
 src=Path(__file__).resolve().parent
 with TemporaryDirectory()as tmp:
  os.chdir(tmp)
  for name in ('cores','stars'):
   run(['c++','-O3','-std=c++17',str(src/(name+'.cpp')),'-o',name],check=True)
  b0=base(3);o,p=canon(1),pairs(1)
  assert len(o)==34 and len(p)==576
  with open('in','w')as f:
   print(*b0,file=f)
   for v in (o,p):
    print(len(v),file=f)
    for a,b in v:print(*a,*b,file=f)
  with open('in')as i,open('tri34.exact','w')as out:run(['./cores'],stdin=i,stdout=out,check=True)
  rr,n,m=reps();assert (n,m,len(rr))==(31840,313600,1052)
  print('34-root boards: 34 pair representatives; 31840 representatives with pair fixed; 313600 labeled, 1052 orbits',flush=True)
  with open('stars.in','w')as f:
   for a,b,c,orbit in rr.values():
    for t in range(4):
     G=base(3)
     for ij,pp in zip(((0,1),(0,2),(1,2)),(o[a],p[b],p[c])):G=arms(G,*ij,*pp,1)
     G.extend([0]*4)
     for h,(i,j)in enumerate(product(range(2),range(2,4))):edge(G,34+h,i);edge(G,34+h,j)
     for h,(i,j)in enumerate(((34,37),(35,36))):
      if t>>h&1:edge(G,i,j)
     print(a,b,c,t,*G,file=f)
  with open('stars.in')as i,open('out','w')as out:run(['./stars'],stdin=i,stdout=out,check=True)
  rows=[s.split() for s in open('out')]
  assert [int(s[0])for s in rows]==list(range(4208))
  profile=Counter(int(s[7])for s in rows)
  assert (sum(int(s[6])for s in rows),profile)==(2424,{0:4204,1:4})
  assert int(rows[-1][-1])==2608508
  print('4208 capped boards, 2424 with four individual stars, 2608508 modular checks: only four can pass their first star pair and none a second. PASS.')
if __name__=='__main__':main()

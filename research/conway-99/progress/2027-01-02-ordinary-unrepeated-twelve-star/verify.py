"""Enumerate all labelled covers after fixing only a load profile and the first tip."""
from itertools import combinations
from collections import Counter,defaultdict
from pathlib import Path
import sys,tempfile,subprocess,os
if not __debug__:raise RuntimeError('enable checks')
HERE=Path(__file__).resolve().parent
def loads(a):
 if not a:yield ();return
 for j in sorted(set(a[1:])):
  b=list(a[1:]);b.remove(j)
  for s in loads(tuple(b)):yield tuple(sorted(((a[0],j),)+s))
def profile(sig):
 x=min((e for e in set(sig)if 4 in e),key=lambda e:(sig.count(e),e));o=list(sig);o.remove(x)
 return (4,x[0]if x[1]==4 else x[1])+tuple(y for e in o for y in e)
def split(a):
 if not a:yield ();return
 i=a[0]
 for j,k in combinations(a[1:],2):
  if (i^1)in(j,k)or(j^1)==k:continue
  for s in split(tuple(v for v in a if v not in(i,j,k))):yield(1+(1<<i)+(1<<j)+(1<<k),)+s
def gens(r):
 a=list(range(14))
 for k in range(0,14,2):
  if r[k]==r[k+1]:
   p=a.copy();p[k],p[k+1]=p[k+1],p[k];yield p
  for j in range(0,k,2):
   if sorted(r[k:k+2])==sorted(r[j:j+2]):
    p=a.copy();q=(r[k]!=r[j]);p[k:k+2]=[j+q,j+1-q];p[j:j+2]=[k+q,k+1-q];yield p;break
def orbit(rep,r):
 pp=list(gens(r));maps={}
 for p in pp:
  for v in range(1<<14):
   if v.bit_count()!=4:continue
   maps[tuple(p),v]=sum(1<<j for i,j in enumerate(p)if v>>i&1)
 pp=list(map(tuple,pp));seen={rep};q=[rep]
 for t in q:
  for p in pp:
   z=tuple(sorted(maps[p,v]for v in t))
   if z not in seen:seen.add(z);q.append(z)
 return seen
def run(t):
 T=Path(t);types=sorted(set(loads((2,)+(3,)*6+(4,)*7))|set(loads((3,)*8+(4,)*6)))
 assert len(types)==11
 A=list(split(tuple(range(2,14))));assert len(set(A))==len(A)==4960
 with (T/'seeds').open('w')as f:
  for i,s in enumerate(types):
   for k,p in enumerate(A):print(i,k,*profile(s),*p,1,file=f)
 subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++17',str(HERE/'cover.cpp'),'-o',str(T/'cover')],check=True)
 with (T/'seeds').open('rb')as f,(T/'stream').open('wb')as o,(T/'log').open('wb')as log:
  subprocess.run([str(T/'cover'),'100000'],stdin=f,stdout=o,stderr=log,check=True)
 logs=(T/'log').read_text().splitlines();assert len(logs)==54560
 for idx,l in enumerate(logs):
  k,tag,n,sol=l.split();assert int(k)==idx and tag=='%d/%d'%divmod(idx,4960) and int(n)>0
 sol=defaultdict(set);n=0
 for l in (T/'stream').read_text().splitlines():
  i,k,*b=map(int,l.split());r=profile(types[i]);B=tuple(sorted(b))
  assert len(B)==len(set(B))==12 and tuple(sum(bool(v>>t&1)for v in B)for t in range(14))==r
  assert all(v.bit_count()==4 and not(v&(v>>1)&0x1555) for v in B)
  assert all((v&w).bit_count()<=1 for v,w in combinations(B,2))
  assert B not in sol[i];sol[i].add(B);n+=1
 assert n==sum(int(l.split()[3]) for l in logs)==6168
 result=[]
 for l in(HERE/'cores.txt').read_text().splitlines():
  i,norb,*b=map(int,l.split());B=tuple(b);o=orbit(B,profile(types[i]));assert len(o)==norb and o<=sol[i]
  sol[i]-=o;dis=[(a,b) for a,b in combinations(range(12),2)if not(B[a]&B[b])]
  assert len({i for ab in dis for i in ab})==2*len(dis)
  result.append((i,norb,len(dis)))
 assert not any(sol.values())
 assert sorted(result)==sorted([(5,24,5),(7,1152,6),(7,2304,6),(7,2304,6),(7,384,6)])
 print('PASS: 11 load profiles, 54,560 physical-root partitions, 6,168 labelled covers, 5 physical mate-permutation orbits. Disjoint-block edges always form a matching.',result)
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as t:run(t)

"""Verify all 360 fixed load profiles, without restricting the 4,960 root partitions."""
from itertools import combinations
from collections import Counter,defaultdict
from pathlib import Path
import os,sys,tempfile,subprocess
HERE=Path(__file__).resolve().parent
assert __debug__
def loads(a):
 if not a:yield ();return
 for j in sorted(set(a[1:])):
  b=list(a[1:]);b.remove(j)
  for s in loads(tuple(b)):yield tuple(sorted(((a[0],j),)+s))
def profile(sig):
 x=min((e for e in set(sig)if 4 in e),key=lambda e:(sig.count(e),e));o=list(sig);o.remove(x)
 return (4,x[0]if x[1]==4 else x[1])+tuple(y for e in o for y in e)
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

def profiles():
 shapes=set()
 for e in range(4):
  raw=(2,)*e+(3,)*(8-2*e)+(4,)*(6+e)
  for i,j in set(combinations(raw,2)):
   p=list(raw);p.remove(i);p.remove(j);p.extend((i+10,j+10))
   for sig in loads(tuple(sorted(p))):
    if all(min(a)<10 for a in sig):shapes.add(sig)
 return sorted(shapes)

def run(t):
 t=Path(t);S=profiles();assert len(S)==360
 with (t/'profiles').open('w')as f:
  for i,s in enumerate(S):print(i,*profile(s),file=f)
 subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++17',str(HERE/'cover.cpp'),'-o',str(t/'cover')],check=True)
 with (t/'profiles').open('rb')as i,(t/'boards').open('wb')as o,(t/'log').open('wb')as log:subprocess.run([str(t/'cover')],stdin=i,stdout=o,stderr=log,check=True)
 a=(t/'log').read_text().splitlines();assert len(a)==360
 sol=defaultdict(set)
 for idx,l in enumerate(a):
  i,count,n,g=map(int,l.split());assert i==idx and count==4960 and n>=4960
 for l in(t/'boards').read_text().splitlines():
  i,j,*b=map(int,l.split());B=tuple(sorted(b));r=profile(S[i]);assert len(set(B))==len(B)==12 and B not in sol[i]
  assert all(v.bit_count()==4 and not(v&(v>>1)&0x1555)for v in B)
  assert all(sum(v>>k&1 for v in B)==r[k]%10 for k in range(14))
  u,v=[k for k in range(14)if r[k]>=10]
  for h,k in combinations(range(14),2):
   n=sum((z>>h&z>>k)&1 for z in B)
   assert n==2 if(h,k)==(u,v)else n<=1
  sol[i].add(B)
 assert all(len(sol[i])==int(l.split()[-1])for i,l in enumerate(a))
 assert sum(len(z)for z in sol.values())==2416
 freq=Counter();stats=Counter()
 for l in(HERE/'cores.txt').read_text().splitlines():
  i,n,*b=map(int,l.split());B=tuple(b);r=profile(S[i]);O=orbit(B,r);assert len(O)==n and O<=sol[i];sol[i]-=O
  f=tuple(sorted(v%10 for v in r if v>=10));freq[sum(v%10==2 for v in r),f]+=1
  D={a for a in combinations(range(12),2)if not B[a[0]]&B[a[1]]};deg=[sum(v in z for z in D)for v in range(12)]
  tr=sum(all(z in D for z in combinations(a,2))for a in combinations(range(12),3))
  assert len(D)==7-sum(v%10==2 for v in r);stats[max(deg),tr]+=1
 assert not any(sol.values())
 assert freq=={(0,(4,4)):26,(0,(3,4)):11,(1,(4,4)):2,(1,(3,4)):1}and stats=={(2,0):32,(3,0):6,(2,1):2}
 print('PASS:',len(S),'profiles x',4960,'=',len(S)*4960,'root partitions; nodes',sum(int(l.split()[2])for l in a),'; 2416 labelled exact boards; 40 physical classes.')
 print('load-two count and marked loads:',sorted(freq.items()))
 print('maximum disjoint-block degree and triangles:',sorted(stats.items()))
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as t:run(t)

"""Complete rooted masks, both fixed positive ports distinguished. Standard library."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rowgen import ix,pairs,gen
from collections import Counter
def bits(v):
 while v:
  a=v&-v;yield a.bit_length()-1;v^=a
def perm(g):return (0,*[x+1 for x in g],*[ix[tuple(sorted((g[i],g[j])))]for i,j in pairs])
def im(x,g):return sum(1<<g[i]for i in bits(x))
S=set(rec[-1]for rec in gen()if rec[0]==1);assert len(S)==20160
small=[]
for i in [*range(4,14,2),*range(5,12,2)]:
 g=list(range(14))
 if i%2==0:g[i:i+2]=[i+1,i]
 else:g[i-1:i+3]=[i+1,i+2,i-1,i]
 small.append(perm(g))
left=S.copy(); reps=[]
while left:
 x=min(left);o=[x];left.remove(x)
 for y in o:
  for g in small:
   w=im(y,g)
   if w in left:left.remove(w);o.append(w)
 reps.append((x,len(o)))
assert [n for _,n in reps]==[1920,1920,1920,1920,3840,3840,3840,960]
C=[im(x,perm((0,1,3,2,*range(4,14))))for x in S]
N=(1<<15)-32;L=sum(1<<ix[0,j]for j in range(4,14));T=sum(1<<ix[i,j]for i,j in pairs if i>=4)
I0=(1<<2)|(1<<ix[0,2])|(1<<ix[0,3]);hist=Counter();ncase=0
for b,m in reps:
 for c in C:
  I=b&c; x=(I&N).bit_count();r=(I&T).bit_count();j=(I&L).bit_count()
  assert I==(I0|(I&N)|(I&T)|(I&L)) and (L&~(b|c)).bit_count()==j
  s=27-I.bit_count();assert s==24-x-r-j and j>=x
  for t in bits(I&N):assert (L&~(b|c)) >> ix[0,t-1]&1
  # At each of the two other positives all exclusive private signs are directly read by a marked sum.
  assert (b&sum(1<<ix[2,i]for i in range(4,14))).bit_count()==5
  assert not c&sum(1<<ix[2,i]for i in range(4,14))
  hist[s]+=m
  if r>j*(j-1)//2:continue # independent physical codegree test; not assumed of raw masks
  if s<=21:assert j>=2
  if s==22:assert r==0 and (x,j)in ((0,2),(1,1))
  if s==21 and r==1:assert x==0 and j==2
  ncase+=1
assert sum(hist.values())==20160**2 and sorted(hist)==list(range(10,25))
assert [hist[s]for s in range(10,25)]==[20160,131520,683520,1757760,3704640,8385600,18692160,37520640,63207360,77025600,82634880,61271040,37031040,13345920,1013760]
# Norms of primal and secondary transfers; test no orientation weighting is implicit.
for s in range(10,25):
 R=23+2*s-28;Y=26+26+2*(26-s)+23-44;Z=39+Y-2*(7+18)
 assert (R,Y,Z)==(2*s-5,83-2*s,72-2*s)
 assert Z+23-28==67-2*s and Z+50-56==66-2*s
for x in range(5):
 for r in range(6):
  for j in range(6):
   s=24-x-r-j
   if j<x or r>j*(j-1)//2:continue
   if 14<=s<=22:assert j>=2 or (s,j,x,r)==(22,1,1,0)
print('PASS 20160 masks; 8 ordered-port orbits, 161280 representatives, 406425600 labelled pairs; 15 distance layers;',ncase,'representatives pass stated pair-label codegree test')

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

flip=perm((1,0,3,2,*range(4,14)))
C=[im(w,flip)for w in S]
near=(1<<15)-32;T=sum(1<<ix[u,v]for u,v in pairs if u>=4)
core=sum(1<<ix[u,v]for u in (0,1)for v in (2,3))
cross=(1<<ix[0,3])|(1<<ix[1,2]);hist=Counter();xs=Counter()
def wing(w,i):return sum(1<<k for k in range(10)if w>>ix[i,k+4]&1)
for b,m in reps:
 X=wing(b,0);Y=1023^wing(b,2)
 assert X.bit_count()==Y.bit_count()==5 and (X&Y).bit_count()<=1
 for c in C:
  a=(b&c&near).bit_count();r=(b&c&T).bit_count()
  assert ((b&c)&~(near|T))==cross and a+r<=9
  s=30-(b&c).bit_count()
  assert s==28-a-r and r<=(2+a)*(1+a)//2
  U=1023^wing(c,1);V=wing(c,3)
  assert U.bit_count()==V.bit_count()==5 and (U&V).bit_count()<=1
  assert (X&V).bit_count()>=a and (U&Y).bit_count()>=a
  if s<=23:assert a>=2
  n=2*s-14;assert n+11==2*s-3
  # The shifted charge-four field when there is a negative double has at least 4-a defects.
  if a<4 and 4-a>s-20:continue
  if s==21:assert a>=3
  xs[s,a]+=m
  hist[s]+=m
assert min(hist)==19 and max(hist)==28
print('PASS all 8 root orbits, 161280 representatives, 406425600 labelled; two diagonal 5-set signs and both off-diagonal bounds')
print('necessary populations by half-distance after double-shift, prior to L exclusions:',sorted(hist.items()))
from itertools import product
for a,b,c,d in product((0,1),repeat=4):
 k=a+b+c+d;M=a*b+c*d+a*c+b*d;H=a*d+b*c
 assert M+H==k*(k-1)//2 and M>=2*k-4 and H>=k-2 and a*b*c*d>=k-3
print('PASS 16 deduplicated occupancies and orientation accounting')

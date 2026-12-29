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
print(len(reps),len(S))
for x,n in reps:print(x & ((1<<64)-1),x>>64,n)
for x in sorted(S):print(x & ((1<<64)-1),x>>64)

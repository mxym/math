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
from itertools import combinations
print(len(reps))
for b,m in reps:
 BN=[ix[0,i]for i in range(2,14)if b>>ix[0,i]&1]
 GN=[ix[i,j]for i,j in pairs if i>=2 and b>>ix[i,j]&1]
 val=list(range(15))+BN+[ix[1,2]]+GN
 assert len(val)==33 and len(set(val))==33 and sum(b>>i&1 for i in val)==24
 xy=[next((u,v)for u,v in pairs if ix[u,v]==k)for k in val[15:]]
 zz=lambda v:(b>>v)&1
 print(m,*[zz(v)for v in val],*[i for uv in xy for i in uv])

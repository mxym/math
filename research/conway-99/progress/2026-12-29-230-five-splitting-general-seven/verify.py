from itertools import product,permutations
from collections import defaultdict
from hashlib import sha256
def extensions(a,k,n1,n2,cap):
 width=len(a)//2
 def side(off):
  m=defaultdict(list)
  for y in product(*(range(max(p-cap,0),min(p,cap)+1) for p in a[off:off+width])):
   v=(sum(y),)+tuple(sum(q for j,q in enumerate(y)if (j+off)>>b&1)for b in range(k))
   if v[0]<=n1 and all(d<=n2 for d in v[1:]):m[v].append(y)
  return m
 left,right=side(0),side(width);goal=(n1,)+(n2,)*k
 for g,x0s in left.items():
  for x0,x1 in product(x0s,right.get(tuple(v-j for v,j in zip(goal,g)),())):
   x=x0+x1
   yield tuple(u-v for u,v in zip(a,x))+x
def tables(c):
 n,k,p=((36,18,9),(39,20,10))[c]
 four=set();allq=set()
 for a in range(p+1):
  x=[(n-3*k+3*p-a,k-2*p+a,p-a,a)[s.bit_count()] for s in range(8)]
  if min(x)<0 or max(x)>6:continue
  for m in extensions(x,3,k,p,3):
   if c and m[15]>2:continue
   four.add(m)
 for m in sorted(four):
  for q in extensions(m,4,k,p,2):
   u=[v+(c==1 and s==31) for s,v in enumerate(q)]
   if any(u[s]+u[s^1<<i]>3 for s in range(32) for i in range(5)):continue
   if any(v==2 and sum(q[s^1<<i]for i in range(5))+(c==1 and s==31)>6 for s,v in enumerate(q)):continue
   allq.add(bytes(q))
 return len(four),allq
def maps(c):
 for pm in permutations(range(5)):
  b=[sum((s>>i&1)<<pm[i]for i in range(5))for s in range(32)]
  for h in ([0] if c else range(32)):
   yield [v^h for v in b]
def census(c):
 pm=list(maps(c));nf,full=tables(c);sz=len(full); reps=[]
 while full:
  a=min(full); reps.append(a)
  orbit=set(bytes(a[v]for v in p)for p in pm)
  assert orbit<=full
  full-=orbit
 S=''.join(''.join(map(str,a))+'\n'for a in reps)
 return nf,sz,len(reps),S
if __name__=='__main__':
 for c in (0,1):
  nf,sz,total,s=census(c);print(c,nf,sz,total,sha256(s.encode()).hexdigest(),flush=True);print(s.strip(),flush=True)
  assert total==(4,3)[c]


from collections import defaultdict
from functools import lru_cache
from math import comb
from itertools import combinations_with_replacement
@lru_cache(None)
def states(n):
 V=set()
 for z in combinations_with_replacement(range(6),n):
  m=n-z.count(0);S=sum(z)
  if not m or any(i>=m for i in z if i):continue
  P=sum(min(i,m-1-i)for i in z if i);W=sum(i*(5-i)for i in z)
  for x in range(n-m+1):
   if (S+x)%3:continue
   r=(S+x)//3
   if not r or x>r or r>17 or 3*r-2*x>comb(m,2)-max(0,m-6):continue
   if P<3*(r-x) or W<max(0,13-r)*(r-x)+max(0,9-r)*x:continue
   V.add((r,x,m,*[sum(a>=i for a in z)for i in(2,3,4,5)]))
 return sorted(V)

def one(mateT,r):
 # Search all perfect mate matchings of these 12 p-wing labels, quotienting only equal value pairs.
 W=tuple(mateT);t=72-4*r
 def rec(L,plus,minus,psum,msum):
  if not L:return True
  (a,b),rest=L[0],L[1:];seen=set()
  for j,(aa,bb)in enumerate(rest):
   if (aa,bb)in seen:continue
   seen.add((aa,bb))
   d=4*a+aa-b-r;e=4*aa+a-bb-r
   p1,p2=max(d,0),max(e,0);n1,n2=max(-d,0),max(-e,0)
   if max(p1,p2,n1,n2)>min(11,t) or p1+p2>t or n1+n2>t:continue
   if max(p1,p2)+plus>t+1 or max(n1,n2)+minus>t+1:continue
   pp=psum+p1+p2;nn=msum+n1+n2
   if pp>2*t or nn>2*t:continue
   if rec(rest[:j]+rest[j+1:],max(plus,p1,p2),max(minus,n1,n2),pp,nn):return True
  return False
 return rec(W,0,0,0,0)
def filt(r,x,m,*bs):
 if r<12:return True
 n=12-m;q=[m,*bs,0];s=[(i,i) for i in range(1,6) for _ in range(q[i-1]-q[i])]
 for l in range(max(0,2*x-n),x+1):
  if x==1 and l:continue
  ab=sorted(s+[(1,1)]*l+[(1,0),(0,1)]*(x-l)+[(0,0)]*(n-2*x+l))
  if one(ab,r):return True # Transpose list has the same multiset by swapping the x-l exclusive labels.
 return False
if __name__=="__main__":
 out={}
 for r0 in range(12,18):
  a=[row for row in states(12)if row[0]==r0];b=[row for row in a if filt(*row)];print(r0,len(a),len(b),sorted(set((x,m)for r,x,m,*_ in b)),flush=True)
  out[r0]=(len(a),len(b),set((x,m)for r,x,m,*rest in b));
  if r0==17:
   assert b==[(17,0,12,12,12,11,4),(17,0,12,12,12,12,3)]
   assert all(t[-1]>=3 for t in b)
   # At r=17 if size-five labels were mates, both demands 3+3 exceed t<=4.
   assert 2*(4*5+5-5-17)>72-4*17
   # In the list containing a single size-three, a size-4 mate would demand 4+2 negative blind sites.
   assert (17-3*3-4)+(17-3*4-3)>72-4*17
 assert [(out[i][0],out[i][1]) for i in range(12,18)]==[(311,244),(231,175),(161,118),(102,45),(60,13),(24,2)]
 assert out[15][2]=={(0,11),(0,12)} and out[16][2]==out[17][2]=={(0,12)}
 print('PASS: every through-field on an r>=15 edge has three squares; r=17 forces at least three actual prism rungs.')

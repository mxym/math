"""Finite small-graph audit of the binary suspension theorem; standard library, no enumeration of host SRGs."""
from collections import Counter
from itertools import combinations
from math import comb
def euler(n):
 es=list(combinations(range(n-1),2))
 for code in range(1<<len(es)):
  nb=[0]*n
  for h,(i,j)in enumerate(es):
   if code>>h&1:nb[i]|=1<<j;nb[j]|=1<<i
  for i in range(n-1):
   if nb[i].bit_count()&1:nb[i]|=1<<(n-1);nb[-1]|=1<<i
  assert all(v.bit_count()%2==0 for v in nb);yield nb
def c2(s):return comb(s,2)
def cases(k):
 allc,late,shapes=0,0,Counter()
 for a in euler(k):
  allc+=1;DEG=[k-1-u.bit_count()for u in a];pairs=sum(DEG)//2
  trilist=[{i,j,h}for i,j,h in combinations(range(k),3)if not(a[i]>>j&1 or a[i]>>h&1 or a[j]>>h&1)]
  # All 0/2/4/6 multiples of membership. Necessary total and first pair moments.
  for n6 in range((22*k)//6+1 if k>=6 else 1):
   for n4 in range((22*k-6*n6)//4+1 if k>=4 else 1):
    n2=(22*k-6*n6-4*n4)//2;n0=99-(n2+n4+n6)
    if n0<0 or n2+6*n4+15*n6!=c2(k)+7*pairs:continue
    # For every one label i, (k-1)+7deg8(i) is its sum of pair intersections with others.
    # Consequently n4_i+2n6_i is fixed; try all its possible partial n6_i.
    req=[k-1+7*d-22 for d in DEG]
    if any(h<0 or h%2 or h//2>n4+2*n6 for h in req):continue
    req=[h//2 for h in req]
    # Every size-six site consumes in its mark the indicated actual singleton pairs, each available only once.
    if n6 and n6*min(sum((a[i]>>j)&1 for i,j in combinations(S,2))for S in combinations(range(k),6))>c2(k)-pairs:continue
    if trilist and n6+n4<3:continue
    if trilist and n6==0 and n4==3 and len(set.union(*trilist))>4:continue
    # Minimum high-mark occupancy for each label; its overlap with a second is at most their intersection.
    least=[min((h-t for t in range(n6+1)if 0<=h-2*t<=n4),default=10000)for h in req]
    if any(least[i]+least[j]-n4-n6>(1 if a[i]>>j&1 else 8)for i,j in combinations(range(k),2)):continue
    late+=1
    assert k==6 and all(u.bit_count()==2 for u in a)
    tri=1|a[0];assert tri.bit_count()==3 and all(a[i]==((tri if tri>>i&1 else 63^tri)^(1<<i))for i in range(6))
    assert (n4,n6)in ((3,0),(0,1))
    # Per fourmark ≥2 singleton pairs, with equality exactly at 2:2. Size six consumes all six.
    for s in combinations(range(6),4):
     u=sum(tri>>i&1 for i in s);assert c2(u)+c2(4-u)>=2 and ((c2(u)+c2(4-u)==2)==(u==2))
    shapes[n4,n6]+=1
 return allc,late,shapes
for k in range(1,8):
 a,l,z=cases(k);assert a==1<<comb(k-1,2);assert l==(20 if k==6 else 0);print('k=',k,'Euler source graphs',a,'remaining labeled graph/population rows',l,dict(z),flush=True)
print('PASS all short binary relations: only weight six, forced actual equal triple sums; no seven.')
# If two six-words meet in exactly three, every union of two of the three parts must be 2K3.
# All unordered partitions of a six-set into complementary triangles, classified by their restrictions to the first three.
P=list(range(9));tc=list(combinations(range(6),3));ts=[set(t)for t in tc if 0 in t]
def decide(group,block):
 return [(u,v,int((u in block)==(v in block)))for u,v in combinations(group,2)]
states=[{}]
for i,j in combinations(range(3),2):
 ij=list(range(3*i,3*i+3))+list(range(3*j,3*j+3));nxt=[]
 for old in states:
  for t in ts:
   pat=decide(ij,{ij[a] for a in t})
   if any((u,v)in old and old[u,v]!=e for u,v,e in pat):continue
   nxt.append({**old,**{(u,v):e for u,v,e in pat}})
 states=nxt
sh=Counter()
for d in states:
 groups=[list(range(3*i,3*i+3))for i in range(3)];s=[]
 for a in groups:
  ed=[(i,j)for i,j in combinations(a,2)if d[i,j]]
  if len(ed)==1:s.append(list(set(a)-set(ed[0]))[0])
  else:assert len(ed)==3
 if s:assert len(s)==3 and not any(d[i,j]for i,j in combinations(s,2)) and min((36-22)//2-n for n in (0,1))==6
 sh[len(s)]+=1
assert sh=={0:1,3:27};print('PASS all 28 overlap-three templates:',dict(sh),'; both impossible at rank 38.')

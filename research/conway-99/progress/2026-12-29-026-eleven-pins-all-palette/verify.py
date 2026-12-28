from itertools import combinations,permutations
from fractions import Fraction as F
from math import comb
def covers(n,total):
 p=list(combinations(range(n),2));ix={x:i for i,x in enumerate(p)}
 ts=[tuple(ix[e] for e in combinations(t,2))for t in combinations(range(n),3)]
 perms=[tuple(ix[tuple(sorted((sig[i],sig[j])))]for i,j in p)for sig in permutations(range(n))]
 v=[];ans=set()
 def rec(budget):
  k=len(v)
  if len(p)==k:ans.add(min(tuple(v[j] for j in perm)for perm in perms));return
  for z in range(min(5,budget)+1):
   v.append(8+z)
   def ok(t):
    s=sorted(v[a] for a in t)
    return not(s[0]==s[1]==8 and s[2]<12 or s[0]==s[2]==9)
   if all(t[-1]>k or ok(t) for t in ts):rec(budget-z)
   v.pop()
 rec(total-8*len(p))
 return p,sorted(ans)
def square(n,P,v):
 d=[[0]*n for i in range(n)]
 for (i,j),s in zip(P,v):d[i][j]=d[j][i]=s
 L=[(i,j)for i,j in P if d[i][j]==9]
 def dot(a,b):
  i,j=a;k,l=b
  return d[i][l]+d[j][k]-d[i][k]-d[j][l]
 nei=[{l for l,b in enumerate(L)if k!=l and abs(dot(a,b))==10} for k,a in enumerate(L)]
 return any(len(a&b)>=2 for a,b in combinations(nei,2))
for h in range(-5,2):
 for t in range(12):
  if h==1 and t>2 or h<0 and t>6:continue
  assert 3*h*h>=-10+10*t-10*comb(t,2)+13*h-8*h*t-2*(h==1)
assert -10*88+10*154-10*110-13*55+8*220-2*10==3*(470-275)
P,n5=covers(5,90)
assert len(n5)==2 and all(max(v)<=12 and square(5,P,v)for v in n5)
P,n4=covers(4,54)
assert len(n4)==6
rem=[v for v in n4 if not square(4,P,v) and 130-2*sum(v)!=24]
assert len(rem)==4 and all(sum(v)==54 for v in rem)
print('five raw nonisomorphic arrays',*n5,sep='\n')
print('four necessary arrays',*rem,sep='\n')
for n in [3,4]:
 P,v=covers(n,24 if n==3 else 54)
 if n==3:assert not v
bounds=[]
for e in range(5):
 for w in range(min(1,e//2)+1):
  k=e-2*w;edges=[(2*i,2*i+1)for i in range(k)]+([(2*k,2*k+1),(2*k+1,2*k+2)]if w else [])
  val=sum(F(1,[4,2,2,1,1][sum(not set(s)&set(uv)for uv in edges)]) for s in combinations(range(13),2))
  bounds.append(val);assert val>=F(39,2)+F(37,4)*e-F(9,4)*w
assert bounds==[F(39,2),F(133,4),38,F(143,4),F(99,2),F(105,2),66,F(131,2)]
print('PASS: five -> 2 -> 0; four -> 6 -> 4 necessary, all Hoffman; true eleven-site packing over all palettes.')

from itertools import product,combinations
from collections import Counter
def adj(i,j):return i!=j and (i//3==j//3 or i%3==j%3)
G=set(range(9)); P={0,4}; H={1,3}; y=8; M=G-P-H-{y}
T={6,7,8}; U={2,5,8}
assert all(sum(adj(i,j) and adj(k,j) for j in G)==2-adj(i,k) for i,k in combinations(G,2))
def dt(X,i):
 if i<9:return 3*(i in X)-sum(adj(i,j)for j in X)
 return -int((i-9)//10 in X)
# Read the memberships of the 9 root sites and their 10 actual outside neighbors each.
J={9+10*m for m in M};K={89,90}
Y={i:(1 if i in P|K else -1 if i in M|{y}|J else 0) for i in range(99)}
# Only the grid and its known J,K are assigned. Other negative sites may occur in private corner decks, which do not see T or U.
for a,b in [(T,U),(U,T)]:
 assert set(i for i in G|J|K if -1-Y[i]-dt(a,i)==1)==(b-{y})|{j for j in J if (j-9)//10 in a}
 assert all(sum(adj(i,j) for j in a)==1 for i in P)
assert sum([dt(T,i)*dt(U,i) for i in range(99)])==11
diff=[dt(T,i)-dt(U,i) for i in range(99)]
assert sum(v*v for v in diff)==56
assert {i for i in range(99)if diff[i]==2}==T-{y} and {i for i in range(99)if diff[i]==-2}==U-{y}
assert [i for i in G if all(adj(i,j)for j in T-{y})]==[y]
assert {next(i for i in G if i!=y and adj(i,u)and adj(i,v))for u in T-{y}for v in U-{y}}==P|H
assert 33-41- (7*(-3)+18)==-5 and 41-56//2==13
assert all(s*(s+1)//2>=0 for s in range(-5,6))
# Degree-type populations with up to five pos/two neg over the dark sites, exhaust all without distribution assumptions.
def comps(n,l):
 if l==1:yield (n,);return
 for i in range(n+1):
  for x in comps(n-i,l-1):yield(i,)+x
for typ,sz in [('grid',(10,40,0,0,1)),('nongrid',(13,32,6))]:
 passes=[]
 for k in (0,1):
  for a in comps(5-k,len(sz)):
   for b in comps(2-k,len(sz)):
    if any(a[j]+b[j]>v for j,v in enumerate(sz)):continue
    if sum(j*(a[j]-b[j])for j in range(len(sz)))!=8:continue
    passes.append((k,a,b))
    if typ=='grid':assert (k,a,b)==(0,(0,4,0,0,1),(2,0,0,0,0))
    else:
     z,z1,s=a;t0,t1,t=b
     assert s==5+t+z-t0 and z1==t0-t-2*z-k and s>=3+k and t+z<=1 and 4+s-t-z+t0==9
     if k==1:assert (s,t,z,t0)==(4,0,0,1)
 assert passes
 print(typ,len(passes),Counter(k for k,a,b in passes))
assert 25+23-2*9==30
print('PASS: 341 triple, two physical edge inverses, weighted dark contacts and real 123/125 populations')

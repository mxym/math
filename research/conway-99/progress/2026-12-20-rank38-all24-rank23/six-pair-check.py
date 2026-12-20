"""Independent fixed last-chart obstruction, Python 3, integers only."""
from itertools import combinations
from collections import Counter
def dec(s):
 a=int(s,16);return [(a>>(3*(7-i)))&7 for i in range(8)]
q,r,t=map(dec,('05063dd','022fca3','0af4447')); W=[set()for _ in range(24)]
for i in range(8):
 for a,b in [(i,i^1),(8+i,8+q[i]),(16+i,16+r[i]),(i,8+i),(8+i,16+i),(16+i,t[i])]:W[a].add(b);W[b].add(a)
h=[4,1,3,6,2,5,0,0,3,4,6,5,1,0,2,0,6,3,5,0,4,2,1,0]
k=[1,0,6,0,4,3,0,0,6,1,0,3,0,0,4,0,0,6,3,0,1,4,0,0]
for i in range(24):
 assert (3*h[i]-sum(h[j]for j in W[i]))%7==0
 assert (3*k[i]-sum(k[j]for j in W[i])-h[i])%7==0
assert sum(h)%7==sum(k)%7==0
def quota(i,j):
 return 2-int(i//8==j//8)-int(j in W[i])-len(W[i]&W[j])
z=1; V={6,7,13,15,19,23};quotas=[quota(z,v)for v in sorted(V)];n=0;hist=Counter()
for inds in combinations(range(24),4):
 if sum(h[i]for i in inds)%7 or sum(k[i]for i in inds)%7:continue
 if max(Counter(i//8 for i in inds).values())>2 or any(quota(i,j)==0 for i,j in combinations(inds,2)):continue
 s=set(inds)
 if any(len(W[i]&s)+int(i in s)>2 for i in range(24)):continue
 a=int(z in s)*len(s&V); assert a%2==0;hist[a]+=1;n+=1
assert n==375 and sum(quotas)==9
print(n,quotas,sorted(hist.items()))

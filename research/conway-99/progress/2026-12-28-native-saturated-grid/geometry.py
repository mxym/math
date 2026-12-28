from itertools import combinations
def dnorm(k,edges): return 21*k+2*k*k-14*edges
def minus(n,p,qdot,n2): return n+n2-2*qdot
assert dnorm(2,1)==36 and dnorm(3,2)==53 and dnorm(3,3)==39
assert 23+36+2*(-5-5)==39 and 39+36-2*(7+6+7+6)==23
assert 53+28-2*21==39 and 39+28-2*14==39
P=range(6); intersections={}
for a in combinations(P,3):
 for b in combinations(P,3):
  c=len(set(a)&set(b))
  if c>1: continue
  n=len(set(P)-set(a)-set(b)); assert n==c
  intersections[c]=intersections.get(c,0)+1
assert intersections=={0:20,1:180}
# 14 neighbors are seven pairs. Mark six mutually independent negative entries.
ways=0
for six in combinations(range(14),6):
 s=set(six)
 if any(2*i in s and 2*i+1 in s for i in range(7)):continue
 assert sum((2*i not in s and 2*i+1 not in s) for i in range(7))==1
 ways+=1
assert ways==448
assert 3696-830==2866 and 6*63==378
print("PASS transfer charges/costs, 20+180 root-positive partitions, 448 matching masks, all-grid literal tariff")

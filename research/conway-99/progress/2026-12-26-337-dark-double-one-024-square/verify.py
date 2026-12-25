from itertools import product
cost=lambda h:(h-1)*(h-2)//2
def ok(r,a):
 if sum(a)!=r:return False
 if any(a[i-1]+a[(i+1)%4]>2*r-5*a[i] for i in range(4)):return False
 low=[max(0,12-2*r+3*a[i]+a[i-1]+a[(i+1)%4]) for i in range(4)]
 budget=r*r-19*r+99
 high=sum(cost(h) for h in a if h>0)
 nzero=a.count(0)
 # Any union of outside neighborhoods of a subset double-counts at
 # most once per adjacent pair of selected square corners.
 for mask in range(1,16):
    rep=sum((mask>>i&1) and (mask>>((i+1)%4)&1) for i in range(4))
    nzero=max(nzero,a.count(0)+sum(low[i] for i in range(4) if mask>>i&1)-rep)
 return nzero+high<=budget
viable={}
for r in range(7,13):
 viable[r]=[a for a in product(range(min(4,2*r//5)+1),repeat=4) if ok(r,a)]
assert all(not viable[r] for r in range(7,12))
assert set(viable[12])=={(3,3,3,3),(4,2,4,2),(2,4,2,4)}
assert [e for e in range(5) if 3*(4+e)<=20 and 3*(8-e)<=20]==[2]
assert 2*(4-2)>3
assert 15-8==7 and 4*3>2*12-5*3
print('PASS: r7..11 have no square covers; r12 exactly 3 cyclic height tuples; 3-field budgets and unique-square thresholds')

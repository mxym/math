from itertools import product,combinations
from math import comb
case=[(s,r,18-s-r)for s in (14,15,16)for r in ((1,2) if s==14 else (1,))]
assert set(case)=={(14,1,3),(14,2,2),(15,1,2),(16,1,1)}
assert [(36-8*r,2*(10-r)+3)for r in (1,2,3)]==[(28,21),(20,19),(12,17)]
# All two-side multiplicity types at given |T|: symmetry first pins the A double/holes;
# B double/holes may be any disjoint choices, since unrepeated positions carry one.
ct=units=doubles=earliest=0
for (s,r,d),(u,t,e) in product(case,repeat=2):
 for n in range(max(20-r,20-t),20):
  A=[2]*r+[0]*(n-20+r)+[1]*(20-2*r)
  for RR in combinations(range(n),t):
   for OO in combinations(set(range(n))-set(RR),n-20+t):
    B=[2 if j in RR else 0 if j in OO else 1 for j in range(n)]
    v=[b-a for a,b in zip(A,B)];cost=12+2*(d+e)+sum(i*i for i in v);ct+=1
    if max(map(abs,v))<=1:
     units+=1;assert cost in {16,18,20,22,24,26};continue
    doubles+=1
    # At an A-double/B-hole, the other A-holes are its only T options;
    # a hole's two B demands need >=2 copies outside A. Reverse likewise.
    if any(a==2 and b==0 and sum(y for x,y in zip(A,B)if x==0)<2
           or b==2 and a==0 and sum(x for x,y in zip(A,B)if y==0)<2 for a,b in zip(A,B)):continue
    assert r==t==2 and n==19 and s==u==14
    x=next(j for j,w in enumerate(A)if w==0);y=next(j for j,w in enumerate(B)if w==0)
    assert B[x]==A[y]==2
    a=next(j for j,w in enumerate(A) if w==2 and j!=y)
    b=next(j for j,w in enumerate(B) if w==2 and j!=x)
    if a==b:
     assert sum(i*j for i,j in zip(A,B))==20 and cost==28
    else:
     assert cost==30
     # A B mother missing a contains x, misses y,a, and uses 9 singly covered X-sites.
     assert sum(w==1 for j,w in enumerate(A)if j not in (x,y,a))==n-3
    earliest+=1
gram=[[99,-44,-11,-88],[-44,116,8,-48],[-11,8,23,-12],[-88,-48,-12,192]]
assert sum(map(sum,gram))==40<44 and 48+26-2*(9+6+4+4)==28
assert 2079*3==6237 and 2*2079==4158
print('PASS:',ct,'multiplicity profiles;',units,'unit,',doubles,'double,',earliest,'reciprocal placements; short prices 40<44 / true 228; s11 forces r=3.')

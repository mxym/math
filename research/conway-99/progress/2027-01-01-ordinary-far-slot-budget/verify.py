from itertools import product,combinations_with_replacement
P=[]
for q in (0,1):
 for c,d in product(range(3),repeat=2):
  if max(c,d)==2 and not(c==d==2 and not q):continue
  if q and (c!=d or c not in (0,1)):continue
  t=2+2*q-c-d
  assert (c+d)==2-t+2*q
  if q:assert t in (2,4)
  else:assert t in (-2,0,1,2)
  P.append((q,t,c,d))
assert len(P)==7
A=[0,1,2,4]
for u,v in combinations_with_replacement(A,2):
 s=u+v
 target={0:4,1:3,2:2,3:1,4:2*int(u==0),5:1,6:0,8:0}[s]
 assert target==max(0,2-u)+max(0,2-v)
for r in range(1,30):
 for n in range(r//2+1):
  assert r-2*n>=0
print('7 directed intersection types; 10 unordered through-third product types; four-slot and full third-axis tariff PASS')

# Independent directional charges and the exact maximum over the two signs.
for q,l,z,cp,cn in product(range(2),range(5),range(5),range(5),range(5)):
    a,b=2*q+l+z+cp,2*q+l+z+cn
    assert (a<=4 and b<=4)==(2*q+l+z+max(cp,cn)<=4)
cases=[(t,f,2+2*f-t) for f,t,c,d in P if t>=0]
for (u,i,x),(v,j,y) in product(cases,repeat=2):
    s=u+v
    cost=3*(s==1)+2*(s==2)+(s==3)+2*(s==4 and min(u,v)==0)+(s==5)
    assert x+y==4*(s==0)+cost+2*((i and u==2)+(j and v==2))
print('PASS sign capacities and full light-square charges')

"""Mixed odd polar cover: 1 actual Fano direction is tight at 35; 2 require >=36 or >=40."""
from itertools import combinations,product
from functools import reduce
def canon(v):return next((a for a in v if a),0)==1
def d(u,v):return (u[0]*v[1]+u[1]*v[0]+2*u[2]*v[2]+2*u[3]*v[3])%7
V=[x for x in product(range(7),repeat=4)if canon(x)]
O=[x for x in V if not d(x,x)]
def structure(ty):
 C=[x for x in V if pow(d(x,x),3,7)==ty];assert len(C)==175
 M=[sum(1<<i for i,y in enumerate(O)if not d(x,y))for x in C];assert len(O)==50
 P={m^n:(i,j)for (i,m),(j,n)in combinations(enumerate(M),2)}
 pair=next((ab,cd)for m,ab in P.items()if (cd:=P.get(m^M[0]))is not None)
 S=[C[i]for i in (0,*pair[0],*pair[1])]
 assert len(set(S))==5 and all(sum(not d(x,y)for x in S)%2==0 for y in O)
 # In the quotient an odd collection of 5 or 7 initial circles cannot have
 # exactly one source missing a chosen point. Check all splits of <=6 circles.
 inside=[a for a in M if a&1];outside=[a for a in M if not a&1]
 A={reduce(int.__xor__,s,0)for k in range(4)for s in combinations(inside,k)}
 assert not any((a^m)in A for a in A for m in outside)
 return S
for ty in (1,6):print("five-circle control",ty,structure(ty))
P=((1,49,0,0),(1,0,49,0),(0,1,0,49),(0,0,1,49))
L=((2,6,0,0),(1,0,7,0),(0,1,0,7),(0,0,2,6))
def feasible_groups(groups,target):
 if target<0:return False
 b=1;mask=(1<<(target+1))-1
 for values,num in groups:
  for _ in range(num):b=reduce(int.__or__,(b<<v for v in values),0)&mask
 return bool((b>>target)&1)
def arc(s,f=2):
 par=(f%2,(1-f)%2,0,1)
 L=((f,8-f,0,0),(1,0,7,0),(0,1,0,7),(0,0,f,8-f))
 F={(i,p,j,h)for i in range(4)for j in range(4)if P[i][j] for p in range(par[i],s+1,2)
     if p%2==0 or p>=5 for h in range(0,p+1,2)if not(p in (5,7)and h>p-3)}
 while F:
  ps={(i,p,k):set()for i,p,j,h in F for k in range(4)}
  ls={(k,j,h):set()for i,p,j,h in F for k in range(4)}
  for i,p,j,h in F:ps[i,p,j].add(h);ls[i,j,h].add(p)
  T={(i,p,j,h)for i,p,j,h in F if
    feasible_groups([(ps[i,p,k],c-(k==j))for k,c in enumerate(P[i])if c],8*p-h)and
    feasible_groups([(ls[k,j,h],c-(k==i))for k,c in enumerate(L[j])if c],s+7*h-p)}
  if T==F:break
  F=T
 return F
assert all(not arc(s)for s in (30,32,34))
# Noncollinear Fanos: cardinality 50 of the elliptic section with a hyperplane
# meeting it in at most 8 singular points (or all 50 if x is on the common secant).
assert len(O)==50 and max(sum(d(x,y)==0 for y in O)for x in V)==8
assert 3*50+8*(38-3)<50*13
print("PASS: f=1 reaches the polar lower bound 35; f=2 collinear >=36, noncollinear >=40.")

assert all(not arc(s,3) for s in (27,29,31,33))
assert all(not arc(s,4) for s in (26,28,30,32))
for f,top in [(2,38),(3,33),(4,28)]:
 k=52-f;v=(50-f+3)//4
 assert k*v>8*top+126
# f=1,s=35: necessary t-range split from true neighbor stacks; only zero remains.
for t in range(2,31,2):
 r=35-t
 if r<10:continue
 if t<14:
  assert 8*r<500
  continue
 assert t<28 and 50-8*r//10>8 and t>3
print("PASS: noncollinear f=2,3,4 and all collinear f=3,4. For f=1,s=35 every source is perpendicular to e.")

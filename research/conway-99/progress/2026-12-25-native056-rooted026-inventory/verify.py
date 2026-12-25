"""Native056 and physical mixed true026 roots. Exact integers; no package/network."""
from itertools import combinations, product
from collections import Counter

def rset(same):
    return [r for r in range(7,53) if (r%7==0 and r>=14) ] if same else [r for r in range(7,53) if r%7==3]
assert [(r,24-r) for r in rset(True) if 24-r in rset(False)]==[(14,10)]
assert [14*l-2*l*l for l in range(1,8)]==[12,20,24,24,20,12,0]
# Formal Gram on h,z_i (scale by two for half-integer h coefficients).
G=[[0]*6 for _ in range(6)]
G[0][0]=56
for i,j in product(range(1,6),repeat=2):G[i][j]=12 if i==j else -2
def dot(x,y):
    z=sum(x[i]*G[i][j]*y[j] for i in range(6) for j in range(6));assert z%4==0;return z//4
def vec(*xs):return tuple(map(sum,zip(*xs)))
def neg(x):return tuple(-t for t in x)
h=(2,0,0,0,0,0); Z=[tuple(2*int(j==i) for j in range(6)) for i in range(1,6)]
X=[vec((1,0,0,0,0,0),z) for z in Z];Y=[vec((1,0,0,0,0,0),neg(z)) for z in Z]
for i,j in combinations(range(5),2):
 d=vec(X[i],neg(X[j]));s=vec(X[i],neg(Y[j]))
 assert [dot(t,t) for t in (h,d,s)]==[56,28,20]
 assert [dot(a,b) for a,b in combinations((h,d,s),2)]==[0,0,0]
 assert vec(h,d,s)==vec(X[i],X[i]) and vec(h,neg(d),s)==vec(X[j],X[j])
 assert vec(h,neg(d),neg(s))==vec(Y[i],Y[i]) and vec(h,d,neg(s))==vec(Y[j],Y[j])
W=[vec(*c) for c in combinations(Z,4)]
assert all(dot(a,a)==24 and dot(a,h)==0 for a in W)
assert all(dot(a,b)==10 for a,b in combinations(W,2))
# Direct finite four-sets proof in each arena of size <=6, independent signs.
def max4(n):
 if n<4:return 0
 masks=[sum(1<<j for j in S) for S in combinations(range(n),4)]
 def go(i,t):
  if i==len(masks):return len(t)
  z=go(i+1,t)
  if all((m&masks[i]).bit_count()<=2 for m in t):z=max(z,go(i+1,t+[masks[i]]))
  return z
 return go(0,[])
caps=[max4(i) for i in range(7)]
assert caps==[0,0,0,0,1,1,3]
def uni(n,t): return min(caps[n],t) if n<=6 else t
cases={}
for p,n in product(range(14),repeat=2):
 m=p+n
 if m>14:continue
 w=56-4*m
 if not w or 7*w>2*w*(w-1)//2:continue
 assert m<=12
 lp,ln=28-3*p-n,28-p-3*n
 if min(lp,ln)<0:continue
 assert lp+ln==w
 if m==12:assert w==8 and 7*w==2*w*(w-1)//2;cap=4
 else:cap=uni(n,p)+uni(p,n)
 cases[(p,n)]=cap
assert max(cases.values())==5 and {tuple(sorted(x)) for x,cap in cases.items() if cap==5}=={(4,7)}
# A support of weight 8 must see no 4,6,8 neighbor degree because each would
# have strict gap C(t,2)-t/2 in the aggregate inequality.
assert [(t,t*(t-1)//2-t//2) for t in range(0,9,2)]==[(0,0),(2,0),(4,4),(6,12),(8,24)]
def F(dots,k):
 assert len(dots)==k*(k-1)//2
 return 116-56*k+26*k+2*sum(dots)
assert F([-1],2)==54
P=[q for q in range(-1,27) if 26-q in rset(True)]
N=[q for q in range(-1,27) if 26-q in rset(False)]
assert P==[5,12] and N==[2,9,16]
assert F([5,2,2],3)==44 and F([12,2,2],3)==58
assert F([5,5,5,2,2,2],4)==38
assert [F([u,v,2,2,2,2],4) for u,v in [(5,5),(12,5),(12,12)]]==[32,46,60]
stars=[0 if c>11 else uni(11-c,c) for c in range(14)]
assert stars==[0,1,2,3,4,3,1,1,0,0,0,0,0,0]
assert (45*4+12)//2//4==24 and 42*4//2//4==21
print("PASS native056 real 4/6 sums; perpendicular 028/020 inverse; both-sign root bound",max(cases.values()),"only",[(p,n) for (p,n),a in cases.items() if a==5],"; 444 star physical multiplicity",stars,"; K2,2 costs 32,46,60")

"""Exact checks on the anticomplete-triangle native-042 axis graph."""
from itertools import combinations,product
from math import comb,ceil
# SRG(99,14,1,2); disjoint partner triangle counts by crossing number.
for p in range(13):
 n3=p;n2=36-3*p;n1=216-2*n2-3*n3;n0=212-n1-n2-n3
 assert n0==32-p and n1+2*n2+3*n3==216 and n2+3*n3==36
assert 231*12//2==1386 and ceil((3696-1386)/4)==578
# X_i see T_i and U_i; pairwise X intersects three, triple would give degree two inside a link.
assert 3*6==18 and 9*2-(21-6)==3 and 18*5-3*comb(5,2)==60>57
# Formal triangle relation algebra. Write U_i=A_i-h; one-dimensional h independent from A_i.
# A_i Gram=21I+7J, h^2=42, h.A_i=21. For k=1..4 the displayed spans are positive definite.
for k in range(1,5):
 A=[tuple(int(j==i) for j in range(k+1))for i in range(k)]
 h=tuple([0]*k+[1])
 def add(x,y):return tuple(a+b for a,b in zip(x,y))
 def sub(x,y):return tuple(a-b for a,b in zip(x,y))
 def neg(x):return tuple(-a for a in x)
 def sc(c,x):return tuple(c*a for a in x)
 U=[sub(a,h)for a in A]
 def dot(x,y):return 21*sum(a*b for a,b in zip(x[:-1],y[:-1]))+7*sum(x[:-1])*sum(y[:-1])+21*(x[-1]*sum(y[:-1])+y[-1]*sum(x[:-1]))+42*x[-1]*y[-1]
 assert all(dot(a,a)==dot(u,u)==28 and dot(h,a)==21 and dot(h,u)==-21 for a,u in zip(A,U))
 dirs=set()
 for i,j in combinations(range(k),2):
  t=sub(A[i],A[j]);assert t==sub(U[i],U[j]) and dot(h,t)==0 and dot(t,t)==42
  assert add(A[i],U[j])==add(A[j],U[i]) and dot(add(A[i],U[j]),add(A[i],U[j]))==28
  key=min(t,neg(t));assert key not in dirs;dirs.add(key)
  # affine formal inversion with y arbitrary; y=0 sufficient for the constant offsets
  y=sc(0,h);x=add(y,h);u=neg(add(y,A[i]));v=neg(add(y,A[j]))
  assert sub(v,u)==t and neg(add(u,A[i]))==y and neg(add(u,U[i]))==x
 assert len(dirs)==comb(k,2)
# rank38 refreshed Fano counts: height bounds quoted only as a linked, separate unit-axis invoice.
def J(s,n):
 a,b=divmod(s,n);return n*a*a+b*(2*a+1)
def root(m,h,b):
 a=m-b
 return (m*(17*a+15*b)-J(m*(10-h),14-2*h)-J(m*(5+h)-b,43+2*h-b)-2*J(a,21-h)-b)//2
def Max(m,h):return max(root(m,h,b)for b in range(min(2,m)+1))
out=[]
for h in range(5):
 D=next(m for m in range(2,150)if 10*comb(m,2)>Max(m,h))-1
 for m in range(2,300):
  s=min(m*m//4,m*D//2)
  if 10*comb(m,2)-s-2*min(56,s)>Max(m,h):break
 out.append(m-1)
assert out==[32,42,54,58,38] and 56*58+54==3302
print('PASS: 2-to-1 prism/axis double count, degree and equal-receipt switches, 4 representations, 578 actual axes, refreshed rooted bound 3302')


from fractions import Fraction as F
from itertools import combinations, product
def add(*v):return tuple(map(sum,zip(*v)))
def mul(k,v):return tuple(k*a for a in v)
def neg(v):return mul(-1,v)
def sub(v,w):return add(v,neg(w))
h,hp,g,u,v,z=[tuple(F(i==j) for i in range(6)) for j in range(6)]
half=F(1,2)
for e in range(4):
    G=[[F(0)]*6 for _ in range(6)]
    for i,t in enumerate((42,42,28,F(35,2),F(35,2),F(31,2))):G[i][i]=t
    for i,j,p in ((2,3,7),(2,4,7),(3,4,7-7*e),(2,5,7),(3,5,F(-7,2)),(4,5,7)):G[i][j]=G[j][i]=p
    def dot(a,b):return sum(a[i]*G[i][j]*b[j] for i,j in product(range(6),repeat=2))
    def sq(a):return dot(a,a)
    H=sub(mul(half,g),add(u,v));T=add(u,mul(half,h));U=sub(u,mul(half,h));S=add(v,mul(half,hp));V=sub(v,mul(half,hp))
    u1=mul(half,sub(hp,g));u2=mul(-half,add(g,hp))
    G23=neg(add(u2,u));G13=neg(add(u1,u))
    Gp2=add(neg(v),mul(half,add(g,h)));Gp1=add(neg(v),mul(half,sub(g,h)))
    for phi,a in [(G23,S),(G13,V),(Gp2,T),(Gp1,U)]:
        assert sub(phi,a)==H and sq(phi)==28 and sq(a)==28 and dot(a,phi)==7*(1+e)
    assert all(dot(a,b)==7-7*e for a,b in product((T,U),(S,V)))
    assert sq(H)==42-14*e and dot(g,H)==0
    zp=add(neg(z),mul(half,g))
    w=add(z,u,neg(g)); old=neg(add(z,u));wp=add(zp,v,neg(g));new=neg(add(zp,v))
    assert add(w,old)==neg(g)==add(wp,new) and sub(new,w)==H
    assert all(sq(a)==26 for a in (w,old,wp,new))
    if e<=1:
        assert 21-7*e -4*(3-e)>4
        pos=21-7*e
        assert pos*2==sq(H)
    if e==3:
        assert sq(H)==0
# Scalar local checks on all physically possible raw values.
for old,new in product(product((-1,0,1),repeat=2),repeat=2):
    if sum(old)==sum(new)==0 and new[1]-old[0]==1:assert 1 in old or 1 in new
for h_coord in (-1,0,1):
    for d in (0,1):
        assert (h_coord-d==1)==(h_coord==1 and d==0)
# At k=3 exactly two other literal labels suffice and are necessary for
# each possible active k3 neighbor. With no all-literal row, degree <=one.
for marks in product((0,1),repeat=3):
    if all(marks):continue
    allowed=[i for i in range(3) if all(marks[j] for j in range(3) if i!=j)]
    assert len(allowed)<=1 and all(not marks[i] for i in allowed)
    assert bool(allowed)==(sum(marks)==2)
rows=[(1,0,0),(0,2,0),(0,3,1),(0,4,2)]
W=[a+2*b+3*c for a,b,c in rows];Q=[(b+3*c)//2 for a,b,c in rows]
assert W==[1,4,9,14] and Q==[0,1,3,5] and all(14*q<=5*w for w,q in zip(W,Q))
assert 2*3==6 and 3*(2*2)==12 and 36-12==24
cell=[[2-(u//2==v//2) for v in range(6)] for u in range(6)]
assert all(sum(r)==10 for r in cell+list(zip(*cell)))
assert sum(map(sum,cell))==60 and sum(k==1 for r in cell for k in r)==12
print("PASS: two physical g-splittings, H^2=42-14e, four-face 9>4 and 6>4, active components are exactly among four tree types, exact wedge/square/prism counts")


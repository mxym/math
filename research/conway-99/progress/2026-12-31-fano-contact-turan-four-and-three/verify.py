"""Finite checks for the Fano contact graph. Standard library only."""
from itertools import combinations_with_replacement,product,combinations
from math import comb
if not __debug__:raise RuntimeError("enable assertions")
def inner(a,b):
    n=len(a)
    assert n==len(b) and n in (5,6)
    return (5*sum(x*y for x,y in zip(a,b))-4*pow(3*(3+4*n),-1,7)*sum(a)*sum(b))%7
def det(n):return pow(3,n-1,7)*(3+4*n)%7
assert (det(5),det(6),det(7))==(1,2,3)
top=0
for p in combinations_with_replacement((-2,-1,1,2,4),6):
    if inner(p,p):continue
    top=max(top,p.count(4))
    if p.count(4)>=4:assert p==(-1,2,4,4,4,4)
assert top==4
def rows(i):
    for d in (-2,-1,1,2):
        p=tuple(d if k==i else 4 for k in range(5))
        for r in range(-3,4):
            if not (inner(p,p)+r*r)%7:yield p,r
def cross(u,v):
    p,r=u;q,s=v
    return (inner(p,q)+r*s)%7
X=list(rows(0));Y=list(rows(1))
assert [(p[0],r)for p,r in X]==[( -1,0),(2,-3),(2,3)]
assert all(cross(u,u)==0 for u in X)
assert {cross(u,v) for u,v in combinations(X,2)}=={3,4}
for u,v in product(X,Y):
    r=u[1];s=v[1]
    assert cross(u,v)==(3 if bool(r)!=bool(s) else 1 if r==s else 4)
print('PASS six-clique: at most four hits; five-clique: three rows per slot, cross table verified')
def tau(n,b=4):
    q,r=divmod(n,b)
    return b*comb(q,2)+q*r
def bound(n):return (0 if n<=6 else 2 if n==7 else tau(n))
def sub(n):return min(tau(n),max(0,n-5)) if n<=7 else tau(n)
def five(r):return min(2*r-t+max(sub(r),tau(t,2)) for t in range(min(5,r)+1))
for n in range(100):
    assert sub(n)<=tau(n) and bound(n)<=sub(n)
    if n>=5:assert five(n-5)>=sub(n)
    if n>=6:assert 2*(n-6)+bound(n-6)>=bound(n)
for r in range(8,100):
    assert tau(r+5)-tau(r)==r+1+r//4<=2*r-5
    assert tau(r+6)-tau(r)==r+2+r//4+(r+1)//4<=2*r
print('PASS small residuals (size 0..7)')
print('peel five:', [five(r) for r in range(8)])
print('peel six:', [2*r+bound(r) for r in range(8)])
print('general bound at 5..20:', [bound(n)for n in range(5,21)])

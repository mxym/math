"""Exact arithmetic and finite contact-pattern checks for the zero-prism path ledger."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product

def gram(n, edges, extra=()):
    e={tuple(sorted(i)):3 for i in edges}
    e.update({tuple(sorted(i)):v for i,v in extra})
    return [[28 if i==j else 7-7*e.get(tuple(sorted((i,j))),0)
             for j in range(n)] for i in range(n)]

def dot(a,b,G):
    return sum(x*y*G[i][j] for i,x in enumerate(a) for j,y in enumerate(b))
def power(a,G): return dot(a,a,G)
def ring(n): return [(i,(i+1)%n) for i in range(n)]
def sub(a,b): return [i-j for i,j in zip(a,b)]
def plus(a,b): return [i+j for i,j in zip(a,b)]
def mult(c,a): return [c*i for i in a]
def basis(n,k): return [int(i==k) for i in range(n)]

assert power([1]*4,gram(4,ring(4)))==28
assert 26+28-2*28==-2
G5=gram(5,ring(5))
assert power([1]*5,G5)==70 and 26+70-2*35==26
ad=[frozenset(e) for e in ring(5)]
P=[S for r in range(6) for S in map(set,combinations(range(5),r))
   if all(sum(frozenset((i,j)) in ad for j in S-{i})<=1 for i in S)]
assert max(map(len,P))==3
assert all(sum(e<=S for e in ad)==1 for S in P if len(S)==3)
# Binomial moment solutions with <=15 adjacent triple tickets.
sols=[(84-(150-2*(90-3*k)-3*k)-(90-3*k)-k,150-2*(90-3*k)-3*k,90-3*k,k) for k in range(16)]
assert min(t[0] for t in sols if min(t)>=0)==9
assert all(a+b+c+d==84 and b+2*c+3*d==150 and c+3*d==90 for a,b,c,d in sols)
G3=gram(3,[(0,1),(1,2)])
assert power([1]*3,G3)==42 and 26+42-2*21==26
assert [26+power([1]*4,gram(4,[(0,1),(1,2),(2,3)],[((0,3),e)]))-2*28 for e in range(4)]==[40,26,12,-2]
assert all(neg<=2 for pos in range(2,4) for neg in range(4) if pos+neg<=4)
# Actual six marks T0,T1,T2,U0,U1,U2; last vector is w, zero on all.
G=gram(6,[(i,3+j) for i in range(3) for j in range(3) if j!=i])
G=[row+[7] for row in G]+[[7]*6+[26]]
T=[basis(7,i) for i in range(3)]; U=[basis(7,i+3) for i in range(3)]
w=basis(7,6); H=[sub(t,u) for t,u in zip(T,U)]; h=H[0]
assert all(dot(a,b,G)==42 for a in H for b in H)
u=[sub(t,mult(Q(1,2),h)) for t in T]
v=plus(plus(u[0],u[1]),u[2]); z=sub(w,v)
assert dot(z,h,G)==0 and power(z,G)==Q(31,2)
assert all(dot(z,ui,G)==-Q(7,2) for ui in u)
x=plus(z,mult(Q(1,2),h)); y=sub(z,mult(Q(1,2),h))
cs=[mult(-1,plus(z,ui)) for ui in u]
M=plus(plus(T[0],T[1]),T[2])
assert x==plus(sub(w,M),mult(2,h)) and y==plus(sub(w,M),h)
assert cs==[sub(sub(sub(M,w),ti),h) for ti in T]
assert all(power(p,G)==26 and sum(p)%3==1 and all(int(i)==i for i in p) for p in [x,y,*cs,w])
assert all([(dot(x,T[i],G),dot(x,U[i],G),dot(y,T[i],G),dot(y,U[i],G))==(7,-14,-14,7) for i in range(3)])
G4=gram(4,[(0,1),(0,2),(0,3)])
assert power([2,1,1,1],G4)==70 and 26+70-2*35==26
arr=[(15-t,3*t,45-3*t,t) for t in range(16)]
assert all(sum(a)==60 and a[1]+2*a[2]+3*a[3]==90 and a[2]+3*a[3]==45 for a in arr)
assert [a for a in arr if a[0]==4]==[(4,33,12,11)]
g=Counter({-1:12,0:18,1:9})
for k,v in enumerate((4,33,12,11)): g[k-2]+=v
assert g=={-2:4,-1:45,0:30,1:20} and sum(i*i*v for i,v in g.items())==81
print("PASS: physical C4/C5 obstruction, 2-path transfer, 3-path 40/26/12/-2, six-cycle inverse, four-root 381 star and 11 distal triple contacts")


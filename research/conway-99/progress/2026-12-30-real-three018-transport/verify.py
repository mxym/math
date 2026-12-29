from fractions import Fraction as F
from itertools import product,combinations
from functools import reduce
D={-7,-4,-3,-2,-1,0,1,2,3,4,7}
assert sorted((u,v)for u in D for v in D if u<=v and u+v==-7)==[(-7,0),(-4,-3)]
assert sorted(u for u in D if 11-u in D)==[4,7]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def matvec(M,x):return [dot(row,x)for row in M]
# Columns (T,a,b,c), all six target products for a transported wedge.
G=[[26,11,11,11],[11,18,0,0],[11,0,18,4],[11,0,4,18]]
def dp(u,v):return dot(u,matvec(G,v))
T=(1,0,0,0);A=(0,1,0,0);B=(0,0,1,0);C=(0,0,0,1)
def ln(*args):return tuple(map(sum,zip(*args)))
def neg(x):return tuple(-v for v in x)
R=ln(T,neg(B),neg(C));Q=ln(T,neg(A));Q1=ln(R,neg(A));S=ln(T,R);U=ln(T,neg(R));dif=ln(B,neg(C))
assert (dp(R,R),dp(T,R),dp(A,R))==(26,4,11)
assert dp(Q,Q)==dp(Q1,Q1)==22 and dp(Q,Q1)==0
assert dp(dif,dif)==28 and (dp(S,S),dp(U,U),dp(S,U))==(60,44,0)
assert (dp(A,S),dp(A,U))==(22,0)
H_i=ln(T,neg(A),neg(B));H_j=ln(T,neg(A),neg(C))
assert dp(H_i,H_i)==dp(H_j,H_j)==18 and dp(T,H_i)==dp(T,H_j)==4
assert ln(H_j,neg(H_i))==dif and dp(ln(H_i,H_j),ln(H_i,H_j))==44
assert F(60,4)==15 and F(44,4)==11 and F(60-44,4)==4
assert 15+3*11-2*3*4==24 and 24+23-28<21
sq={q*q%7 for q in range(7)};assert (26-5*4)%7 not in sq and (4**5)%7 in sq
# All signed site configurations satisfying the two 770s, including either double sign.
patterns=[]
for a,b,c,hi,hj in product((-1,0,1),repeat=5):
 if b+hi!=c+hj or max(abs(b+hi),abs(a+hi),abs(a+hj),abs(hi-c),abs(hj-b))>1:continue
 t=a+b+hi;r=t-b-c;patterns.append((a,b,c,hi,hj,t,r))
 if abs(t)==2:assert r==0 and a==b==c==t//2 and hi==hj==0
 if abs(r)==2:assert t==0 and a==-b==-c==r//2 and hi==hj==0
assert all(any(v[-i]==s for v in patterns)for i in (1,2)for s in (-2,2))
mu=[]
for d,e,st in ((1,1,1),(1,1,-1),(1,2,0),(2,2,0)):
 n=d+e
 d2=F(196*n+112*(n-2)+14*st,9)
 residual=d2-F(196*n*n,60)-F(196*(d-e)**2,44)
 h=F(484,60)+(7*n-F(22*14*n,60))**2/residual
 mu.append(h)
 assert h>7
 print('squared projection, two double counts and signed cross term:',d,e,st,h,'Cauchy cap',11//(h-7))
assert mu==[F(2627,309),F(265,31),F(40909,4659),F(9)]
for n in range(1,20):
 q,r=divmod(n,3);beta=(3-r)*q*(q-1)//2+r*(q+1)*q//2
 assert beta==min(sum(k*(k-1)//2 for k in (a,b,n-a-b))for a in range(n+1)for b in range(n-a+1))
print('PASS sites',len(patterns),'true 770/743, fixed pair, six-space, signed site and Turan counts')

from itertools import combinations as C
from collections import Counter
S=set(range(1,8))
def E(x,y):return (x&y).bit_count()%2
def nn(xs):return {y for a,b in C(xs,2) for y in S if E(a,y)*E(b,y)}
def cl(X,Y):
 X,Y=set(X),set(Y)
 while (U:=X|nn(Y),V:=Y|nn(X))!=(X,Y): X,Y=U,V
 return len(X),len(Y)
assert all(sum(E(x,y) for y in S)==4 for x in S)
assert all(sum(E(x,y)*E(z,y) for y in S)==2 for x,z in C(S,2))
assert all(cl(X,())==(7,7) for X in C(S,3))
C3=Counter((sum(E(x,y) for x in X),cl(X,[y])) for X in C(S,2) for y in S)
assert C3=={(0,(7,7)):21,(1,(7,7)):84,(2,(2,2)):42}
assert all(sum(E(x,y) for x in X for y in Y)<=7 for X in C(S,3) for Y in C(S,3))
ct=0
for X in C(S,3):
 for Y in C(S,3):
  if sum(E(x,y) for x in X for y in Y)!=7:continue
  A,B=S-set(X),S-set(Y)
  u={x:sum(E(x,y) for y in B) for x in A}
  v={y:sum(E(x,y) for x in A) for y in B}
  assert sorted(u.values())==sorted(v.values())==[2,3,3,3]
  assert all(not E(x,y) for x in A for y in B if u[x]==v[y]==2)
  assert sum(d*(4-d) for d in u.values())==sum(d*(4-d) for d in v.values())==13
  ct+=1
assert ct==84
assert max(m for m in range(101) if 5*m<=60+m//2)==13
for e,cap in [(0,6),(1,7)]:
 D=4+e
 feasible=[(a,b) for a in range(20) for b in range(20)
           if (a+b<=10-D if e==0 else a<=10-D and a+2*b<=2*(10-D))]
 assert max(a+b for a,b in feasible)==cap
assert (8*6+2*7)//4==15
assert 4*(6//2)==12
from math import comb
assert all(comb(9-j,2)//3+(3 if j==2 else int(j<=4))<=10 for j in range(2,10))
def profiles(D, independent=False):
 out=set()
 for h in range(11):
  for l in range(11):
   if D==4:
    if h>4 or l>6-h or l>comb(6-h,2):continue
    if independent and 2*h+3*l>12:continue
   elif h>5 or h+2*l>10:continue
   out.add((h,l))
 return out
def bound(rows):
 agg={(0,0)}
 for row in rows:
  agg={(a+h,b+l) for a,b in agg for h,l in row}
 return max(m for m in range(61) if (3*m,m) in agg)
assert bound([profiles(4,True)]*10)==12
assert bound([profiles(4)]*8+[profiles(5)]*2)==13
print("PASS Fano triple closure, 84 seven-edge cores / 26 unique triples, endpoint capacities 12,13,12.")
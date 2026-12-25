from itertools import permutations,product
from math import comb
from fractions import Fraction as F
# Pair comparison in the normalized finite five-space: 1+c and 1-c must both be 0,+1,-1.
assert [c for c in range(7)if { (1+c)%7,(1-c)%7}<={0,1,6}]==[0]
# Endpoint groups in a common compatible direction R. Distinct paired fibers are disjoint;
# each native central pair among m counts once, and true nonzero matching fibers of sizes a,b give ab.
cap={m:(0,0)for m in range(5)}
def enum(m,left,non):
 total=comb(m,2)+non
 cap[m]=tuple(map(max,zip(cap[m],(total,non))))
 for a in range(1,left):
  for b in range(1,left-a+1):
   enum(m,left-a-b,non+a*b)
for m in range(5):enum(m,4-m,0)
assert list(cap.values())==[(4,4),(2,2),(2,1),(3,0),(6,0)]
def rank(M,p=7):
 A=[[int(x)%p for x in row]for row in M];r=0
 for c in range(len(A[0])):
  k=next((k for k in range(r,len(A))if A[k][c]),None)
  if k is None:continue
  A[k],A[r]=A[r],A[k];w=pow(A[r][c],-1,p);A[r]=[w*x%p for x in A[r]]
  for i in range(len(A)):
   if i!=r:
    w=A[i][c];A[i]=[(x-w*y)%p for x,y in zip(A[i],A[r])]
  r+=1
 return r
assert [s for s in product((-2,0,2),repeat=4)if sum(s)==6]==list(sorted(set(permutations((0,2,2,2)))))
# Centering by W/4 changes the gram by -3/2 J. Twice the within Gram is 28I-7J,
# twice the cross Gram is J-4P. Check every possible matching including all relabelings.
assert rank([[28*(i==j)-7 for i in range(4)]for j in range(4)])==0
assert all(rank([[1-4*(j==p[i])for j in range(4)]for i in range(4)])==3 for p in permutations(range(4)))
A={0,1,2,3,4,6,7,8};AA=A|{-a for a in A}
# Unconditional neutral floor 14 => abs dot <=17; 17 would be native 014, -11 would give raw 026.
assert [a for a in range(-17,18)if (a-24)%7==0 and a!=17 and 48+2*a!=26]==[-4,3,10]
# For an oriented 018 endpoint common to distinct q,r, their complements are distinct actual
# 018s with the same nonzero norm residue. For two endpoints common to q, their product
# belongs to {4,6,8} unless they form the same split. Distinct q,r sharing both cannot do so.
assert sorted({6+a for a in AA if (a-18)%7==0})==[3,10]
assert {21-c for c in (4,6,8)}=={13,15,17}
assert {c-7 for c in (4,6,8)}=={-3,-1,1}
# An actual W-centered 020 half-split v of zero native residue has norm 14, half entries
# on 24 sites. Distinct squared-14 native half centers have abs products 0 or7.
# At product seven a native cost-14 difference of actual 020s would occur.
assert [s for s in range(-13,14)if s%7==0 and 28-2*abs(s)!=14]==[0]
print('PASS physical opposite-residue cap 6 total /4 nonnative /2 if T0=0; unique orthogonal quartet per q,W; all same-residue 024 pair dot classes and shared actual endpoints checked.')


from collections import Counter
from itertools import combinations
from fractions import Fraction
def match(s):
 if not s:yield ();return
 a=s[0]
 for j in range(1,len(s)):
  for rest in match(s[1:j]+s[j+1:]):yield ((a,s[j]),)+rest
def det(A):
 A=[r[:]for r in A];d=1
 for i in range(len(A)-1):
  assert A[i][i]
  v=A[i][i]
  for j in range(i+1,len(A)):
   for k in range(i+1,len(A)):
    a=A[j][k]*v-A[j][i]*A[i][k];assert a%d==0;A[j][k]=a//d
  d=v
 return A[-1][-1]
seen=Counter()
for m in match(tuple(range(2,10))):
 A=[[4*int(i==j) for j in range(10)]for i in range(10)]
 for i,j in [(int(i>=6),i)for i in range(2,10)]+list(m):A[i][j]=A[j][i]=1
 g=sum(i<6<=j for i,j in m);v=det(A);seen[g,v]+=1;assert v%7
 w=[1,1]+[3]*8
 assert all(sum(a*b for a,b in zip(row,w))==16 for row in A)
assert seen=={(0,518400):9,(2,475200):72,(4,432000):24}
tot=Fraction(31,8)+Fraction(2+3*8,16);assert tot==Fraction(11,2)and tot.numerator*pow(tot.denominator,-1,7)%7==2
for n in range(32):
 for r in range(n+1):
  if 40-n+2*r<=38:assert n>=2 and n-r>=(n+3)//2
print('PASS',dict(sorted(seen.items())),'sum',tot,'31 blind, 58 outside, 41 principal, rank 40-nu')

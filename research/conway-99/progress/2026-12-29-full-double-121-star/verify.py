from itertools import combinations
from pathlib import Path
# Enumerate the integers permitted by no double overload, including arbitrary slack
# up to T>=0. No global graph is asserted by the enumeration.
n=0;R=[]
for b in range(694):
 for m0 in range(b+1):
  m1=b-m0;d=693-b;g=2*m1+4*d;x=b+m0
  assert 1386-g//2==x
  for t in range((98-2*b-8*m0)//4+1):
   s=322+2*x+t; assert t>=0 and s+g==3094+t
   for B in range(98-2*b-8*m0-4*t+1):
    T=2*d-(4*s-8*b+B)
    assert 98-2*b-8*m0-4*t-B==T>=0
    assert 99-2*b-T==1+8*m0+4*t+B>=1
    assert b+4*m0+2*t<=49 and x<=49 and g>=2674 and d>=644 and s<=420
    n+=1;R.append((g,d,s,m0))
def parts(n,a=3):
 if not n:yield ();return
 for i in range(a,n+1):
  for p in parts(n-i,i):yield(i,)+p
P=list(parts(14))
assert len(P)==13 and len({p for p in P})==13
print(n,'integer ledgers; min g,d / max S,m0:',min(r[0]for r in R),min(r[1]for r in R),max(r[2]for r in R),max(r[3]for r in R),';',len(P),'cycle partitions.')

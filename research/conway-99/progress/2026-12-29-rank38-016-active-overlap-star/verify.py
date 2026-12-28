from pathlib import Path
from fractions import Fraction as F
from math import comb
from collections import Counter
P=Path(__file__).resolve().parent
KM=(1,1,3,6,8,11,15,19,24,24,24)
forms=set();tested=0
for row in (P/'forms.txt').read_text().splitlines():
 h,a,b,c=row.split();h=int(h);a,b,c=map(F,[a,b,c]);assert 7<=h<=24 and b>=0 and c>=0 and (h,a,b,c) not in forms
 forms.add((h,a,b,c))
 for k,t in enumerate(KM,4):
  for m in range(1,min(t,h)+1):
   if k>4*m:continue
   q,r=divmod(4*m,k);f=k*comb(q,2)+r*q
   assert k>=a*m-b*comb(m,2)-c*f and 8*m<=23*k-84
   tested+=1
assert {h for h,*_ in forms}==set(range(7,25))
print('PASS',len(forms),'distinct rational station/port support forms;',tested,'exact projected-star checks.')

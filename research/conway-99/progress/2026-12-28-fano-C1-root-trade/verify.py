"""Exact checks for the Fano endpoint/root trade. Zhang, Yongxian."""
from itertools import combinations, product
assert [(a,b) for a in range(7) for b in range(a,7) if a+b==10]==[(4,6),(5,5)]
assert min(len(set(x)&set(y)) for x,y in combinations(combinations(range(5),4),2))==3
for m in (4,5,6):
 n=38-2*m;assert n<=30 and n+23+2*(7*(-2)+4)<=33
 if m<5:continue
 cases=[]
 for s in range(-2,3):
  b=3*s;p=m-b;md=s-p
  if min(b,p)<0:continue
  if s==0:
   assert 0<30-2*(2*m-7*s)<=10;continue
  if m==6 and b==3:
   assert md<=-2 and 8-b==5;continue
  if m==6 and b==6:
   assert md==2 and 8-b==2;continue
  cases.append(s)
 assert cases==([1] if m==5 else [])
for a in range(9):
 for b in range(9):
  if a-b==0 and b<=1:assert a<=1
assert 2*5-7==3 and 2*4-7==1
assert 50+28-44==34 and (34-2*16)//2==1 and 17>2*4
assert 50+30-44==36 and (36-2*16)//2==2
for V in range(7):
 for t in product(range(3),repeat=V):
  r=sum(t);T=t.count(2);nroot=sum(v>0 for v in t);assert r-T==nroot
  for h in range(1<<V):
   R=sum(v for i,v in enumerate(t) if h>>i&1);C=h.bit_count()
   assert C+r-T-V<=R
print("PASS: two distinct C3 receipts per C1-root; without 228 every C1 receipt is rootless.")

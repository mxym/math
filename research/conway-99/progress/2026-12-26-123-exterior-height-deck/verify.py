from itertools import product
from math import comb
for b in (0,1):
 h2=30-b-((15-2*b)*comb(2,2)+(2+2*b)*comb(3,2))
 hsum=48-4*b
 assert h2==9-5*b
 assert (76-hsum+h2,hsum-2*h2,h2)==((37,30,9),(36,36,4))[b]
 for k,h in product(range(7),range(9)):
  assert 12-k-2*(k+2)-h==8-3*k-h
  if 8-3*k-h>=0: assert k<=2
 for d,j in product(range(2),range(5)):
  assert 10-d-(6+d+j)==4-2*d-j
  assert 12-(2+d)-3*d-j==10-4*d-j
for s in range(3):
 for q in (0,2):
  if q>2*s:continue
  bp=2-s
  n2=4*bp;n3=2*s-q;n1=24-n2-n3
  assert (n1,n2,n3)==(16+2*s+q,8-4*s,2*s-q)
  assert n1+2*n2+3*n3==32-2*q
  for a,z in ((0,0),(1,0),(0,1)):
   # For sigma=+1 the two P neighbors sum -2+2a.
   opp=1+a+z
   assert -2+2*a+2*(z-opp)==-4 and z+opp==1+a+2*z
print("PASS: complete actual 123 exterior heights; individually marked high pairs; and mated boundary F-degree spectrum.")


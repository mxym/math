from fractions import Fraction as F
def Q(d,k,s,t,p,q):
 return 9*d-21*k+F(3*(s*t-3*p*t-3*q*s-33*p*q),7)
count=0
for v in range(2):
 qs=Q(220,97+12*v,35,35,0,0);qa=Q(25,11,-11,-11,1,1)
 assert qs==468-252*v and qa==60
 for b in range(6):
  no=11-b
  if no>9:continue
  for center in range(v+1):
   if no-center>9-v:continue
   acs=-3*no-2*center
   qas=Q(0,acs,-11,35,1,0)
   assert qas>=168 and qas*qas-qa*qs>=144
   count+=1
print("PASS",count,"integer ledgers; even worst-case determinant",60*468-168**2)

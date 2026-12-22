"""Direct scalar multiplicities for the traceless graph quadratic; no elimination."""
from verify import *
for s,want in [(0,{(0,26):4}),(1,{(0,26):4,(2,32):4,(4,44):8})]:
 for n in(1,2):
  q=1 if s==0 else 3;inv=pow(q,-1,7);D={}
  for (a,t),W in projections(s,n).items():
   m=(1+int(a!=0))*sum(chi[(inv*(w[0]+5*w[1])%7,-inv*(w[2]+5*w[3])%7)]for w in W)
   if m:D[a,t]=m
  assert D==({}if n==1 else want);print('ROW',s,n,D)
print('EXCLUDED M52:',ham())

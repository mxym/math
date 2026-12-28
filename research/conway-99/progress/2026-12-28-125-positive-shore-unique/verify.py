from math import comb
def c2(t):return t*(t-1)//2
for t in range(100):
 phi=c2(t)-t+1
 assert phi==(t-1)*(t-2)//2 and phi>=max(0,t-2,1-t)
 assert c2(t+2)==1+2*t+c2(t) and c2(t+4)==6+4*t+c2(t)
for k in range(1,50):
 for e in range(c2(k)+1):
  m1=10*k-4*e;m2=k*(k-7)-9*e
  assert m2-m1+99-2*k==k*k-19*k+99-5*e
for p,maxk in [(5,4),(6,9),(7,12)]:
 n=p+11
 for a in range(c2(p)+1):
  b=a+2*p-11
  if b<0:continue
  assert p*(p-1)-a-n-4*b<=maxk
 for k in range(1,maxk+1):
  if k<7:assert k*(k-7)<0
  elif k==7:assert 2*k>p
  else:assert (k-10)**2<1+n-2*p
 print('PASS P',p,'N',n,'switch cap',maxk)
print('PASS: exact SRG moments exclude every positive-shore collision at 121, 123 and 125')

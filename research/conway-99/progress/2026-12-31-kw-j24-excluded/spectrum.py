from math import isqrt, comb
n,d,m=27,17,9
def lower(n,p,d,k=0,Q=400):
 m=n-1-d
 amax=(2*Q+4*n*Q//9)
 V=10**30; count=0
 for a in range(2*p*Q//n,amax+1):
  b=a+1
  lo=(2*p-4*m)*Q*Q-b*b
  hi=(2*p-4*m)*Q*Q-a*a
  disc=(d-1)*(d*hi-(a+2*m*Q)**2)
  if disc<0:continue
  root=isqrt(disc);root+=root*root<disc
  ell=max(-b,(-b-2*m*Q-root)//d)
  c=(-a-b-4*m*Q-2*ell)//(2*(d-1))
  s3=a**3+8*m*Q**3+min((2*c+ell)*lo,(2*c+ell)*hi)+min((c*c+2*c*ell)*(a+2*m*Q),(c*c+2*c*ell)*(b+2*m*Q))+d*c*c*ell
  ub=(b+ell)*2*p*Q-b*ell*n
  v=6*Q**3*n*p-6*Q*ub+(3+k)*max(0,s3)
  V=min(V,v);count+=1
 return -(-V//(6*Q**3)),count



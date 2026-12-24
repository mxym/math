from fractions import Fraction as Q
def table(s,e):
 n=s//2;A=18-Q(s,4);l=Q(4*s,9)-1; y=Q(s,4)-A*l/43
 b=Q(s*s+1035*s+504*e,3969)-1-l*l/43
 baseline=A*A/43+y*y/b
 if e==0:return baseline,baseline
 g=Q(40,63)-Q(4,s)
 def z(h,k):return Q(2-9*k,63)-h*Q(2,s)
 def t(D,c):
  t0=n-(8+D)+c;t1=8+D-2*c
  return (g*g/2+(n-D)*z(1,0)**2+(D-2)*z(1,1)**2+t0*z(-1,0)**2+t1*z(-1,1)**2+c*z(-1,2)**2)/g
 small=min(t(D,c)for D in range(2,n-6)for c in [0,1]if n-(8+D)+c>=0)
 corr=max(abs(Q(4-9*k,63)+Q(4,s))/g for k in range(4))
 beta=A/43+y*(small-l/43)/b
 return baseline,baseline+2*beta*beta/(1+corr*corr)
for s,theta in [(20,Q(25,4)),(22,Q(63,10)),(24,Q(63,10))]:
 vals=[table(s,e)[1] for e in range((s//2)*(s//2-7)//9+1)]
 assert min(vals)>theta
 print('PASS s',s,'minimum',min(vals),'at e',vals.index(min(vals)),'price',theta)
assert (Q(144)-4+12*(16-4))//(Q(63,10)-4)==123


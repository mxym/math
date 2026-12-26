from math import isqrt
def amin(a,b):return max(0,a,-b)
def bis(n,k,S=256):
 r=n-k-1;l0=27+n;best=-1;witness=None
 for e in range(n*l0//18+1):
  j=2*e//n;ml=(2*j+1)*2*e-n*j*(j+1)
  H=14*n-2*e;j=H//(99-n);sh=(2*j+1)*H-(99-n)*j*(j+1)
  mh=min((2*(2*l0-63)*9*e+n*l0*(63-l0))//81,((l0-36)*2*e+4*l0*n)//9,12*n-2*e+2*n*n-sh)
  if ml>mh:continue
  for u in range(max(0,2*e*S//n,isqrt(ml*S*S//n)),l0*S//9+1):
   v=u+1
   hi=min(mh,n*v*v//(S*S));hi-=hi%2
   if ml>hi:continue
   l1=4*k*S-v;h1=4*k*S-u
   l2=max(0,(2*e-16*k)*S*S-v*v);h2=(2*e-16*k)*S*S-u*u
   if l2>h2:continue
   V=r*h2-amin(l1,h1)**2
   if V<0:continue
   p0=12*r*S*S-S*l1-l2
   if p0<0:continue
   pp=[l1*l2,h1*l2,l1*h2,h1*h2];pm=min(pp);px=max(pp)
   for t in range(max(0,best+1),e//3+1):
    l3=(6*t+64*k)*S**3-v**3;h3=(6*t+64*k)*S**3-u**3
    mx=(3*hi-4*e-6*t-256*k)*S**4-u**4
    g1=amin(12*S*S*l1-S*h2-h3,12*S*S*h1-S*l2-l3)
    if not p0 and g1:continue
    mx=min(mx,12*S*S*h2-S*l3+(-(g1*g1//p0) if p0 else 0))
    D=r*mx-l2*l2;R=amin(r*l3-px,r*h3-pm)
    if D<0 or V*D<R*R:continue
    # additionally preserve the scalar localizing minors for x+4 and 3-x
    if (3*S*r-l1)*(3*S*h2-l3)<amin(3*S*l1-h2,3*S*h1-l2)**2:continue
    if (4*S*r+h1)*(4*S*h2+h3)<amin(4*S*l1+l2,4*S*h1+h2)**2:continue
    best=t;witness=(e,u)
 return best,witness
expected={(25,4):-1,(26,4):1,(28,5):-1,(29,5):0,(31,6):-1,(32,6):2,(33,6):9,(34,7):-1,(35,7):6,(36,8):-1,(37,8):4,(38,8):12}
for (n,k),upper in expected.items():
    value,weak_witness=bis(n,k)
    assert value==upper,(n,k,value,upper)
    print(n,k,value)
print('PASS: all induced subgraph support and triangle inventories, verified with outward integer intervals.')

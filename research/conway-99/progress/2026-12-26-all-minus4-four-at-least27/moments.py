from functools import cache
@cache
def rc(n,e,M,S):
 o=99-n; eo=693-14*n+e; cross=14*n-2*e; mo=196*o-28*cross+12*n-2*e+2*n*n-M;v=o*mo-(2*eo)**2
 assert v>=0
 def lowroot(u):
  # t=(1+x+2eo/o)=(o(S+u)+2eo S)/(o S)
  h=S+u; tt=o*h+2*eo*S; uu=9*h+(27+o)*S
  # 2Rmin = (2o² S/tt) + 18 v o S³/(tt² uu); multiplied by S
  return 2*o*o*S*S*tt*uu+18*v*o*S**4,tt*tt*uu
 def highroot(u):
  h=S+u; tt=o*h+2*eo*S; uu=h-4*S
  assert uu>0
  return 2*o*o*S*S*tt*uu+2*v*o*S**4,tt*tt*uu
 F=[]
 for u in range(max(4*S,2*e*S//n,isqrt(M*S*S//n)),(27+n)*S//9+1):
  a,b=lowroot(u+1);c,d=highroot(u)
  if (14*S-u)*b>=a and (14*S-u-1)*d<=c:F.append(u)
 return F
from math import isqrt
def amin(l,h):return max(0,l,-h)
def allowed(n,k,j,e,t,M,Z,S):
 r=n-k-j-1;edge=2*e
 lowfrac=(2*e*S)//n;lowroot=isqrt(M*S*S//n)
 L=max(lowroot,lowfrac);H=(27+n)*S//9
 if M>n*(27+n)**2//81 or L>H:return False
 for u in rc(n,e,M,S):
  v=u+1
  l1=(4*k-3*j)*S-v;h1=l1+1
  l2=max(0,(2*e-16*k-9*j)*S**2-v**2);h2=(2*e-16*k-9*j)*S**2-u**2
  if l2>h2:continue
  l3=(6*t+64*k-27*j)*S**3-v**3;h3=(6*t+64*k-27*j)*S**3-u**3
  l4=max(0,(Z-256*k-81*j)*S**4-v**4);h4=(Z-256*k-81*j)*S**4-u**4
  if l4>h4:continue
  V=r*h2-amin(l1,h1)**2;D=r*h4-l2**2
  if V<0 or D<0:continue
  ps=(l1*l2,l1*h2,h1*l2,h1*h2);g=amin(r*l3-max(ps),r*h3-min(ps))
  if V*D<g*g:continue
  g0=12*S*S*r-S*l1-l2;g1=amin(12*S*S*l1-S*h2-h3,12*S*S*h1-S*l2-l3);g2=12*S*S*h2-S*l3-l4
  if g0<0 or g2<0 or g0*g2<g1**2:continue
  g0=3*S*r-l1;g2=3*S*h2-l3;g1=amin(3*S*l1-h2,3*S*h1-l2)
  if g0<0 or g2<0 or g0*g2<g1**2:continue
  g0=4*S*r+h1;g2=4*S*h2+h3;g1=amin(4*S*l1+l2,4*S*h1+h2)
  if g0<0 or g2<0 or g0*g2<g1**2:continue
  return True
 return False
def both(n,k,t,S):
 b=99-n;ret=[]
 for e in range(n*(27+n)//18+1):
  j=2*e//n;ml=(2*j+1)*2*e-n*j*(j+1);L=14*n-2*e;h=L//b
  mh=min((2*(2*(27+n)-63)*9*e+n*(27+n)*(63-(27+n)))//81,(((27+n)-36)*2*e+4*(n+27)*n)//9,12*n-2*e+2*n*n-((2*h+1)*L-b*h*(h+1)))
  for M in range(ml,mh+1,2):
   exM=12*n-2*e+2*n*n-M;ML=196*b-28*L+exM;eb=693-14*n+e;tb=231-7*n+e-t
   ds=2079-84*n+n*(n-1)//2+11*e-(M-2*e)//2+3*t
   top=(M-2*e-6*t)//8
   for c in range(top+1):
    a=2*M-2*e+8*c;cb=c+ds;ab=2*ML-2*eb+8*cb
    if cb<0 or ab>3*ML-4*eb-6*tb:continue
    # share most λ intervals in coarse-to-fine passes
    if all(allowed(n,k,0,e,t,M,a,s) and allowed(b,max(0,44-n),max(0,54-n+k),eb,tb,ML,ab,s) for s in [1,8,64,S]):
     ret.append((e,M,c,(M-2*e)//2-4*c))
 return ret

EXPECTED=[(73,858,89,0),(73,866,90,0),(74,860,89,0),(74,862,89,1),(74,864,89,2),(74,868,90,0),(74,870,90,1),(74,872,90,2),(74,874,90,3),(75,870,90,0),(75,872,90,1),(75,874,90,2),(75,876,90,3),(75,878,90,4),(75,878,91,0),(75,880,90,5),(75,880,91,1),(75,882,90,6),(75,882,91,2)]
if __name__=='__main__':
 a=both(26,4,0,2048);b=both(26,4,1,2048)
 assert a==EXPECTED and b==[]
 print('PASS n=26 k=4 by both-shore moments and principal Perron resolvents:',len(a),len(b))

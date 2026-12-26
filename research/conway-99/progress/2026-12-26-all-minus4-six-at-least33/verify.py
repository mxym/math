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
def divc(x,y):return -((-x)//y)
def vecL3(n,e,M):
 s=e*2;v=n*M-s*s;a=2*n*s*M-s**3
 return divc(a-4*n*v,n*n), (a+3*n*v)//(n*n)
def comp4(n,k,j,e,t,m,c,w):
 s=2*e;r=n-k-j-1
 s1=-s+4*n*k-3*n*j
 s2=s*n*n-2*m*n+s*s-16*n*n*k-9*n*n*j
 s3=6*t*n**3-3*w*n*n+3*m*s*n-s**3+64*n**3*k-27*n**3*j
 U=(2*m-s+8*c)*n**4+4*s*w*n*n+2*m*m*n*n-4*s*s*m*n+s**4-256*n**4*k-81*n**4*j
 v=r*s2-s1*s1;g=12*n*n*r-n*s1-s2
 if v<=0 or g<=0:return None if v<0 or g<0 else (0,10**12) # safely relax equality
 if (3*n*r-s1)*(3*n*s2-s3)<(3*n*s1-s2)**2 or (4*n*r+s1)*(4*n*s2+s3)<(4*n*s1+s2)**2:return None
 min4=divc(s2*s2*v+(r*s3-s1*s2)**2,r*v)
 max4=12*n*n*s2-n*s3-divc((12*n*n*s1-n*s2-s3)**2,g)
 den=4*n**3;lo=divc(U-max4,den);hi=(U-min4)//den
 v=n*m-s*s;alpha=n*n*w-2*n*s*m+s**3
 if not -4*n*v<=alpha<=3*n*v:return None
 if v>0:
  ex=-2*n*s*w+s*s*m
  beta0=divc(v**3+alpha**2,n*v);beta1=(12*n*n*v-n*alpha+v*v)//n
  lo=max(lo,divc(beta0-ex,n*n));hi=min(hi,(beta1-ex)//(n*n))
 if hi<lo:return None
 return lo,hi
def walkcut(n,k,e,t,m,c):
 b=99-n;s=2*e;h=14*n-s;eb=693-14*n+e;sb=2*eb;tb=231-7*n+e-t;mb=196*b-28*h+12*n-s+2*n*n-m
 cb=c+2079-84*n+n*(n-1)//2+11*e-(m-s)//2+3*t
 x=2*n-14;y=2*b-14
 # w_out - w = y*s - x*sb + 13*(mb-m).
 dw=y*s-x*sb+13*(mb-m)
 l,r=vecL3(n,e,m);l1,r1=vecL3(b,eb,mb);l=max(l,l1-dw);r=min(r,r1-dw)
 for w in range(l+(l%2),r+1,2):
  wb=w+dw;L=comp4(n,k,0,e,t,m,c,w)
  if not L:continue
  R=comp4(b,max(0,44-n),max(0,54-n+k),eb,tb,mb,cb,wb)
  if not R:continue
  tsum=12*m-w+2*s*s-x*x*b-169*mb+26*wb+26*x*sb-2*x*mb
  lo=max(L[0],tsum-R[1]);hi=min(L[1],tsum-R[0])
  # L4=||B*deg||² = sum B*deg = M modulo two
  if lo+(lo-m)%2<=hi:return True
 return False
from functools import cache
def hists(n,e,M):
 V=M-24*e+36*n;ss=2*e-6*n;ex=V-ss
 P=[a for a in range(-6,9)if a not in(0,1)and a*(a-1)<=ex]
 def rec(i,h,rem,left,vs):
  if i==len(P):
   if rem:return
   b=ss-vs
   if 0<=b<=left:yield tuple(sorted(h+[0]*(left-b)+[1]*b))
   return
  a=P[i];d=a*(a-1)
  for k in range(min(rem//d,left)+1):
   yield from rec(i+1,h+[a]*k,rem-d*k,left-k,a*k+vs)
 return rec(0,[],ex,n,0)
def cut(n,e,M,t,c,pr=False):
 r=(M-2*e)//2-3*t-4*c;res=[]
 for vs in hists(n,e,M):
  ds=[v+6 for v in vs]
  if sum(max(0,d*(d+1)//2-n+1)for d in ds)-3*t>r:continue
  o=sum(x%2 for x in ds);b=n-o;so=sum(x for x in ds if x%2);sb=2*e-so
  for k in range(min(2*r,so,sb)+1):
   if (so-k)%2 or k<sum(max(0,d-(o if d%2 else b)+1)for d in ds if d%2) or k<sum(max(0,d-b+1)for d in ds if d%2==0):continue
   if o*b and not k:continue
   if (so-k)//2>o*o//4+t or (sb-k)//2>b*b//4+t:continue # remove one edge per triangle before Mantel
   if (so-k)//2>o*(o-1)//2 or (sb-k)//2>b*(b-1)//2:continue
   a=27*o+o*o-9*(so-k);d=27*b+b*b-9*(sb-k);f=o*b-9*k
   if a<0 or d<0 or a*d<f*f:continue
   # (+4I−2J/11)_blocks
   a=44*o-2*o*o+11*(so-k);d=44*b-2*b*b+11*(sb-k);f=-2*o*b+11*k
   if a<0 or d<0 or a*d<f*f:continue
   res.append((tuple(sorted((z,ds.count(z))for z in set(ds))),o,so,k))
 return res

if __name__=='__main__':
 full=[]
 for n,k,mb in [(26,4,1),(29,5,0),(32,6,2)]:
  for ti in range(mb+1):
   R=both(n,k,ti,2048);rows=[(e,m,c,r)for e,m,c,r in R if walkcut(n,k,e,ti,m,c)]
   aa=[(e,m,c,r,z)for e,m,c,r in rows for z in cut(n,e,m,ti,c)]
   full+= [(n,ti,len(R),len(rows),len(aa))]
   print('n,k,t; two-Perron, joint-walk, parity-degree',n,k,ti,len(R),len(rows),len(aa),aa[:4],flush=True)
   if n==26 and not ti:assert rows==[(75,870,90,0),(75,878,91,0)]
   if n==29:assert rows==[(89,1096,114,3)]
   if n==32 and not ti:assert aa==[(102,1324,138,8,(((5,8),(6,4),(7,20)),28,180,16))]
   if n==32 and ti:assert not aa
 assert [(n,t,w)for n,t,s,w,j in full]==[(26,0,2),(26,1,0),(29,0,1),(32,0,33),(32,1,5),(32,2,0)]
 print('PASS all 32-site six-mode inputs reduced to the single saturated four-even cycle')

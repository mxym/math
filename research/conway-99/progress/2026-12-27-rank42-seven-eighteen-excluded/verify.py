from math import comb,isqrt
from collections import Counter
from fractions import Fraction as Z
from sympy import Poly,ZZ,Rational,symbols
x=symbols('x')
M=2*7**5
D0=22**7//64
def val(c,x):
 s=0
 for a in c:s=s*x+a
 return s
def vr(c,l,r):
 # rigorous range of a polynomial on [l,r] using the mean-value bound
 z=val(c,l);R=max(abs(l),abs(r))
 m=val([abs(a)*(len(c)-1-i) for i,a in enumerate(c[:-1])],R)
 return z-(r-l)*m,z+(r-l)*m
def allreal(c):
 roots=Poly.from_list(c,x,domain=ZZ).intervals(eps=Rational(1,10**8))
 if sum(m for _,m in roots)!=len(c)-1:return []
 return [tuple(Z(int(z.p),int(z.q))for z in b)for b,m in roots for _ in range(m)]
def go(s,d):
 # char(H), H=B+7d, trace -2
 cs=[1,2,(4-s)//2];counts=Counter();leaves=[]
 def rec():
  k=len(cs);base=[a*comb(7-j,k-j)for j,a in enumerate(cs)]+[0]
  # For real roots of H, |e_k| <= binom(7,k)*(s/7)^(k/2), by Cauchy+Maclaurin.
  cap=isqrt(comb(7,k)**2*s**k//7**k);lo,hi=-cap,cap
  if k<7:
   r=allreal([a*(k-i)for i,a in enumerate(base[:-1])])
   if len(r)!=k-1:return
   for i,(l,u)in enumerate(r,1):
    left,right=vr(base,l,u)
    if (k-i)%2==0:lo=max(lo,-right)
    else:hi=min(hi,-left)
  mod=7**max(0,k-2)*(2 if k%2 else 1)
  for b in range(-((-lo)//mod),hi//mod+1):
   a=b*mod;cs.append(a)
   # Number of nonzero rows of B+I acting mod7 is <=5.
   if k==3 and val(cs,7*d-1)*(7*d-1)**4%49:cs.pop();continue
   counts[k]+=1
   if k<7:rec()
   elif a:
    f2=val(cs,14*d)
    if f2 and f2%M==0 and abs(a*f2)>=M*D0:
     roots=allreal(cs)
     if len(roots)==7:
      kpos=0
      for lo1,hi1 in roots:
       lo1-=7*d; hi1-=7*d
       if hi1 < -7 or lo1>7:kpos+=1
       else:assert lo1>-7 and hi1<7
      leaves.append((tuple(cs),kpos,a//M,f2//M))
   cs.pop()
 rec();print('square',s,'prefix counts', sorted(counts.items()),'real leaves',len(leaves))
 return leaves
if __name__=='__main__':
 leaf=go(184,1)
 assert len(leaf)==4
 for c,k,a,b in leaf:
  assert k==4 and a==-1 and abs(a*b)*M < 2*D0
  print(c,'inertia +4/-3','det pair',a,b)
 assert sorted(b for c,k,a,b in leaf)==[2058,2069,2083,2195]
 print('PASS: the even seven-dimensional L would have determinant -2*7^5 and signature +1, excluded by the Milgram congruence.')

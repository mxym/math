
from math import isqrt
def ds(n):
 for j in range(1,isqrt(n)+1):
  if n%j==0:
   yield j
   if j*j!=n:yield n//j
def grams(D):
 for a in range(22,isqrt(4*D//3)+1,2):
  for b in range(a//2+1):
   z=D+b*b
   if z%a:continue
   c=z//a
   if c>=a and c%2==0:yield (a,b,c)
def ranks(E,depth=3):
 out=[]
 for h in range(-isqrt(2*(E+98)),isqrt(2*(E+98))+1):
  if (E+100+2*h)%49 or (h+2)%7:continue
  p=h*h-E-98
  if p%2:continue
  p//=2
  sig=(h+2)//7;beta=(p+h+1)
  if beta%49:continue
  beta//=49
  disc=sig*sig-4*beta
  if disc<0:continue
  DD=(p+49)**2-49*h*h
  if not DD:continue
  for D in sorted(ds(abs(DD))):
   if D<363 or D%7 not in (1,2,4):continue
   for a,b,c in grams(D):
    if depth==1:out.append((h,D,a,b,c));continue
    # invariant integer operator T=(B+I)/7, trace sig, det beta
    # column (m,k); G selfadj etc; norm/tr bound using discr:
    # G((2T-sig I)x,(2T-sig I)x) = disc G(x,x)
    # x=e1, so (a(2m-sig)+2bk)^2+4D*k^2=disc*a^2.
    top=isqrt(disc*a*a//(4*D))
    for k in range(-top,top+1):
     t=disc*a*a-4*D*k*k;v=isqrt(t)
     if v*v!=t:continue
     for j in set([v,-v]):
      mm=j-2*b*k+a*sig
      if mm%(2*a):continue
      m=mm//(2*a);nu=sig-m
      lm=b*(m-nu)+c*k
      if lm%a:continue
      l=lm//a
      if m*nu-l*k!=beta:continue
      cc=49*sig-14;dd=-49*beta-48
      # M=(B^2-49I)|W = cc*T + dd*I; actual symmetric K=H L H^T
      Ginv=[[c,-b],[-b,a]]
      N=[(cc*m+dd)*c-cc*l*b,-(cc*m+dd)*b+cc*l*a,cc*k*c-(cc*nu+dd)*b,-cc*k*b+(cc*nu+dd)*a]
      if depth>=3 and any(q%D for q in N):continue
      if depth>=4:
       if (N[0]//D)%2 or (N[3]//D)%2:continue
       if any(a*i*i+2*b*i*j+c*j*j==24 for i in range(-2,3) for j in range(-2,3)):continue
      out.append((h,D,a,b,c,m,l,k,nu,DD))
 return out

if __name__=='__main__':
 results={e:ranks(e,4)for e in range(170,296,14)}
 assert [e for e,x in results.items()if x]==[240]
 assert {r[2:5]for r in results[240]}=={(30,0,30),(32,8,32),(30,0,60),(60,0,60)} and len(results[240])==4
 assert all(r[5:9]==(2,0,0,2)for r in results[240])
 for a,b,c in [(30,0,30),(32,8,32)]:
  d=a*c-b*b
  assert 120*c==120*a==4*d and (a-b)//2<16
 assert 85**2-2*84**2==-71*97 and 160*97>6887
 print('PASS: eight physical prices exclude real rank two; E240 four primitive Grams, two ruled out by actual supports')

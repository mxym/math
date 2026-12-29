"""Exact single-sum projection and common-neighbour ledgers; standard library."""
from math import comb
from fractions import Fraction as Q
def W(t,n):
 if t<0 or n<0 or n==0 and t:return 10**8
 if n==0:return 0
 a,b=divmod(t,n);return n*comb(a,2)+a*b
def bounds(r,k,o,m):
 h=2*r-4*o; assert 12-2*k-o==0
 s=(56-h-o)//2; assert 2*s+h+o==56
 z=99-k-s-h;X=o*m;Y=z-X
 if Y<0:return
 f=10*r//(98-4*r);d=12*r//(128-4*r)
 if k==6:f=d=0
 if r==18:f=min(f,2);d=min(d,1)
 b=(r-18)**2;alpha=r*r-b+f*((r-14)**2-b)+d*((r-16)**2-b)
 for ep in range(comb(k,2)+1):
  for em in range(comb(s,2)+1):
   for pm in range(k*s+1):
    hp=16*k+4*ep-2*pm;hm=2*pm-4*em;eh=2*h+hp-hm
    pz=14*k-2*ep-pm-hp;mz=14*s-2*em-pm-hm;hz=14*h-2*eh-hp-hm
    if min(hp,hm,eh,pz,mz,hz)<0 or hz<6*X:continue
    if eh>h*(27+h)//18:continue
    if sum(W(t,n) for t,n in ((2*ep,k),(pm,s),(hp,h),(pz,z)))>2*comb(k,2)-ep:continue
    if sum(W(t,n) for t,n in ((2*em,s),(pm,k),(hm,h)))+min(W(i,X)+W(mz-i,Y) for i in range(min(mz,X+pz)+1))>2*comb(s,2)-em:continue
    if 3969*h*h*m>4*(784*h+h*(h-1)+126*eh)*(alpha+b*m):continue
    if not o:
     D=max(j for j in range(h+1)if 63*j<=28*h and (28*h-63*j)**2<=(h-j)*(784*h+h*(h-1)+126*eh-3969*j))
     if r*r*m>D*(alpha+b*m):continue

    if o:
     ok=False
     for px in range(min(pz,k*X)+1):
      for mx in range(min(mz,s*X,X+px)+1):
       hx=8*X+2*px-2*mx
       if min(hx-6*X,hz-hx)<0:continue
       sets=(((2*ep,k),(pm,s),(hp,h),(px,X),(pz-px,Y)),
             ((2*em,s),(pm,k),(hm,h),(mx,X),(mz-mx,Y)),
             ((2*eh,h),(hp,k),(hm,s),(hx,X),(hz-hx,Y)))
       if all(sum(W(t,n)for t,n in group)<=2*comb(n0,2)-e0 for group,n0,e0 in zip(sets,(k,s,h),(ep,em,eh))):
        ok=True;break
      if ok:break
     if not ok:continue
    yield(ep,em,pm,eh)
def check(caps,supportdim):
 # The two new ledgers need only ban the first violating number of splits:
 # any larger set would contain such a subset with the very same fixed sum.
 assert len(list(bounds(18,5,2,14)))==0
 assert len(list(bounds(19,5,2,21)))==0
 assert len(list(bounds(19,6,0,1)))==0
 from fractions import Fraction as Q
 high={}
 for r in range(7,20):
  for k in range(3,7):
   for o in range(13-2*k):
    m=caps(r,k,o)
    if r==18 and k==5:
     if o==2:m=min(m,13)
     elif o<=1:
      h=36-4*o;u=Q(784*h+h*(h-1)+126*(h*(27+h)//18),3969)
      m=min(m,(4*u*360)//(h*h))
    if r==19 and k==5 and o==2:m=min(m,20)
    if r==19 and k==6:m=0
    high[r]=max(high.get(r,0),comb(k,3)*(21-r)*m)
 print('entrywise station and two-point price limits',sorted(high.items()))
 assert max(high.values())==400 and high[18]==390 and high[19]==400
 return 400

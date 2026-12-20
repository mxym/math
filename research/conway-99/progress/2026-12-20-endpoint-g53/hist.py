from itertools import product
from fractions import Fraction as F
from math import comb,ceil
c=[F(68,195),F(21779,49140),F(809,1365)]
def calc(G,V, extras=True):
 d=9*G-474; U=d+V; keep=[]; best=1000
 for z in range(U+1):
  for w in range(U+1-z):
   for a in range(U+1-z-w):
    for b in range(U+1-z-w-a):
     r=U-z-w-a-b; q=4*V-w-2*a-2*b-3*r; p=r-q
     if q<0 or p<0:continue
     # z,w,a,b,p,q : t0,1,2adj,2opp,3,4
     pairs=a+b+3*p+6*q; E=max(0,pairs-V*(V-1)//2)
     if E>V//2:continue
     L=a+2*p+4*q;
     y=min(99,4*V+2*d-(ceil(F(2*L,3)) if extras else 0))
     hc=max(0,99-y-(9*G//10),ceil(F(2,3)*(2079-9*G-14*99-7*y)))
     ns=(2*z+w+b,w+2*a+p,b+p+2*q)
     cost=sum(u*v for u,v in zip(c,ns))+F(48,91)*V+F(2,13)*hc
     if extras:cost+=F(61,1170)*L+2*(1-c[2])*E
     best=min(best,cost)
     if cost<=F(300,13):keep.append((z,w,a,b,p,q))
 return len(keep),best,keep
if __name__=='__main__':
 for g in range(53,57):
  for v in range(0,18):
   if v<8 and g==53:continue
   if (v+9*g-474)*952+720*v>31500:continue
   n,b,keep=calc(g,v);print(g,v,n,round(float(b),4), 'simple boundaries',calc(g,v,False)[:1], flush=True)


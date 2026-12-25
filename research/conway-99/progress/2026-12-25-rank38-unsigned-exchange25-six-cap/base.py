from math import comb
from fractions import Fraction as Fr
def model(m,t,e):
 x=2050-72*e;y=-44*m;z=54*m-72*t+4*m*m;L=742*m;N=126*m-56*m*m
 G=x*z-y*y
 if G<=0:return
 rad=Fr(220*m*m,9)-Fr(z*L*L-2*y*L*N+x*N*N,63*G)
 C=36*comb(m,2)+8*t
 if rad<C:return
 cols=[];names=[]
 def add(k,s,r,n):
    uq=k=='u';R=k in ('i','t');O=k=='o';v=m-r if uq else 1 if R else r-2*n
    au=4+2*s if uq else 2*s;beta=n*(r-n-1)if O else 0
    cols.append([int(k=='u'),int(k=='i'),int(k=='t'),int(O),uq*s,O*s,
        uq*r,O*r,s*s,r*(r-1)//2,au*r,O*n,v*r,v*v+4*beta,v*au+4*uq*v,beta])
    names.append((k,s,r,n))
 for s in range(6):
    for r in range(min(m,10-2*s)+1):add('u',s,r,0)
 add('i',4,0,0);add('t',4,2,0)
 for s in range(7):
    for r in range(15-2*s):
      for n in range(min(r//2,m-2*t)+1):
        if r-n>m or(s>=4 and r!=2*n)or(s==6 and r):continue
        add('o',s,r,n)
 b=[50,2*m-4*t,4*t,49-2*m,4*e,250-4*e-8*m,16*m,12*m-8*t,1150-18*e,
    2*comb(2*m,2)-4*t,200*m-16*m,2*(m-2*t),2*m*(8*m-4),44*m*m-C,400*m,(rad-C)//4]
 return names,cols,b


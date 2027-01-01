from itertools import product
from math import comb
from fractions import Fraction as Q
def types(m,s,H):
 G=50-s-m
 for e in (0,1):
  for g in range(G+1):
   for b in range(11-e-g):
    c=10-e-g-b
    if c<2:continue
    for h1,h2,h4 in product(*(range(min(c,H[n])+1)for n in (0,1,3))):
     h3=c-h1-h2-h4
     if not(0<=h3<=H[2]):continue
     if e and h4>1:continue
     ls=[1]*h1+[2]*h2+[3]*h3+[4]*h4
     if (sum(ls)+b)%3:continue
     a=(sum(ls)+b)//3
     if a>m or b>a:continue
     L=lambda t:comb(t,2)-max(0,t-5)
     if 3*a>L(c+b) or 3*a-2*b>L(c):continue
     x=[max(0,2*n+1-c,n-(a-b))for n in ls]
     if any(w>min(b,n)for w,n in zip(x,ls)):continue
     more=sorted(max(0,2*n+2-c-w)for n,w in zip(ls,x)if 2*n+2-c<=min(n,b))
     mA=2*max(0,c-5)
     if len(more)<mA or sum(x)+sum(more[:mA])>2*b:continue
     yield (e,g,a,b,c,(h1,h2,h3,h4))
def hs(m,s,P):
 for n1,n4 in product(range(s+1),repeat=2):
  n3=5*m-2*s+n1-2*n4;n2=s-n1-n3-n4
  if min(n2,n3)>=0 and n2+3*n3+6*n4==P:yield(n1,n2,n3,n4)

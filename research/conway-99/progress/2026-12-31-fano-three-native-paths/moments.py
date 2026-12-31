from model import *
from fractions import Fraction as Fr
def strong(j,ks,tr,F):
 labs,bs,S,nsig=model(j,ks,tr,F); ns=census(j,ks,tr)
 # Additional columns: local (t,w) populations within each occupancy cell, the four pair counts and one slack for each upper bound.
 C=[b for b,v in enumerate(ns)if v]
 orig=[(b,t,w)for b,v in stars(ns)for t in (0,min(7,F))for w in ((0,F-t)if not b else(0,))]
 ext=[(b,t,w)for b in C for t in range(8)for w in range(1 if b else F-t+1)]
 n0=len(orig);n1=len(ext);nsl=4
 for a in S:a.extend([0]*(n1+4+nsl))
 def row(name,r,x,y,z,g):
  a=list(x)+list(y)+list(z)+list(g)
  assert len(a)==n0+n1+4+nsl;labs.append(name);bs.append(r);S.append(a)
 for b in C:
  for k in range(3):
   def wb(Y):return [(i==b)*(1 if k==0 else t if k==1 else w)for i,t,w in Y]
   row(('marg',b,k),0,wb(orig),[-x for x in wb(ext)],[0]*4,[0]*nsl)
 pats=[(14*F,[2,4,8,8]),(0,[6,4,0,4]),(15*F,[6,4,0,10])]
 for k,(r,coeff)in enumerate(pats):
  row(('moment',k),r,[0]*n0,[t*t if k==0 else t*w if k==1 else w*w for b,t,w in ext],[-v for v in coeff],[0]*nsl)
 row(('pairs',),F*(F-1)//2,[0]*n0,[0]*n1,[1]*4,[0]*nsl)
 # Keep four zero rows for stable indexing. They are not constraints.
 for k in range(4):row(('bound',k),0,[0]*n0,[0]*n1,[0]*4,[int(l==k)for l in range(nsl)])
 return labs,bs,S,nsig

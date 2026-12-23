"""Exact integer upper projection for M51/Y24 from the physical first-moment identity.
No third-party packages. A retained integer pair is only necessary, not a graph."""
from math import isqrt
def up(N):
 z=isqrt(N)
 return z+(z*z<N)
sc=1000
def good(t,W,E):
 F=W-99;R=2*(F-261-3*t)-E;n450=5628-9*W-7*t
 if min(E,R,F-E,n450)<0 or E%2 or (W-t)%2:return False
 # m=twice the phase average, allowing half-integral averages.
 u=0
 for a,k,m,p in ((4,44,2*t,17),(3,35,6,6),(3,33,4-t,42),(2,32,8,3),(4,50,2*n450,4)):
  rad=(9*k-11*a*a-126)*m*m+252*m
  u+=p*up(rad*sc*sc)
 D=140+42*t+14*E
 lhs=6*sc*(42*(34*F-9*R)-84*D)
 if lhs>0 and lhs*lhs>D*u*u:return False
 return True
limits=[];tops=[]
for t in range(5):
 live=[(w,e)for w in range(99,627)for e in range(0,w-98,2) if good(t,w,e)]
 mx=max(w for w,e in live);opts=[e for w,e in live if w==mx]
 limits.append(mx);tops.append(opts)
 print(t,'MAX W',mx,'E at max',opts)
assert limits==[618,617,616,615,612]
print('VERIFIED whole-phase W upper bounds:',limits)

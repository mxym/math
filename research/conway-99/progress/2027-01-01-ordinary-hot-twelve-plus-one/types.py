# Necessary per-tip spectra at a twelve-tip star with two unpaired tips.
from itertools import product,combinations,combinations_with_replacement
from collections import Counter,defaultdict
from math import comb
import sys
def okhist(m,s,P):
 for n1,n2,n5 in product(range(s+1),range(s+1),range(2)):
  n4=5*m-3*s+2*n1+n2-2*n5;n3=s-n1-n2-n4-n5
  if min(n4,n3)>=0 and n2+3*n3+6*n4+10*n5==P:yield (n1,n2,n3,n4,n5)
def histT(m,s,hh,O,targets=None):
 G=61-s-m
 for e in range(2):
  for gap in range(G+1):
   for b in range(12-e-gap):
    c=11-e-gap-b
    if c<2:continue
    for h1,h2,h4,h5 in product(*(range(min(c,hh[i])+1)for i in [0,1,3,4])):
     h3=c-h1-h2-h4-h5;h=(h1,h2,h3,h4,h5)
     if not(0<=h3<=hh[2]) or e and h5:continue
     w=sum((i+1)*q for i,q in enumerate(h))+b
     if w%3:continue
     a=w//3
     if a<1 or a>m or b>a or (not e and a<m+O-35):continue
     if targets and not e and a not in targets:continue
     if O==22 and b<1+e:continue
     if 3*a>comb(c+b,2)-max(0,c+b-6) or 3*a-2*b>comb(c,2)-max(0,c-6):continue
     vals=sorted([i+1 for i,n in enumerate(h) for _ in range(n)])
     # At most 6 distinct mate classes in N of the anchored tip. If paired on 12 active, deleting mate loses its own complete pair; two singletons and 4 pairs remain giving six classes.
     kF=2*max(0,c-6)
     xx=[max(0,2*l+1-c) for l in vals]
     if any(x>l for x,l in zip(xx, vals)):continue
     # A full partner whose own mate is in F has one fewer possible full companion. Attach those flags optimistically to minimize charge.
     extra=sorted(max(0,2*l+2-c)-x for l,x in zip(vals,xx) if 2*l+2-c<=l)
     if len(extra)<kF or sum(xx)+sum(extra[:kF])>2*b:continue
     yield e,gap,a,b,c,h

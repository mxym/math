from itertools import product
from math import comb
from fractions import Fraction as Q
from pathlib import Path
import json,sys
P=Path(__file__).resolve().parent
def options(k):
 for v in (0,1): # mate of the working port is inactive/active
  for r in range(1,19):
   for u in range(r+1):
    for d in range(2,13):
     if d>3*r-u or 3*r-u>5*d or 3*r-2*u>comb(d,2)-max(0,d-6) or d+u>min(12,k-1-v): continue
     yield r,u,d,v; break # smaller d weakens the exact upper bound.
def row(k,j):return 168-(14-k)*(13-k)+2*(7-k+j)
def gen():
 import numpy as np
 from scipy.optimize import linprog
 prices={}
 for k in range(4,15):
  C=list(options(k));r,u,d,v=np.array(C).T
  for j in range(max(0,k-7),k//2+1):
   st=linprog(-r,A_eq=[r-2*u,1-v,v],b_eq=[0,k-2*j,2*j],A_ub=[d+r],b_ub=[row(k,j)],bounds=(0,None),method='highs')
   if not st.success:
    # If domain has no active columns of a required type, direct integer check.
    assert (k-2*j and not any(z[3]==0 for z in C))or (2*j and not any(z[3]==1 for z in C))
    prices[k,j]=None
   else:prices[k,j]=[str(Q(float(-w)).limit_denominator(10**6)) for w in [*st.ineqlin.marginals,*st.eqlin.marginals]]
 (P/'stars.json').write_text(json.dumps([[k,j,p] for (k,j),p in prices.items()],separators=(',',':')))
def run():
 A={(k,j):p for k,j,p in json.loads((P/'stars.json').read_text())}
 caps=[];allmax=[];nc=0
 for k in range(4,15):
  C=list(options(k));M=[]
  for j in range(max(0,k-7),k//2+1):
   p=A.pop((k,j));nc+=1
   if p is None:
    assert (k-2*j and not any(z[3]==0 for z in C)) or (2*j and not any(z[3]==1 for z in C));continue
   l,b,c0,c1=map(Q,p);assert l>=0
   for r,u,d,v in C:assert r<=l*(r+d)+b*(r-2*u)+c0*(1-v)+c1*v
   M.append((l*row(k,j)+c0*(k-2*j)+c1*2*j)/4)
  caps.append(int(max(M)));allmax.append(str(max(M)))
 assert not A and caps==[1,1,3,6,8,11,15,19,24,24,24]
 assert all(m<=2*k for k,m in enumerate(caps,4))
 print('PASS',nc,'active-mate-count domains, k=4..14 vertex upper floors',caps,'exact max bounds',allmax)
if __name__=='__main__':
 if 'find' in sys.argv:gen()
 run()

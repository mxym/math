from itertools import combinations,permutations,product
from functools import lru_cache
from fractions import Fraction
import json,sys
S=range(14)
L=tuple((s,t) for s,t in combinations(S,2) if s//2!=t//2)
def w(s,j): # numerator of star coefficient, denominator 8
 if j and s<2:s^=1
 return 3 if s in (0,2,4,6) else 1 if s in (1,3,5,7) else 0
def m(x,j):return -sum((3-j)*w(s,0)+j*w(s,1) for s in x)
def gs(x,j):return sum((3-j)*int(w(s,0)!=3)+j*int(w(s,1)!=3) for s in x) # negative link mass, i.e. -(sum three field values)
def legal(q,j):return all((j==0 or w(x,1)!=3) and (j==3 or w(x,0)!=3) for x in q)
def corr(q,r,e):return 2-sum(x//2==y//2 for x in q for y in r)-2*len(set(q)&set(r))-8*e
G=[]
for p in permutations((1,2,3)):
 for k in permutations((4,5,6)):
  for b in range(8):
   axes=(0,)+p+k
   G.append(tuple(2*axes[s//2]+(s%2^((b>>(s//2-4))&1 if s//2>=4 else 0)) for s in S))
@lru_cache(None)
def canon(q,r):return min((tuple(sorted(m[x] for x in q)),tuple(sorted(m[x] for x in r))) for m in G)
def radii(s,i):
 j=s-i
 return (2016+224*i*(3-i),2016+224*j*(3-j),-1152+224*s*(6-s))
def rootdata(q,r,i,j,a,b):return ((3,-a),(-b,3),(3-b,3-a)),((m(q,i),m(r,i)),(m(q,j),m(r,j)),(m(q,i)+m(q,j),m(r,i)+m(r,j)))
def cells(s):
 out=set();raw=0
 for i in (0,1):
  j=s-i
  for q in L:
   if not legal(q,i):continue
   for r in L:
    if q==r or not legal(r,j):continue
    for e,a,b in product(range(2),range(4),range(4)):
     h=corr(q,r,e);D,mu=rootdata(q,r,i,j,a,b);ok=True
     for (f,g),(c,d),B in zip(D,mu,radii(s,i)):
      u,v=8*f-c,8*g-d
      if 112*(10*(u*u+v*v)-h*u*v)>(400-h*h)*B:ok=False;break
     if ok:
      raw+=1
      qs,rs=canon(q,r)
      out.add((s,i,qs,rs,e,a,b))
 return raw,sorted(out)
def build(cell):
 s,i,q,r,e,a,b=cell;j=s-i
 D,mu=rootdata(q,r,i,j,a,b)
 K=[B-(8*f-c)**2-(8*g-d)**2 for (f,g),(c,d),B in zip(D,mu,radii(s,i))]
 target=[]
 for v in S:
  for h,qq,rr in ((i,3,-a),(j,-b,3)):
   target.append(-4*gs([v],h)+21-gs([v^1],h)+qq*(v in q)+rr*(v in r))
  target.extend([2-int(any(v//2==x//2 for x in q))-e*int(v in r),2-int(any(v//2==x//2 for x in r))-e*int(v in q)])
 target.append(2-e-len(set(q)&set(r)))
 for x,F,H in [(q,(3,-b),(-a,3)),(r,(-a,3),(3,-b))]:
  for z,h,n in zip(F,(i,j),H):target.append(4*z+18-gs(x,h)+e*n)
 def block(x):
  I,J=m(x,i),m(x,j)
  for l,k,u,v in product(range(2),range(2),range(4),range(4)):
   # column is separately normalized to one across the 64 choices for its x
   a1,a2=-8*u-I,-8*v-J
   A=tuple((4*h+offset,val) for h in x for offset,val in enumerate((u,v,l,k)) if val)+tuple((56+h,val) for h,val in enumerate((l*k,l*u,l*v,k*u,k*v)) if val)
   yield A,(a1*a1,a2*a2,(a1+a2)**2)
 return target,K,[list(block(x)) for x in L if x not in (q,r)]
def verify(cell,y,lam):
 # integer dual, arbitrary common denominator; all three lambdas nonnegative
 assert min(lam)>=0 and sum(lam)>0 and len(y)==61
 target,K,H=build(cell)
 gap=sum(a*b for a,b in zip(y,target))-sum(l*k for l,k in zip(lam,K))
 for Hx in H:
  gap+=min(sum(l*e for l,e in zip(lam,E))-sum(y[k]*v for k,v in A) for A,E in Hx)
 return gap

# Pass the separate certificate JSON as the first command line argument.
def check_all(rows):
 data={ (s,j):(ls,ys) for s,j,ls,ys in rows }
 count=0;gaps=[];reports=[]
 for s in (2,3):
  raw,sc=cells(s);reports.append((s,raw,len(sc)))
  for j,cc in enumerate(sc):
   lam,y=data[s,j];g=verify(cc,y,lam)
   assert g>0,(s,j,g)
   count+=1;gaps.append(g)
 assert count==len(rows)==len(data)
 return reports,min(gaps)
if __name__=='__main__':
 with open(sys.argv[1]) as f:print(check_all(json.load(f)))

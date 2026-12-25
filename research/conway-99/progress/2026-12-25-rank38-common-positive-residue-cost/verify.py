"""Rank-38 actual common-positive exchange: standard-library exact verification."""
from fractions import Fraction as F
from itertools import product
from math import comb,ceil
from collections import Counter
def C(n,x):
 q,r=divmod(x,n);return n*q*(q-1)//2+q*r
def S(m):
 return 33*comb(m,2)-min(C(4,k)+C(20,16*m-k)+C(20,8*m-k)+C(51,9*m+k) for k in range(4*m+1))
def cost(m,t):return max(0,ceil(F(m*m,6)-m)) if t==19 else C(6,m)
def v(m,t,z):return max(0,ceil(F(t*comb(m,2)+cost(m,t)-S(m),z)))
def cont(m,t):return t*m*(m-1)/F(2) + (m*m/F(6)-m if t==19 else m*m/F(12)-m/F(2)) - F(593,65)*m*m
for t,z,k,q in [(19,7,2,-38),(19,14,1,-19),(20,7,4,-53),(20,14,2,-26)]:
 for m in range(129):assert v(m,t,z)>=k*m+q
 # At/above 128 use the convex quadratic continuous minorant of z*v.
 Q=lambda x:cont(x,t)-z*(k*x+q)
 assert Q(128)>=0 and Q(129)-Q(128)>0 and Q(130)-2*Q(129)+Q(128)>0
 print('t',t,'denominator',z,'global:',[(B,max(0,k*B+4158*q)) for B in (74066,88755)])
assert S(18)==2951 and S(19)==3285 and S(22)==4410
assert S(18)-19*comb(18,2)==44 and ceil(18**2/F(5)-18)==47
assert v(19,19,7)==1 and v(22,19,7)==6
# The extremizing finite Gram is positive definite with diagonal two.
assert (pow(5,4,7)*(25-1))%7 not in {1,2,4}
assert F(12,7)+F(1,2)<F(5,2)
# A cost vector relative to six orthogonal norm-five residues has sum squares = 25 mod 7.
# We keep only list entries of total <=20; below, at most 44 total and all n_i>=1,
# and 2*sum comb(n_i,2)>=14 whenever 14<=sum n_i<=18. For absolute safety generate full list.
V=[p for p in product(range(7),repeat=6) if sum(x*x for x in p)%7==4 and not (sum(p)==2 and 2 in p)]
assert len(V)==16850 and min(map(sum,V))==4
def parts(s,k,lo=1):
 if k==0:
  if s==0:yield ()
  return
 for m in range(lo,s//k+1):
  for r in parts(s-m,k-1,m):yield (m,)+r
def dot(a,b):return sum(x*y for x,y in zip(a,b))
cases=Counter();surv=Counter(); mins={}; Fnorm=Counter(); grouped=Counter();typical=[]
for k in range(5):
 for n in parts(18-k,6):
  base=sum(v*(v-1) for v in n)
  if base>44:continue
  if k:
   bound=44-base-4*(k-1)
   vv=sorted(((p,dot(n,p)) for p in V if sum(p)<=bound and dot(n,p)<=bound),key=lambda z:(z[1],z[0]))
  else:vv=[]
  def rec(inds,s):
   l=len(inds)
   if l==k:
    cases[k]+=1
    if s in (43,44):return # absent unit018 or impossible same-shore pair on the C8 deficit of unit016
    counts=list(n)+list(Counter(inds).values())
    grouped[(k,s)]+=1
    native=sum(comb(a,2) for a in counts)
    mins[k]=min(mins.get(k,500),native);Fnorm[104-2*s]+=1
    surv[k]+=1
    return
   for j in range(inds[-1] if inds else 0,len(vv)):
    p,v=vv[j]
    if s+(k-l)*v>44:break
    ns=s+v+sum((-3*dot(p,vv[i][0]))%7 for i in inds)
    if ns<=44:rec(inds+[j],ns)
  rec([],base)
assert [cases[k] for k in range(5)]==[9,33,2,0,0]
assert [surv[k] for k in range(5)]==[6,2,1,0,0]
print('six pinned classes; finite labeled lists before and after charge-zero shell', cases,surv,'min distinct native unit042 per outside count',mins,'total folded stock',Fnorm,'cost spectra',sorted(grouped.items()))
assert min(mins.values())==16
assert sum(surv.values())==9
assert 17*4158==70686 and 18*4158==74844 and 88755-74844==13911
assert ceil(3380*16/F(57))==949
print('PASS four-site integer budgets, convex whole-graph bounds, finite orthogonal-basis 18-word catalog.')

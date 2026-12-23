from itertools import combinations
from collections import Counter
from fractions import Fraction as Q
sites=range(14)
pairs=[(a,b) for a,b in combinations(sites,2) if (a^1)!=b]
assert len(pairs)==84
def energies(A,B):
 delta=[int(i in A)-int(i in B) for i in sites]
 profiles=[int(i in A)+int(i in B) for i in sites]
 unrounded=45+Q(7,8)*sum(3*x*x+x*delta[i^1] for i,x in enumerate(delta))
 loss=0
 for a,b in pairs:
  pred=Q(-4+3*profiles[a]+profiles[a^1]+3*profiles[b]+profiles[b^1],8)
  loss+=(pred-round(pred))**2
 return unrounded,loss,unrounded-loss
post={}
for k in range(3):
 R=set(sum(([2*i,2*i+1] for i in range(k)),[])+[2*i for i in range(k,6-k)])
 As=[R-{a,b} for a,b in combinations(R,2) if (a^1)!=b and all((x^1) not in R-{a,b} for x in R-{a,b})]
 t=Counter((len(A&B),*energies(A,B))for A,B in combinations(As,2))
 assert len(As)==[15,8,4][k]
 assert max(e for c,x,y,e in t)==[50,Q(95,2),45][k]
 for A in As:
  assert energies(A,A)==(45,9,36)
 post[k]=max(e for c,x,y,e in t)
 print('k',k,'types',[(c,str(x),str(y),str(e),v) for (c,x,y,e),v in sorted(t.items())])
# Refine the demand's inverse price for fixed original 020 fields, classifying counts P,N of shared signed sites.
# All n2,n3,n4 are root counts in the literal common bipartite support H of degrees 2,3,4 respectively.
bounds=[0,0];valid=0
for P in range(1,11):
 for N in range(2,11):
  M=max(P,N);mmax=(0 if M>=7 else 1 if M>=5 else 3 if M==4 else 10-M)
  delta_low=P+N-2*mmax
  for n4 in range(P+1):
   for n3 in range(P-n4+1):
    for n2 in range(P-n4-n3+1):
     ds=[4]*n4+[3]*n3+[2]*n2
     if not ds or ds[0]>N or len(ds)>1 and ds[0]+ds[1]>N+2: continue
     if sum(ds)>4*N or sum(d*(d-1)//2 for d in ds)>N*(N-1):continue
     valid+=1
     score=n4*(N-4)+n3*max(0,min(4,9-N))+n2*int(N<=7)
     for i,cap in enumerate([13,6]):
      if delta_low<=cap:bounds[i]=max(bounds[i],score)
assert bounds==[25,16]
print('per signed original 020-pair receipts, all / if dot<=6',bounds)
assert 60*11844-99*(7*448+1680+840)==150696
assert 60*11696-99*(7*448+1680+840)==141816
assert (150696+24)//25==6028
print('PASS: 150696 rooted pairs, >=37674 distinct double-lift pairs, >=6028 distinct genuine signed 020 precursor pairs')

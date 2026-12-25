from itertools import permutations,combinations
from collections import Counter,defaultdict
R=[53,77,83,106,154,166,169,212]; A=[t<<8 for t in R]+[sum(((r>>i)&1)<<j for j,r in enumerate(R))for i in range(8)]
def bits(m):return [i for i in range(16)if m>>i&1]
def mm(v):return sum(1<<i for i in v)
def pm(m,z):return mm(z[i]for i in bits(m))
au=[]
for p in permutations(range(8)):
 rh=[pm(m,p)for m in R]
 if sorted(rh)==sorted(R):au.append(tuple(R.index(m)for m in rh)+tuple(8+j for j in p))
F=[]
for pp in combinations(range(8),3):
 P=mm(pp); Hc=[(A[j]&P).bit_count()for j in range(8,16)]
 for rr in combinations(range(8,16),2):
  Q=mm(rr)
  if any(Hc[j-8]<2 if j in rr else Hc[j-8]not in (1,2)for j in range(8,16)):continue
  F.append((P,Q))
orb=sorted({min((pm(p,z),pm(q,z))for z in au)for p,q in F})
def gl(p,q,p1,q1):
 R1=bits(p)+bits(q)
 ss=[z for v in permutations(bits(p1))for w in permutations(bits(q1)) if all(bool(A[x]>>y&1)==bool(A[a]>>b&1)for (x,y),(a,b) in zip(combinations(R1,2),combinations(v+w,2))) for z in [v+w]]
 return ss
if __name__=='__main__':
 d=Counter()
 shapes=[]
 for i,(p,q)in enumerate(orb):
  for j,(v,w)in enumerate(orb[i:],i):
   for s in gl(p,q,v,w):
    u=bits(p)+bits(q); pu=[x for x in au if pm(p,x)==p and pm(q,x)==q];pv=[x for x in au if pm(v,x)==v and pm(w,x)==w];origin=tuple(s)
    puniq={tuple(y[s[u.index(x[t])]]for t in u)for x in pu for y in pv}
    if min(puniq)!=origin:continue
    # any common majority pair has at most 2 common neighbors total across both 016.
    if any((A[u[x]]&A[u[y]]).bit_count()+(A[s[x]]&A[s[y]]).bit_count()!=2+(A[u[x]]&A[u[y]]&q).bit_count()for x,y in combinations(range(3),2)):continue
    if (A[u[3]]&A[u[4]]).bit_count()+(A[s[3]]&A[s[4]]).bit_count()>2+(A[u[3]]&A[u[4]]&p).bit_count():continue
    d[i,j]+=1;shapes.append((*u,*s))
 from pathlib import Path
 print(''.join(' '.join(map(str,s))+'\n'for s in shapes))

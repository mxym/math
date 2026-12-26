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
 P=mm(pp)
 for nn in combinations(range(8,16),3):
  Q=mm(nn);digits=sorted((A[j]&P).bit_count() for j in nn)
  if digits!=[2,2,3] or sorted((A[i]&Q).bit_count() for i in pp)!=[2,2,3]:continue
  if any((A[j]&P).bit_count()>2 for j in range(8,16) if j not in nn) or any((A[i]&Q).bit_count()>2 for i in range(8) if i not in pp):continue
  F.append((P,Q))
orb=sorted({min((pm(p,z),pm(q,z))for z in au)for p,q in F})
def gl(p,q,v,w):
 u=bits(p)+bits(q)
 for pp in permutations(bits(v)):
  for nn in permutations(bits(w)):
   s=pp+nn
   if all(bool(A[u[i]]>>u[j]&1)==bool(A[s[i]]>>s[j]&1) for i,j in combinations(range(6),2)):yield s
def ixsh():
 for ix,(p,q) in enumerate(orb):
  for v,w in orb[ix:]:
   pu=[z for z in au if pm(p,z)==p and pm(q,z)==q]
   pv=[z for z in au if pm(v,z)==v and pm(w,z)==w]
   u=bits(p)+bits(q)
   for s in gl(p,q,v,w):
    if min(tuple(y[s[u.index(x[t])]] for t in u) for x in pu for y in pv)!=s:continue
    if any((A[u[i]]&A[u[j]]).bit_count()+(A[s[i]]&A[s[j]]).bit_count()-(A[u[i]]&A[u[j]]&(p|q)).bit_count()>2-bool(A[u[i]]>>u[j]&1) for i,j in combinations(range(6),2)):continue
    yield (*u,*s)
def revgroup():
 T=[sum((R[i]>>j&1)<<i for i in range(8)) for j in range(8)]
 for p in permutations(range(8)):
  rh=[pm(m,p) for m in R]
  if sorted(rh)==sorted(T):
   return [tuple(8+T.index(m) for m in rh)+p]
 raise ValueError('transpose')
rau=revgroup()[0]
allau=au+[tuple(rau[v]for v in z)for z in au]
assert len(set(allau))==16 and all(all(pm(A[i],z)==A[z[i]] for i in range(16))for z in allau)
def autom(s):
 def placed(s,k):
  z={a:i for i,a in enumerate(s)};u=16 if k else 6
  for a in range(16):
   if a not in z:z[a]=u;u+=1
  return z
 P=[placed(s[:6],0),placed(s[6:],1)]
 out=set()
 for swap in (0,1):
  for g in allau:
   a={P[0][i]:P[swap][g[i]] for i in range(16)}
   if set(a[i] for i in range(6))!=set(range(6)):continue
   for h in allau:
    if (h[0]<8)!=(g[0]<8):continue
    b={P[1][i]:P[1^swap][h[i]] for i in range(16)}
    if any(a[i]!=b[i] for i in range(6)):continue
    a1={**a,**b};p=tuple(a1[i] for i in range(26))
    assert sorted(p)==list(range(26));out.add(p)
 return sorted(out)
if __name__=='__main__':
 for i,s in enumerate(ixsh()):print(i,*s,'automorphisms',len(autom(s)))

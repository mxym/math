from itertools import combinations
from collections import Counter
cores=((53,77,83,106,154,166,169,212),(85,90,102,105,141,147,170,180))
for W in cores:
 V=range(8)
 def M(i,j):return (W[j]>>i)&1
 def paths(t):
  def adj(i,j):return 2-(sum(M(i,k)*M(j,k)for k in V)if t==0 else (W[i]&W[j]).bit_count())
  out=[]
  for I in combinations(V,5):
   edges=[(i,j)for i,j in combinations(I,2)if adj(i,j)==1]
   deg=Counter(z for e in edges for z in e)
   if len(edges)!=4 or sorted(deg.values())!=[1,1,2,2,2]:continue
   internal=[i for i in I if deg[i]==2]
   rr=[(i,j)for i,j in combinations(internal,2)if not adj(i,j)]
   assert len(rr)==1
   out.append((I,rr[0]))
  return out
 A,B=paths(0),paths(1);surv=[]
 for U,I in A:
  for V0,J in B:
   if any(M(i,j)for i in I for j in J):continue
   if any(sum(M(i,j)for j in V0)!=2 for i in I):continue
   if any(sum(M(i,j)for i in U)!=2 for j in J):continue
   surv.append((U,I,V0,J))
 assert len(A)==len(B)==(8 if W==cores[0]else 6)and not surv
 print(len(A)*len(B),'path pairs; solutions',len(surv))


# A literal ten-array negative control, and its exact private station obstruction

Zhang, Yongxian

This is a negative control, not a Conway graph. Ten negative membership sets with the same two distinguished positives are given on the correct 97 remaining sites: the two fixed common negatives, two labeled 12-point private wings, and 71 far sites. The five internal mate pairs on each wing are (0,1),(2,3),...,(8,9); its last two positions have mates in the common-negative pair. Each field has independent four-zero sets per wing, 17 far negatives, in total 35 negatives. The listed physical Gram has 15 non-coeligible swap-20 pairs and 30 non-coeligible swap-18 pairs. The mod-seven Gram embeds in the prescribed six-space (rank 6 and square six-minor), and all three equilateral swap-20 triples have *empty* three-way far intersection. Thus the threshold for the conditional 125 constructor cannot be forced by these original incidence and word constraints alone.

The very same model fails an exact graph station test: at left private site 3, the left mate is site 2. Its required counts of neighbors in each field's negative set are 7−4 times its own indicator (one positive contact). After discounting its mate, exactly two possible newly negative incidences come from right-wing neighbors (it shares two common neighbors with q and has no common-root mate), and ten from the far zone. Weight the ten equations by (−1,1,1,1,1,1,0,1,0,1). The required weight is 39. The two best distinct right sites plus the ten best distinct far sites can provide only 36. Consequently no graph realizes this concrete array even without checking any other private station. This rejects only this array; it does not reject all 24 switched residue matrices or all families with the same member counts. Code below uses exact integer arithmetic.

```python
from itertools import combinations
from fractions import Fraction as F
X=[[3077,2089,616,553,106,170,417,281,2086,1546],[1424,2656,2566,401,1345,3216,1304,549,2596,2704]]
FX={0:1,2:5,4:2,5:1,8:5,12:1,21:2,24:2,35:1,36:1,37:1,40:2,48:1,55:1,66:2,96:2,100:1,130:1,145:2,160:3,196:1,203:1,208:1,216:1,259:1,260:1,266:1,276:1,289:1,296:1,304:1,325:1,328:1,384:2,393:1,416:1,512:2,515:1,516:1,528:3,578:2,580:1,653:1,658:1,705:1,769:1,784:1,832:2}
a=(0,60,202,774,322,642,276,548,88,168)
def masks(Q):
 return [sum((1-(w>>i&1))<<j for j,w in enumerate(Q))for i in range(12)]
U,V=map(masks,X)
sphere=lambda m:[m>>i&1 for i in range(10)]
Z=[m for m,n in FX.items()for _ in range(n)];assert len(Z)==71
assert all(y.bit_count()==4 and all(y>>(2*j)&3!=3 for j in range(5))for Q in X for y in Q)
pats=[1023]*2+U+V+Z
for i in range(10):
 assert sum((m>>i)&1 for m in pats)==35 and sum((m>>i)&1 for m in Z)==17
 for j in range(i):
  r=35-sum((m>>i)&(m>>j)&1 for m in pats);assert r==(20 if (a[i]>>j)&1 else 18)
tr=[(i,j,k)for i,j,k in combinations(range(10),3)if (a[i]>>j)&(a[i]>>k)&(a[j]>>k)&1];assert tr==[(1,2,3),(4,6,8),(5,7,9)]
assert all(not any(((m>>i)&(m>>j)&(m>>k)&1)for m in Z) for i,j,k in tr)
M=[[5 if i==j else (-1 if a[i]>>j&1 else 1)for j in range(10)]for i in range(10)]
def gauss(M):
 M=[[i%7 for i in row]for row in M];r=0;d=1
 for j in range(len(M[0])):
  p=next((p for p in range(r,len(M))if M[p][j]),None)
  if p is None:continue
  if p!=r:M[p],M[r]=M[r],M[p];d=-d
  v=M[r][j];d*=v
  for p in range(r+1,len(M)):
   c=M[p][j]*pow(v,-1,7)
   for k in range(j,len(M[0])):M[p][k]=(M[p][k]-c*M[r][k])%7
  r+=1
 return r,d%7
assert gauss(M)[0]==6 and gauss([[M[i][j]for j in (0,1,2,3,4,6)]for i in (0,1,2,3,4,6)])==(6,1)
# Site left-3 has forced left-2 mate. It needs 2 right- and 10 far-neighbors.
w=[-1,1,1,1,1,1,0,1,0,1];m=U[3];mate=U[2]
score=lambda b:sum(((b>>j)&1)*w[j]for j in range(10))
demand=sum(w[j]*(7-4*(m>>j&1)-(mate>>j&1))for j in range(10))
supply=sum(sorted(map(score,V),reverse=True)[:2])+sum(sorted(map(score,Z),reverse=True)[:10])
assert(demand,supply)==(39,36)
print('PASS native rank 6, 15 true r=20 patterns, 3 equilateral triples, all three far intersections empty; site left-3 demand 39 > possible supply 36.')

```
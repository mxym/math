"""Independent integer checks of a forbidden eleven-vertex local pattern.
No nonexistence, occurrence, or rank conclusion is inferred from this pattern alone.
"""
from itertools import combinations
N=11
upper=[[1,2,3,4],[2,5,6],[7,9,10],[5,7,8],[6,8,10],[6,8],[7],[9],[9,10],[],[]]
A=[set() for _ in range(N)]
for i,targets in enumerate(upper):
 for j in targets:
  assert i<j<N;A[i].add(j);A[j].add(i)
def ed(S):return sum(len(A[v]&S) for v in S)//2
S=set(range(9))
assert ed(S)==16 and A[9]&S=={2,7,8} and A[10]&S=={2,4,8}
assert all(len(A[i]&A[j])<=2-int(j in A[i])for i,j in combinations(range(N),2))
Ts=[set(j)for j in combinations(range(N),3)if ed(set(j))==3]
prisms=[(t,u)for t,u in combinations(Ts,2)if t.isdisjoint(u)and sum(len(A[x]&u)for x in t)==3]
assert not prisms
for n,mx in [(7,11),(8,13),(9,16)]:
 assert max(ed(set(t))for t in combinations(range(N),n))==mx
 print("maximum induced edges on",n,"vertices:",mx)
# Even the complete unassigned ninety-row contact multiset realizing all first-/second-order
# incidence budgets of S exists in the simple relaxation which allows both triple words.
from collections import Counter
rows=[A[j]&S for j in (9,10)]
q={(i,j):2-int(j in A[i])-len(A[i]&A[j]&S)for i,j in combinations(range(9),2)}
for (i,j),z in q.items():
 ct=z-sum(i in r and j in r for r in rows);assert ct>=0
 rows.extend([{i,j} for _ in range(ct)])
for i in range(9):
 ct=14-len(A[i]&S)-sum(i in r for r in rows);assert ct>=0;rows.extend([{i} for _ in range(ct)])
assert len(rows)<=90;rows.extend([set() for _ in range(90-len(rows))]);assert len(rows)==90
assert all(sum(i in r and j in r for r in rows)==z for (i,j),z in q.items())
assert all(len(A[i]&S)+sum(i in r for r in rows)==14 for i in S)
print("raw contact profile, rows of sizes 0,1,2,3:",[sum(len(r)==k for r in rows)for k in range(4)])
print("known common-neighbor upper bounds: all 55 passed; known prism pairs:",len(prisms))
def det(A):
 M=[r.copy() for r in A];sg=1;p=1
 for k in range(len(A)-1):
  i=next((h for h in range(k,len(A))if M[h][k]),None)
  if i is None:return 0
  if i!=k:M[i],M[k]=M[k],M[i];sg=-sg
  q=M[k][k]
  for i in range(k+1,len(A)):
   for j in range(k+1,len(A)):M[i][j]=(M[i][j]*q-M[i][k]*M[k][j])//p
  p=q
 return sg*M[-1][-1]

for diagonal,neighbor,constant in [(27,-9,1),(44,11,-2)]:
 G=[[diagonal*(i==j)+neighbor*(j in A[i])+constant for j in range(N)]for i in range(N)]
 minors=[det([row[:n] for row in G[:n]])for n in range(1,N+1)]
 assert min(minors)>0
 print("positive leading minors of projector form:",minors)
print("A true extension is ruled out by the two exterior triple contacts to S, not by failure of the previous local checks.")

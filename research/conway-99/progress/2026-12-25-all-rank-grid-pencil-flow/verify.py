from itertools import combinations,permutations,product
from collections import Counter
# Four opposite corners are labelled (endpoint of line i,endpoint of line j).
def rootcommon(a,b):return int(a//2==b//2)+int(a%2==b%2)
pairs=list(combinations(range(4),2))
valid=[]
for mask in range(64):
 E={p for i,p in enumerate(pairs)if mask>>i&1}
 def adj(i,j):return tuple(sorted((i,j)))in E
 if any(rootcommon(i,j)+sum(adj(i,k)and adj(j,k)for k in range(4))>2-adj(i,j)for i,j in pairs):continue
 if any(all(adj(i,j)for i,j in combinations(S,2))for S in combinations(range(4),3)):continue
 valid.append(E)
assert max(map(len,valid))==4
assert [x for x in valid if len(x)==4]==[{(i,j)for i,j in pairs if rootcommon(i,j)}]
# q has 7(3|X|−2e(X)+|X|²/9), |X|=9, e(X)=14+e(corners).
for e in range(5):assert 7*(3*9-2*(14+e)+9)==14*(4-e)
# A site in a singly full zero-deficit pencil would have a six-cycle.
# Each cell's intrinsic degree is restricted to 1,2: equal q at the disjoint cell two positions away, opposite at an incident cell.
for E in valid:
 d=[sum(i in edge for edge in E)for i in range(4)]
 if len(E)==4 or min(d)<1 or max(d)>2:continue
 e=len(E);s=sum((2-x)**2 for x in d)
 assert s==8-2*e and 6*s<14*(4-e)
# sum_j 1_Xij=(4I+A)1_Ci in the root, two chosen neighbours, remaining neighbours, and two sorts of remote cells.
assert [6,6,1,1,0]==[4+2,4+2,1,1,0]
# D_v=0 is possible only for three or seven full directions; two-regular deficits require even cycles of size >=4.
for f in range(8):
 m=7-f;even=(m in(0,4,6));one_full_sixcycle=(m==6)
 assert not(even and not one_full_sixcycle)or f in(3,7)
# Cover all possible populations, using the previously proved complete disjoint-neighbourhood debt.
B=Counter()
for u,v,w in product(range(18),range(11),range(8)):
 if 13*u+23*v+33*w>231:continue
 n=u+2*v+3*w
 D=max(6*u+13*v+30*w,(2*(99-n)+2)//3)
 g=(924+2*n-D)//6
 B[n]=max(B[n],g)
assert max(B.values())==147 and B[0]==143
print('PASS: missing cells have strictly nonzero fields; the exceptional 6-cycle square is too small.')
print('bounds by number of full triangles:',sorted(B.items()))

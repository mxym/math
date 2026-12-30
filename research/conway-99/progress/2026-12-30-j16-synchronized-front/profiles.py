
import itertools as it,collections
def forms(n):
 def mult(S,n):
  if n==1: yield [S];return
  for k in range(S+1):
   for u in mult(S-k,n-1): yield [k]+u
 GL=[]
 for a,b,c in it.permutations(range(1,8),3):
  if a^b==c:continue
  GL.append([0,a,b,a^b,c,c^a,c^b,c^a^b])
 for p in mult(n,8):
  def weight(t):return sum(v for j,v in enumerate(p)if (j&t).bit_count()%2)
  W=[weight(i)for i in range(1,8)]
  if min(W)<6 or 7 in W:continue
  if any(W[i-1]==W[j-1]==6 and W[(i^j)-1]<8 for i,j in it.combinations(range(1,8),2)):continue
  if any(tuple(p[i] for i in g)<tuple(p) for g in GL):continue
  yield p,W
if __name__=='__main__':
 import sys
 for n in map(int,sys.argv[1:]):
  a=list(forms(n));assert len(a)=={14:16,15:43}[n];assert n!=14 or (all(8 in W for p,W in a) and sum(W.count(6)>=2 for p,W in a)==14);print(n,len(a))
  for p,W in a:print(''.join(map(str,p)),sorted(W))


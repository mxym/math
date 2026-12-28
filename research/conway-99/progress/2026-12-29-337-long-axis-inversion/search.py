from itertools import combinations,product,permutations
def tri(a,b,c):
 s=tuple(sorted((a,b,c)))
 if 13 not in s:return s==(8,9,9)
 if s[1]==13:return s[0]==9
 return s[:2]!=(8,8)
def can(M):
 n=len(M);return min(tuple(M[x][y]for y in p for x in p[:p.index(y)])for p in permutations(range(n)))
def extend(M):
 n=len(M)
 for xs in product((7,8,9,13),repeat=n):
  if any(not tri(M[i][j],xs[i],xs[j]) for i,j in combinations(range(n),2)):continue
  if any(13 not in [M[i][j], M[j][k],M[i][k],xs[i],xs[j],xs[k]]for i,j,k in combinations(range(n),3)):continue
  yield [r+[x]for r,x in zip(M,xs)]+[list(xs)+[0]]
if __name__=='__main__':
 L=[[[0]]]
 for n in range(2,9):
  S={}
  for M in L:
   for M2 in extend(M):S[can(M2)]=M2
  print(n,len(S),list(S)[:3],flush=True);L=list(S.values())
  if not L:break

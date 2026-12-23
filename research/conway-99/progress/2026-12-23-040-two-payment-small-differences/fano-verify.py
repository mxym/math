from itertools import combinations, permutations, product
from collections import Counter
from functools import lru_cache
# complement of the Fano plane (Singer differences {0,1,3})
G=[[int((j-i)%7 not in (0,1,3)) for j in range(7)] for i in range(7)]
assert all(sum(row)==4 for row in G) and all(sum(G[i][k]*G[j][k] for k in range(7))==2 for i,j in combinations(range(7),2))
def maxmatching(X,Y,E):
 if not X:return 0
 x=X[0];R=X[1:]
 return max([maxmatching(R,Y,E)]+[1+maxmatching(R,[z for z in Y if y!=z],E) for y in Y if E[x][y]==0])
@lru_cache(None)
def get(M):
 m=len(M);D=[sum(row) for row in M];C=[sum(row) for row in zip(*M)]
 T=[[maxmatching([x for x in range(m) if M[x][j] and x!=i],[y for y in range(m) if M[i][y] and y!=j],M) for j in range(m)] for i in range(m)]
 @lru_cache(None)
 def flow(i,remain):
  if i==m:return 0 if not any(remain) else -1000
  def rec(j,tot,pay,v):
   if j==m:
    return pay+flow(i+1,tuple(v)) if tot==0 else -1000
   return max(rec(j+1,tot-n,pay+n*T[i][j],v+[remain[j]-n]) for n in range(min(tot,2-M[i][j],remain[j])+1))
  return rec(0,D[i],0,[])
 return flow(0,tuple(C))
def main():
 h=Counter();bounds={}; seen=0
 for P in combinations(range(7),3):
  for Q in combinations(range(7),3):
   red=lambda X,Y:tuple(tuple(G[i][j] for j in Y) for i in X)
   a=red(P,Q);b=red([i for i in range(7) if i not in P],[j for j in range(7) if j not in Q])
   n3=sum(map(sum,a)); ec=24-n3
   if not 21<=ec<=24:continue
   n4=sum(map(sum,b));assert n4==28-ec
   u,v=get(a),get(b)
   if min(u,v)<0:continue
   h[ec]+=1;seen+=1
   if u+v>bounds.get(ec,(-1,0,0))[0]:bounds[ec]=(u+v,u,v)
 assert seen==28 and h=={21:28} and bounds=={21:(15,3,12)}
 print('1225 total,',seen,'transport-compatible; common e=21; at most 3+12=15 rooted 28 receipts, at most 3x3=9 rooted 14 receipts. PASS')
main()

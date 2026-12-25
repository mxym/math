from itertools import combinations,product
def matrix(c):
 n=22; K=list(combinations(range(n),2));pairs={(i,j):2-(c[i]>>j&1)-(c[i]&c[j]).bit_count()for i,j in K}
 assert min(pairs.values())>=0
 cap=[sum(1<<v for v in range(n)if v!=i and not pairs[tuple(sorted((v,i)))])for i in range(n)]
 def collect(rr,k):return [sum(1<<i for i in pp) for pp in combinations(rr,k)if all(pairs[i,j]>0 for i,j in combinations(pp,2))]
 def cross(a,b):return a|b if all(not (cap[i]&b)for i in range(22)if a>>i&1)else None
 tm=[0]+[1<<i for i in range(18,22)]+[1<<(18+i)|1<<(18+(i+1)%4)for i in range(4)]
 col=[]
 for k in range(4):
  for P,M in product(collect(range(9),k),collect(range(9,18),k)):
   m=cross(P,M)
   if m is None:continue
   for t in tm:
    mm=cross(m,t)
    if mm is None or any((mm&cc).bit_count()>2-(mm>>i&1)for i,cc in enumerate(c)):continue
    col.append([0]+[1+i for i in range(n)if mm>>i&1]+[1+n+j for j,(u,v)in enumerate(K)if(mm>>u&mm>>v&1)])
 B=[99-n]+[14-cc.bit_count()for cc in c]+list(pairs.values());return B,col

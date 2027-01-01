from itertools import combinations,permutations,product
from collections import Counter
di=[tuple((c+s*i)%6 for i in range(6))for c in range(6)for s in (1,-1)]
def calc():
 done=set();all12=4095;profiles=Counter()
 for p in permutations(range(6)):
  if p in done:continue
  iv=tuple(p.index(i)for i in range(6))
  done|={tuple(g[q[f[i]]]for i in range(6))for q in(p,iv)for f,g in product(di,repeat=2)}
  N=[(1<<((i-1)%6))|(1<<((i+1)%6))|(1<<(6+p[i]))for i in range(6)]+[(1<<(6+(i-1)%6))|(1<<(6+(i+1)%6))|(1<<p.index(i))for i in range(6)]
  def ring(s):
   vs=[i for i in range(12)if s>>i&1]
   if any((N[i]&s).bit_count()!=2 for i in vs):return False
   v=s&-s
   for _ in range(6):
    for i in vs:
     if v>>i&1:v|=s&N[i]
   return v==s
  cuts=[s for s in range(1,4095,2)if s.bit_count()==6 and ring(s)and ring(4095^s)]
  col={}
  for z,w in product(combinations(range(6),2),combinations(range(6,12),2)):
   T=z+w;t=sum(1<<i for i in T)
   if any((N[i]&t).bit_count()>1 for i in T)or any((N[i]&t).bit_count()>2 for i in range(12))or any((N[i]&N[j]).bit_count()+(N[i]>>j&1)>1 for i,j in combinations(T,2)):continue
   col[t]=sum((N[i]&t).bit_count()for i in T)//2
  for c,d in combinations(sorted(col),2):
   e=4095^c^d
   if c&d or d>=e or e not in col:continue
   cs=(c,d,e)
   m=sum(all((s&t).bit_count()==2 for t in cs)for s in cuts)
   profiles[m,tuple(sorted(col[t]for t in cs))]+=1
 assert len(done)==720 and set(m for m,q in profiles)=={1,2,4}
 assert {(m,q):n for (m,q),n in profiles.items()if m>=3}=={(4,(1,1,1)):8}
 print('PASS: all 720 bridges in exact orbits; high colorings: 8 full representatives, each (1,1,1).')
if __name__=='__main__':calc()

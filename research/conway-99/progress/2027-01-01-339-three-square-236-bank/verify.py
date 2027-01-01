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
   if m>=3:check_shape(N,cs)
 assert len(done)==720 and set(m for m,q in profiles)=={1,2,4}
 assert {(m,q):n for (m,q),n in profiles.items()if m>=3}=={(4,(1,1,1)):8}
 print('PASS: all 720 bridges in exact orbits; high colorings: 8 full representatives, each (1,1,1).')
def check_shape(nb,cols):
 N=[{j for j in range(12)if t>>j&1}for t in nb]
 color=[next(i for i,c in enumerate(cols)if c>>v&1)for v in range(12)]
 squares=[set(E)for E in combinations(range(12),4) if all(len(N[v]&set(E))==2 for v in E)]
 assert len(squares)==3 and len(set.union(*squares))==12
 colors=set()
 for E in squares:
  pair=[v for v in E if sum(color[x]==color[v]for x in E)==2]
  a,b=sorted(pair);colors.add(color[a])
  assert b in N[a] and color[a]==color[b]
  c,=(N[b]&E)-{a};d,=(N[a]&E)-{b};assert c in N[d]
  v=[a,b,c,d];y=[next(iter(N[x]-E))for x in v];Y=set(y)
  assert len(Y)==4 and not any(N[x]&Y for x in Y)
  assert color[y[2]]==color[y[3]]==color[a]
  rem=set(range(12))-E-Y
  assert sorted(tuple(sorted(N[x]&Y))for x in rem)==sorted([tuple(sorted((y[0],y[2])))]*2+[tuple(sorted((y[1],y[3])))]*2)
 assert colors=={0,1,2}

def exclude_four():
 E=list(combinations(range(7),2))
 def bit(a,b):return 1<<E.index(tuple(sorted((a,b))))
 def em(c):return sum(bit(*x)for x in combinations(c,2))
 def template(p):
  a,b,c,d,e,f,g=p
  # corner negative wedges; two full zero-pairs; 1 extra zero-pair.
  n=bit(a,g)|bit(b,e)|em((c,e,f))|em((d,f,g))
  h=bit(a,c)|bit(b,d);s=bit(c,d)
  assert n.bit_count()==8 and not (n&h or n&s or h&s)
  return n,h,s
 rows=sorted({template(p)for p in permutations(range(7))})
 n,h,s=template(tuple(range(7))); levels=[0]*4
 def rec(depth,start,used,dual,hard,soft):
  levels[depth-1]+=1
  if depth==4:return
  for i in range(start,len(rows)):
   u,v,w=rows[i]
   if u&(dual|hard) or v&used or w&dual or u&used&(soft|w):continue
   rec(depth+1,i,used|u,dual|(u&used),hard|v,soft|w)
 rec(1,0,n,0,h,s)
 print('positive-pair tables',len(rows),'depths',levels)
 assert levels[-1]==0
if __name__=='__main__':calc();exclude_four()


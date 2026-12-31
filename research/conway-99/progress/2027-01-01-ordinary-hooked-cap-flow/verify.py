from itertools import combinations,permutations
from collections import Counter
rows=(43,86,89,101,149,172,178,202)
V=range(16)
A=[sum(((rows[q]>>x)&1)<<(8+q)for q in range(8))for x in range(8)]+list(rows)
def ids(m):return [i for i in V if m>>i&1]
def edge(x,y):return A[x]>>y&1
weak=[[p for p in combinations(range(a,a+8),2)if (A[p[0]]&A[p[1]]).bit_count()==1]for a in (0,8)]
assert len(weak[0])==len(weak[1])==8
for x in V:
 n=A[x];away=sum(1<<i for i in V if i//8!=x//8 and not edge(x,i));W=[p for p in weak[1-x//8]if all(away>>t&1 for t in p)]
 assert n.bit_count()==away.bit_count()==4 and len(W)==1
def deck(u,v):
 h=sum(1<<i for i in u+v)
 return h if all((A[t]&h).bit_count()<=2-int(h>>t&1)for t in V)else 0
M=[[deck(a,b)for b in weak[1]]for a in weak[0]]
q2={};q3={}
for x in V:
 priv=next(p for p in weak[1-x//8]if all(edge(x,t)for t in p))
 for i in range(8):
  for j in range(8):
   H=M[i][j]
   if not H or not H>>x&1:continue
   mate=ids(A[x]&H);assert len(mate)<=1
   q2[x,H]=('O'if not mate else 'P'if mate[0]in priv else 'S')
counts=Counter();detail=Counter();box=Counter();raw=0
for pp in permutations(range(8)):
 T=[M[i][j]for i,j in enumerate(pp)]
 if not all(T):continue
 # Pairwise codegrees of core vertices after adding the eight genuine height-two stations.
 hit=[sum(((w>>i)&1)<<b for b,w in enumerate(T))for i in V]
 if any((hit[i]&hit[j]).bit_count()+(A[i]&A[j]).bit_count()>2-edge(i,j)for i,j in combinations(V,2)):continue
 if any((u&v).bit_count()>2 for u,v in combinations(T,2)):continue
 raw+=1
 neigh=[{j for j in range(8)if i!=j and (T[i]&T[j]).bit_count()==2}for i in range(8)]
 left=set(range(8))
 while left:
  ends={i for i in left if len(neigh[i]&left)<=1}
  if not ends:break
  left-=ends
 if left:continue
 loc=Counter()
 for x in V:
  ts=[w for w in T if w>>x&1];assert len(ts)==2
  typ=''.join(sorted(q2[x,w]for w in ts));assert typ!='OO';loc[typ]+=1;detail[typ]+=1
 o=sum(n for r,n in loc.items()if 'O'in r);counts[o]+=1
 b=sum(r.count('P')*n for r,n in loc.items());s=sum(r.count('S')*n for r,n in loc.items())
 box[o,b,s,loc['PP'],loc['SS']]+=1
assert raw==1820
print('blank distribution',sorted(counts.items()),'site types',sorted(detail.items()))
print('PP-max',max(u for o,p,s,u,v in box),'SS-min',min(v for o,p,s,u,v in box),'P range',[min(p for o,p,s,u,v in box),max(p for o,p,s,u,v in box)],'S range',[min(s for o,p,s,u,v in box),max(s for o,p,s,u,v in box)])
print('by blank:',[(o,min((p,s,u,v)for d,p,s,u,v in box if d==o), min(s for d,p,s,u,v in box if d==o), max(s for d,p,s,u,v in box if d==o))for o in sorted(counts)])
print('PASS',raw,sum(counts.values()),'after full-palette conflict forest')
assert dict(sorted(counts.items()))==dict(zip(range(0,16,2),(50,184,336,344,486,248,136,32)))
assert min(s for o,b,s,u,v in box)==6 and max(b for o,b,s,u,v in box)==14
assert max(u for o,b,s,u,v in box)==4
assert all(not(b%2 or s%2)for o,b,s,u,v in box)
assert [min(s for z,b,s,u,v in box if z==o)for o in range(0,16,2)]==[24,16,16,12,12,8,6,8]

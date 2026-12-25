from itertools import permutations,product,combinations
P=list(permutations(range(4))); base=(1,2,3,0);Id=P[0]
def cycle(p):return p[0]!=0 and p[p[0]]!=0 and p[p[p[0]]]!=0
def mask(it):return sum(1<<i for i in it)
def mat(S,p,q):
 A=[0]*24
 def edge(i,j):A[i]|=1<<j;A[j]|=1<<i
 for f,pi in enumerate((Id,base,S)):
  for i,j in product(range(4),repeat=2):
   if pi[i]!=j:edge(8*f+i,8*f+4+j)
 for i in range(8):edge(i,8+i);edge(i,16+i)
 for j in range(4):edge(8+j,16+p[j]);edge(12+j,20+q[j])
 return tuple(A)
def boards():
 # fixed normalization; quotient by exact S3 x sign x S4 labels.
 seen={};raw=0
 for s,p,q in product(P,repeat=3):
  if not cycle(s):continue
  v=[0]*4
  for j in range(4):v[p[j]]=s.index(q[base[j]])
  if not cycle(v):continue
  A=mat(s,p,q)
  if any((A[i]&A[j]).bit_count()+((A[i]>>j)&1)>2 for i,j in combinations(range(24),2)):continue
  raw+=1
  if (s,p,q) in seen:continue
  # Relabel using any cube first and internal sign first, normalize cube-to-other perfect matchings
  equiv=set()
  for f,g,h in permutations(range(3)):
   for side in (0,1):
    for order in P:
     pos=[f*8+4*side+i for i in order];neg=[next(x for x in range(8*f+4*(1-side),8*f+4*(1-side)+4)if not(A[a]>>x)&1)for a in pos]
     ls=pos+neg
     for j in (g,h):
      ls+= [next(8*j+i for i in range(8)if (A[a]>>(8*j+i))&1)for a in pos+neg]
     def miss(j):return tuple(next(k for k in range(4)if not(A[ls[j+i]]>>ls[j+4+k])&1)for i in range(4))
     if miss(8)!=base:continue
     def link(o):return tuple(next(k for k in range(4)if(A[ls[8+o+i]]>>ls[16+o+k])&1)for i in range(4))
     equiv.add((miss(16),link(0),link(4)))
  assert (s,p,q)in equiv; key=min(equiv);seen.update({t:key for t in equiv})
 assert len(seen)==raw
 return [mat(*k)for k in sorted(set(seen.values()))]
if __name__=='__main__':print('genuine necessary triple cube boards',len(boards()))

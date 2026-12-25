from itertools import combinations,permutations,product
from collections import Counter
M=(53,77,83,106,154,166,169,212)
def tr(M,n):return tuple(sum(1<<i for i,m in enumerate(M)if m>>j&1)for j in range(n))
def bits(m):return tuple(i for i in range(m.bit_length())if m>>i&1)
def cnt(M,p,q):return sorted((q&M[i]).bit_count()for i in bits(p))
def rows(M):
 T=tr(M,8);S=[sum(1<<i for i in C)for C in combinations(range(8),3)]
 K=[(p,q)for p in S for q in S if cnt(M,p,q)==cnt(T,q,p)==[2,2,3]]
 for p,q in K:
  for r,s in K:
   if p&r or q&s:continue
   a=[255^p^r,p,r];b=[255^q^s,q,s]
   if any(max(cnt(M,a[j],b[k]))>1 or max(cnt(T,b[j],a[k]))>1 for j in range(3)for k in range(3)if j!=k):continue
   aa=[];bb=[]
   for j in range(3):
    if j==0:
     assert cnt(M,a[j],b[j])==[2,2]
     aa.append(list(permutations(bits(a[j]))));bb.append(list(permutations(bits(b[j]))))
    else:
     aa.append([(i,)+u for i in bits(a[j])if (M[i]&b[j]).bit_count()==3 for u in permutations(bits(a[j]^(1<<i)))]);bb.append([(i,)+u for i in bits(b[j])if (T[i]&a[j]).bit_count()==3 for u in permutations(bits(b[j]^(1<<i)))])
   for a0,a1,a2 in product(*aa):
    for b0,b1,b2 in product(*bb):
     if any(M[ai[i]]>>bi[i]&1 for ai,bi in [(a1,b1),(a2,b2)]for i in (1,2)):continue
     yield tuple(sum(1<<j for j,b in enumerate(b0+b1+b2)if M[a]>>b&1)for a in a0+a1+a2)
def orbit(M):
 for p,q,s,t in product([False,True],repeat=4):
  def o(d):return ((1,0)if d else (0,1))+((2,4,3)if s else (2,3,4))+((5,7,6)if t else (5,6,7))
  yield tuple(sum(1<<j for j,v in enumerate(o(q))if M[i]>>v&1)for i in o(p))
def lines():
 A=sorted(set(rows(M))|set(rows(tr(M,8))));base=sorted({min(orbit(a))for a in A});return A,base

if __name__=='__main__':
 full,base=lines()
 assert len(full)==32 and len(base)==2
 for tag,matrices in [(0,base),(1,full)]:
  for matrix in matrices:print(tag,*matrix)

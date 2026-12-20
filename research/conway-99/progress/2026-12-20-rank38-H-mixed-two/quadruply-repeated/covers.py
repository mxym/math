"""Four equal-image outer foursets, all foreground sites free. Enumerate the induced 4-cover of K4 and legal transversal blocks."""
from itertools import permutations,combinations,product
from collections import Counter
P=list(permutations(range(4)));pi={p:i for i,p in enumerate(P)}
ID=(0,1,2,3); iid=pi[ID]
def inv(f):return tuple(f.index(j)for j in range(4))
def mul(f,g):return tuple(f[g[j]]for j in range(4))
def arcs(elt):
 M=[[None]*4 for _ in range(4)]
 for i in range(4):M[i][i]=ID;M[i][0]=M[0][i]=ID
 for ij,k in zip(((1,2),(1,3),(2,3)),elt):
  i,j=ij;M[i][j]=P[k];M[j][i]=inv(P[k])
 return M
def variants(elt):
 M=arcs(elt)
 for q in P:
  for t in P:
   s=[mul(M[q[0]][q[i]],t) for i in range(4)]
   yield tuple(pi[mul(inv(s[j]),mul(M[q[i]][q[j]],s[i]))]for i,j in ((1,2),(1,3),(2,3)))
def data(elt):
 M=arcs(elt);A=[sum(1<<(4*j+M[i][j][s])for j in range(4)if j!=i)for i in range(4)for s in range(4)]
 pairs=list(combinations(range(16),2));ids={p:n for n,p in enumerate(pairs)};gap=[2-((A[i]>>j)&1)-(A[i]&A[j]).bit_count()for i,j in pairs]
 if min(gap)<0:return
 # only distinct-group pairs can occur together in a transversal. All residual needs of such a pair must be supplied by transversals.
 sites=[n for n,(i,j) in enumerate(pairs)if i//4!=j//4];pidx={n:i for i,n in enumerate(sites)};need=[gap[n]for n in sites]
 words=[];sat=[]
 for tup in product(range(4),repeat=4):
  v=tuple(4*j+tup[j]for j in range(4));m=sum(1<<i for i in v)
  q=tuple(pidx[ids[i,j]]for i,j in combinations(v,2))
  if not all(need[j]>0 for j in q):continue
  if any((A[i]&m).bit_count()>2-((m>>i)&1) for i in range(16)):continue
  words.append(m);sat.append(q)
 return A,need,words,sat
def main():
 seen=set();out=[]
 for e in product(range(24),repeat=3):
  if e in seen:continue
  orb=set(variants(e));seen.update(orb);assert e==min(orb)
  d=data(e)
  if not d:continue
  A,need,words,sat=d
  pairs=[[i for i,r in enumerate(sat) if j in r]for j in range(96)]
  maskrem=sum(max(0,n-len(x))for n,x in zip(need,pairs))
  out.append((e,len(orb),len(words),maskrem,A,need,words,sat))
 print('labelled covers',len(seen),'locally legal orbits',len(out),sum(x[1]for x in out),'with simple domain',sum(not x[3]for x in out))
 with open('fourfree.dat','w')as f:
  for e,sz,n,bad,A,need,words,sat in out:
   if bad:continue
   print(*e,sz,n,file=f);print(*A,file=f);print(*need,file=f)
   for m,row in zip(words,sat):print(m,*row,file=f)
if __name__=='__main__':main()

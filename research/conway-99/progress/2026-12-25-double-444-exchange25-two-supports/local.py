from itertools import combinations,permutations,product
def ls(x):return [i for i in range(16)if x>>i&1]
def local():
 base=[53,77,83,106,154,166,169,212];tr=[sum((base[i]>>j&1)<<i for i in range(8))for j in range(8)];types=set();raw=0
 for b,bt in [(base,tr),(tr,base)]:
  A=[m<<8 for m in b]+bt
  for P in combinations(range(8),2):
   a,z=P; hp=ls(A[a]&A[z]);R=ls((255<<8)&~(A[a]|A[z]))
   if len(hp)!=2:continue
   hr=ls(A[R[0]]&A[R[1]])
   plus=[i for i in range(8,16)if i not in R+hp];minus=[i for i in range(8)if i not in list(P)+hr]
   ds=[i for i in plus if not any(A[i]>>h&1 for h in hr)];dt=[i for i in minus if not any(A[i]>>h&1 for h in hp)]
   for f1,f2 in permutations(ds,2):
    for m1,m2 in permutations(dt,2):
     if not(A[f1]>>m1&1 and A[f2]>>m2&1):continue
     group=[P,R,hp,hr,[i for i in plus if i not in(f1,f2)],[i for i in minus if i not in(m1,m2)]]
     variants=[]
     for gr in product(*[list(permutations(g))for g in group]):
      p=sum(gr,())+(f1,m1,f2,m2);variants.append(tuple(sum((A[x]>>y&1)<<j for j,y in enumerate(p))for x in p))
     types.add(min(variants));raw+=1
 return sorted(types),raw
if __name__=='__main__':
 L,r=local();print(len(L));print('\n'.join(' '.join(map(str,v))for v in L))
 import sys;print('raw/local shapes',r,len(L),file=sys.stderr)

from itertools import combinations,product,permutations
def inv(a):
 n=len(a);a=[list(r)+[int(i==j)for j in range(n)]for i,r in enumerate(a)];det=1
 for i in range(n):
  j=next((j for j in range(i,n)if a[j][i]%7),None)
  if j is None:return None,0
  if j!=i:det=-det;a[i],a[j]=a[j],a[i]
  x=a[i][i]%7;det=det*x%7;a[i]=[z*pow(x,-1,7)%7 for z in a[i]]
  for j in range(n):
   if i!=j:
    x=a[j][i]%7;a[j]=[(w-x*z)%7 for w,z in zip(a[j],a[i])]
 return [r[n:]for r in a],det
def dot(a,b):return sum(v*w for v,w in zip(a,b))
def edge():
 ranks=[];six=[]
 for r in range(1,6):
  top=0;E=list(product((3,5),repeat=r));ps=list(combinations(range(r),2))
  for ss in product((3,5),repeat=len(ps)):
   M=[[4*int(i==j)for i in range(r)]for j in range(r)]
   for (i,j),x in zip(ps,ss):M[i][j]=M[j][i]=x
   B,d=inv(M)
   if not d or (r==5 and d not in (1,2,4)):continue
   C=[]
   for x in E:
    w=[dot(a,x)%7 for a in B]
    if dot(x,w)%7==4:C.append((x,w))
   def cl(ix,ls):
    nonlocal top
    top=max(top,r+len(ix))
    if r+len(ix)==6:
     nb=ss.count(5)+sum(C[i][0].count(5)for i in ix)+sum(dot(C[i][0],C[j][1])%7==5 for i,j in combinations(ix,2));six.append(nb)
    for h,i in enumerate(ls):cl(ix+[i],[j for j in ls[h+1:]if dot(C[i][0],C[j][1])%7 in(3,5)])
   cl([],list(range(len(C))))
  ranks.append(top)
 assert ranks==[2,3,4,6,6] and min(six)==3 and max(six)==10
 return ranks
def private():
 types=set()
 for n in range(1,4):
  m=7-n
  from itertools import combinations_with_replacement
  for a in combinations_with_replacement(range(1<<m),n):
   if sum(w.bit_count()for w in a)<8:continue
   if any((x&y).bit_count()>2 for x,y in combinations(a,2)):continue
   if any(sum((w>>i)&(w>>j)&1 for w in a)>2 for i,j in combinations(range(m),2)):continue
   typ=min(tuple(sorted(sum(((w>>j)&1)<<i for i,j in enumerate(p))for w in a))for p in permutations(range(m)));types.add((n,typ))
 expected={(3,t)for t in ((3,5,15),(3,7,13),(3,12,15),(3,13,14),(7,11,13))}
 assert types==expected
 for _,a in types:assert any((u&v).bit_count()==2 for u,v in combinations(a,2))
 return sorted(types)
if __name__=='__main__':print('PASS coherent edge sizes by rank',edge(),'private graphs',private())

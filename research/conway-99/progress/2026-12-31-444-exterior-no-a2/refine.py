import itertools as I
def refine(c,ops,N,at,plus=None):
 nt=len(c);fixed=set(at);free=[i for i in range(nt)if i not in fixed]
 af=[j for j in range(nt)if j in fixed]
 ga={i:[j for j,b in enumerate(at)if b==i] for i in af}
 assert all(len(ga[i])==c[i]for i in af)
 n=len(free)+15;idx={i:j for j,i in enumerate(free)};T=[c[i]for i in free]+[1]*15
 cap=[[2-(N[i]>>j&1)-(N[i]&N[j]).bit_count()for j in range(15)]for i in range(15)]
 subsets={}
 for x in free:
  pattern=set(tuple(v[i]for i in af)for v in ops[x])
  for pat in pattern:
   if pat in subsets:continue
   arr=[]
   for blocks in I.product(*[list(I.combinations(ga[i],d))for i,d in zip(af,pat)]):
    s=sum(1<<j for block in blocks for j in block)
    if any((s&m).bit_count()>2-(s>>i&1)for i,m in enumerate(N)):continue
    if any(cap[i][j]<=0 for i,j in I.combinations([j for j in range(15)if s>>j&1],2)):continue
    arr.append(tuple(s>>i&1 for i in range(15)))
   subsets[pat]=arr
 D=[[]for _ in T];nfree=len(free)
 for x in range(nt):
  for v in ops[x]:
   fr=tuple(v[i]for i in free);pat=tuple(v[i]for i in af)
   if x in fixed:
    for z in ga[x]:
     s=N[z];br=tuple(s>>i&1 for i in range(15))
     if all(sum(br[j]for j in ga[i])==v[i]for i in af):D[nfree+z].append(fr+br)
   else:
    for br in subsets[pat]:D[idx[x]].append(fr+br)
 return T,D

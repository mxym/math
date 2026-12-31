import itertools as it,sys
from collections import Counter
out=set(); C=Counter()
for line in open(sys.argv[1]):
 v=list(map(int,line.split()));k=max(v).bit_length()
 def dfs(ls,ms):
  if not ls:
   C['matched']+=1
   hit={(i,j)for a,b in ms for u,w in ((a,b),(b,a))for i in range(k)if u>>i&1 for j in range(k)if w>>j&1}
   for i,j in it.combinations(range(k),2):
    if sum(((z>>i)&(z>>j)&1)for z in v)==1 and (i,j)not in hit:return
   C['ok']+=1
   q=tuple(sorted(min(a,b)*256+max(a,b)for a,b in ms))
   if q not in out:out.add(q);print(*q)
   return
  a=ls[0];last=-1
  for i,b in enumerate(ls[1:],1):
   if a&b or b==last:continue
   last=b;dfs(ls[1:i]+ls[i+1:],ms+[(a,b)])
 dfs(sorted(v),[])
print(C,len(out),file=sys.stderr)

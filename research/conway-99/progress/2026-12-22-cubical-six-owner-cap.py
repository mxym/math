from itertools import combinations
from collections import Counter
for maxa in [8,10,12]:
 best=0;ex=None;cl=[]
 for z in range(1<<16):
  a=z.bit_count()
  if not 8<=a<=maxa:continue
  rows=[z>>(4*i)&15 for i in range(4)];cols=[sum((x>>j&1)<<i for i,x in enumerate(rows))for j in range(4)]
  if min(x.bit_count()for x in rows+cols)<2 or any((x&y).bit_count()>2 for vv in (rows,cols)for x,y in combinations(vv,2)):continue
  n=0
  for D in combinations(range(4),2):
   if 0 not in D:continue
   d=sum(1<<i for i in D)
   for R in combinations(range(4),2):
    r=sum(1<<j for j in R)
    if all(x&(r if i in D else 15-r)for i,x in enumerate(rows))and all(x&(d if j in R else 15-d)for j,x in enumerate(cols)):n+=1
  if n>best:best=n;ex=rows
 assert best=={8:9,10:11,12:18}[maxa];print(maxa,best,ex)

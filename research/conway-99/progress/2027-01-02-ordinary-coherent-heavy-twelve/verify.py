"""Zhang, Yongxian. Exact census of the 20 physical squares of an ordinary 016."""
from itertools import combinations
from collections import Counter
D=[53,77,83,106,154,166,169,212]
sq=[]
for i,j in combinations(range(8),2):
 n=D[i]&D[j];assert n.bit_count()in (1,2)
 if n.bit_count()==2:sq.append((1<<i)|(1<<j)|(n<<8))
assert len(sq)==20 and len(set(sq))==20
edge=[(1<<i)|(1<<j)for i,j in combinations(range(20),2)if (sq[i]&sq[j]).bit_count()==1]
assert len(edge)==32
split=Counter()
for v in range(1<<16):
 a=sum(not bool(s&~v)for s in sq);b=sum(not bool(s&v)for s in sq)
 if a and b:split[a,b]+=1
assert max(a+b for a,b in split)==12 and [(a,b,n)for(a,b),n in split.items()if a+b==12]==[(6,6,2)]
for t,total,most,wanted,remain in [(13,77520,18,24,0),(12,125970,17,16,915)]:
 hist=Counter()
 for ids in combinations(range(20),t):
  S=sum(1<<i for i in ids);hist[sum((x&S)==x for x in edge)]+=1
 assert sum(hist.values())==total and max(hist)==most and sum(n for j,n in hist.items()if j>=wanted)==remain
 print(t,'subsets',total,'most single intersections',most,'required',wanted,'remaining',remain,sorted((j,n)for j,n in hist.items()if j>=wanted))
print('PASS: at most twelve heavy neighbors in any coherent ordinary family. Mixed equality must be six plus six in the single unordered bipartition.')

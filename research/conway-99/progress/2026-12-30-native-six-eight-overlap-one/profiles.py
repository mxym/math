from itertools import permutations,combinations
# Enumerate three-dimensional binary relation spaces via multiplicities of their eight column classes.
def multin(n,k):
 if k==1:yield (n,);return
 for t in range(n+1):
  for q in multin(n-t,k-1):yield (t,)+q
G=[(0,a,b,a^b,c,c^a,c^b,c^a^b)for a,b,c in permutations(range(1,8),3)if a^b!=c]
nav=0;miss=[]
for p in multin(16,8):
 v=[j for j,t in enumerate(p) for i in range(t)]
 W=[sum(1<<i for i,j in enumerate(v)if (x&j).bit_count()%2)for x in range(1,8)]
 ws=[u.bit_count()for u in W]
 if min(ws)<6 or 7 in ws or 9 in ws:continue
 six=[u for u in W if u.bit_count()==6];eight=[u for u in W if u.bit_count()==8]
 if any((u&v).bit_count()>2 for u,v in combinations(six,2)):continue
 if any(tuple(p[j]for j in g)<p for g in G):continue
 nav+=1
 if any((u&v).bit_count()==1 for u in six for v in eight):miss.append(p)
assert nav==72 and len(miss)==15
print('necessary length-16 profiles before and hit by singleton-overlap',nav,len(miss))


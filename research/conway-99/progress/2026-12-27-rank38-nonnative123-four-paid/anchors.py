from itertools import product,combinations,permutations
from collections import Counter
def can(G):
 return min(''.join('c' if G[p[i]][p[j]]==2 else 'a' for i in range(5) for j in range(i)) for p in permutations(range(5)))
words=['aaaaacacaa','aaaacccaca','aaccaacccc','aaccccccca']
def read(w):
 G=[[0]*5 for i in range(5)];ptr=0
 for i in range(5):
  for j in range(i):G[i][j]=G[j][i]=1+(w[ptr]=='c');ptr+=1
 return G
expected={can(read(w))for w in words};assert len(expected)==4
counts=Counter();canon=set()
for h in range(4):
 a,b,c=[2]*h+[1]*(3-h);C=[[0,a,b],[a,0,c],[b,c,0]]
 di=pow(2*a*b*c,-1,7);B=[[(-c*c*di)%7,b*c*di%7,a*c*di%7],[b*c*di%7,-b*b*di%7,a*b*di%7],[a*c*di%7,a*b*di%7,-a*a*di%7]]
 def dp(x,y):return (sum(x[i]*B[i][j]*y[j]for i in range(3)for j in range(3))+3*x[3]*y[3])%7
 Z=[(*v,t)for v in product((1,2),repeat=3)for t in range(7)if not dp((*v,t),(*v,t))]
 for cs in combinations(Z,2):
  if any(dp(x,y) not in (1,2)for x,y in combinations(cs,2)):continue
  G=[C[i]+[x[i]for x in cs]for i in range(3)]+[[*x[:3],*[dp(x,y)for y in cs]]for x in cs]
  m=sum(G[i][j]==2 for i,j in combinations(range(5),2));counts[h,m]+=1
  canon.add(can(G))
assert canon==expected
print('PASS five-anchor',sorted(counts.items()),'four mother superclasses')
"""Exact 016 cut enumerator; Python 3.8+, no dependencies."""
from itertools import combinations
R=(53,77,83,106,154,166,169,212)
adj=tuple(v<<8 for v in R)+tuple(sum(1<<i for i,r in enumerate(R) if (r>>j)&1)for j in range(8))
pop=[0]*65536;edge=[0]*65536
for u in range(1,65536):
    x=u&-u;j=x.bit_length()-1
    pop[u]=pop[u^x]+1
    edge[u]=edge[u^x]+pop[(u^x)&adj[j]]
have=[]
for t in range(1,9):
    best=100;cnt=0;tried=0
    for u in range(65536):
        if pop[u]!=2*t:continue
        a=u
        while a:
            b=u^a
            if a<b and pop[a]==t:
                tried+=1
                s=edge[u]-edge[a]-edge[b]
                if s<best:best=s;cnt=1
                elif s==best:cnt+=1
            a=(a-1)&u
    have.append((best,cnt));print(t,best,cnt,tried)
assert have==[(0,88),(0,1416),(0,2792),(0,420),(1,32),(4,920),(6,64),(8,1)]
from itertools import combinations,permutations
from collections import Counter
pc=int.bit_count
def close10(core,A,b,ms,cost,col):
 ix={m:i for i,m in enumerate(ms)}
 u=sorted({m&511 for m in ms if pc(m)==4});vs=sorted({m>>9 for m in ms if pc(m)==4})
 inverse={}
 for a in u:
  dec=[z for z in vs if (i:=ix.get(a|z<<9))is not None and cost[i]==0]
  assert len(dec)==1;inverse[a]=dec[0]
 assert len(u)==len(vs)==len(set(inverse.values()))==18
 dag={a:{g:cost[ix[a|inverse[g]<<9]]//2 for g in u if a|inverse[g]<<9 in ix}for a in u}
 assert all((k==a)==(v==0) for a,D in dag.items()for k,v in D.items())
 assert all(c%2==0 and (pc(m)!=6 or c==6)for m,c in zip(ms,cost))
 cases=[[]]+[[m]for m in ms if pc(m)==6]
 raw=Counter();pop=Counter()
 for tags in cases:
  base=3*len(tags)
  ru={a for a in u if any((m&a)==a for m in tags)}
  rv={a for a in u if any(((m>>9)&inverse[a])==inverse[a]for m in tags)}
  common=sorted(set(u)-ru-rv); unusedU=set(u)-set(common)-ru;unusedV=set(u)-set(common)-rv
  assert len(unusedU)==len(unusedV)
  for k in range(5-base-len(unusedU)+1):
   for S in combinations(common,k):
    I=sorted(unusedU|set(S));J=sorted(unusedV|set(S));fixed=[a|inverse[a]<<9 for a in common if a not in S]
    for yy in permutations(J):
     if any(a==v for a,v in zip(I,yy)):continue
     C=base+sum(dag[a].get(v,99)for a,v in zip(I,yy))
     if C>5:continue
     rows=tags+fixed+[a|inverse[v]<<9 for a,v in zip(I,yy)]
     raw[C]+=1
     n=Counter(rows);rem=[[2-(core[i]>>j&1)for j in range(9)]for i in range(9)]
     for m in rows:
      for i in range(9):
       if m>>i&1:
        for j in range(9):rem[i][j]-=m>>(9+j)&1
     if min(map(min,rem))<0:continue
     for i in range(9):
      for j in range(9):
       if rem[i][j]:n[1<<i|1<<(j+9)]=rem[i][j]
     n[0]=81-sum(n.values())
     if min(n.values())<0 or any(m not in ix for m in n):continue
     tot=[0]*len(b)
     for m,v in n.items():
      for i in col[ix[m]]:tot[i]+=v
     assert tot==b and sum(v*cost[ix[m]]for m,v in n.items())==2*C
     pop[C]+=1
 assert len(cases)==13 and raw=={0:1,2:36,4:675,5:576}and pop=={0:1,2:36,4:531}
 print('tail25 exact integer debit<=10:',dict(sorted(raw.items())),dict(sorted(pop.items())), '(half-debit labels). No integer debit 10; all others contradict the >=9 price.')

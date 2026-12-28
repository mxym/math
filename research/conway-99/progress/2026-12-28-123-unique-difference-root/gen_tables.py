from itertools import permutations,product,combinations

R=(53,77,83,106,154,166,169,212)
N=[{j+8 for j in range(8)if r>>j&1}for r in R]+[{i for i,r in enumerate(R) if r>>j&1}for j in range(8)]

P8=set(range(8)); M8=set(range(8,16))
autos=[]
for P in permutations(range(8)):
 d={tuple(sorted(q)):j for j,q in enumerate(N[8:])};cols=[d.get(tuple(sorted(P[x]for x in q))) for q in N[8:]]
 if None not in cols:autos.append(P+tuple(8+j for j in cols))
edges={(p,n)for p in P8 for n in N[p]}
orbits=[]
while edges:
 e=min(edges); orb={tuple(a[x] for x in e) for a in autos};edges-=orb;orbits.append((e,len(orb),[a for a in autos if tuple(a[x]for x in e)==e]))

def eparts(e):
 p,t=e;return [tuple(sorted(P8-{p}-N[t])),tuple(sorted(M8-{t}-N[p]))]
def local_good(e1,e2,xy):
 # dictionary source -> target for p,t + outer identifications
 O={e1[0]:e2[0],e1[1]:e2[1],**dict(xy)}; Inv={v:k for k,v in O.items()}
 if len(O)!=len(Inv):return False
 # common intersection is induced, codegrees of each common pair
 for i,j in combinations(O,2):
  a,b=O[i],O[j];adj=j in N[i]
  if adj!=(b in N[a]):return False
  if len(N[i]&N[j])+len(N[a]&N[b])-len(N[i]&N[j]&O.keys())>2-adj:return False
 return True
def panel(e1,e2,a,b):
 P1,M1=eparts(e1);P2,M2=eparts(e2)
 for xx in combinations(P1,a):
  for yy in permutations(M2,a):
   A=tuple(zip(xx,yy))
   for zz in combinations(M1,b):
    for ww in permutations(P2,b):
     C=A+tuple(zip(zz,ww))
     if local_good(e1,e2,C):yield C
from functools import lru_cache
@lru_cache(None)
def cache(e1,e2,a,b):return tuple(panel(e1,e2,a,b))
es=[e for e,_,_ in orbits]

i16={x:i for i,x in enumerate(es)}
assert len(autos)==8 and [n for _,n,_ in orbits]==[8]*4
P=[]; ordered=0
for e,f in product(es,repeat=2):
 for m in cache(e,f,2,2):
  ordered+=1
  t=tuple(sorted(m)); tag=(i16[e],i16[f],t); flip=(i16[f],i16[e],tuple(sorted((y,x)for x,y in m)))
  if tag<=flip:P.append(tag)
assert (ordered,len(P))==(327,178)
print("#pragma once\n#include <vector>\n#include <array>")
print("const int R[8]={"+",".join(map(str,R))+"};")
print("const int es[4]={"+",".join(str(t) for p,t in es)+"};")
print("struct Pair {int i,j,x[4],y[4];};")
print("const std::vector<Pair> panels={")
for i,j,m in P:print('{%s,%s,{%s},{%s}},'%(i,j,','.join(str(x)for x,y in m),','.join(str(y)for x,y in m)))
print('};')


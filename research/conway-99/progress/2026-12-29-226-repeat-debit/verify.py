from itertools import combinations,product,permutations
from collections import Counter
V=range(6);E=list(combinations(V,2));T=[frozenset(k)for k in combinations(V,3)];D={e:i for i,e in enumerate(E)}
def pm(C):
 a,b,c,d=C
 return [(D[tuple(sorted(x))],D[tuple(sorted(y))])for x,y in [((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))]]
M=[pm([v for v in V if v not in e])for e in E]
def ct(e):
 ps=[p for p in permutations(V)if not e or set(p[:2])=={0,1}]
 sets=[(a,b)for a,b in combinations(range(20),2)if len(T[a]&T[b])<=1];cases=set()
 for a in sets:
  for b in ([()]if not e else [k for k in sets if k>a and not set(a)&set(k)]):
   cases.add((a,)if not e else (a,b))
 dic={k:i for i,k in enumerate(T)};cc=[]
 while cases:
  r=min(cases);cc.append(r)
  for p in ps:
   def ind(a):return dic[frozenset(p[x]for x in T[a])]
   cases.discard(tuple(sorted(tuple(sorted(map(ind,v)))for v in r)))
 score=Counter()
 for base in cc:
  ts=[T[i] for edge in base for i in edge];tar=[4-2*(e and i<2)-sum(i in k for k in ts)for i in V]
  cap=[2-int(e and k==(0,1))-sum(set(k)<=t for t in ts)for k in E]
  if min(tar+cap)<0:continue
  ac=[0]*15
  def rec(i):
   if i==15:
    if any(tar):return
    iso=[a-b for a,b in zip(cap,ac)]
    r0=sum(min(c*min(2,sum(bool(ac[u] and ac[v])for u,v in pp)),sum(ac[u]*ac[v]for u,v in pp)) for c,pp in zip(iso,M))
    r1=0
    for ed in base:
     for v,w in (ed,ed[::-1]):
      Z,W=T[v],T[w]
      if len(Z&W)!=1:continue
      B=W-Z;rest=set(V)-W-Z
      if len(rest)==1:
       if not any(ac[D[tuple(sorted((p,q)))]] for p in B for q in rest):continue
      r1+=1
    score[r0,r1]+=1;return
   u,v=E[i]
   for a in range(min(cap[i],tar[u],tar[v])+1):
    tar[u]-=a;tar[v]-=a;ac[i]=a
    if i+1==15 or E[i+1][0]==u or tar[u]==0:rec(i+1)
    tar[u]+=a;tar[v]+=a
  rec(0)
 assert (len(cc),sum(score.values()),max(a for a,b in score),max(b for a,b in score),max(a+b for a,b in score))==[(2,644,18,2,18),(112,208,4,4,7)][e]
 print('e',e,'orbits',len(cc),'boards',sum(score.values()),'max r0/r1/both',max(a for a,b in score),max(b for a,b in score),max(a+b for a,b in score), 'upper',[(a,b,n)for (a,b),n in score.items()if a+b==max(i+j for i,j in score)],flush=True)
for e in (0,1):ct(e)

for a0,a1,a2,h,reused in product(range(5),repeat=5):
 if h<2*a2 or reused>a1:continue
 A=a0+a1+a2;E=a1+2*a2;free=h-2*a2
 assert 2*free+2*reused<=2*h+8*A-6*E
 assert 6*a0+8*a1+free<=h+18*A-10*E
print('PASS disjoint payment, integral projections and both 123 receipt maxima')

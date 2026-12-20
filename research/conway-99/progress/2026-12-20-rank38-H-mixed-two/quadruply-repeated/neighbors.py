from covers import *
from collections import Counter
import sys
A=data((7,7,16))[0]
for rnx,l0 in enumerate(open('fourfree_20.txt')):
 words=list(map(int,l0.split()));n=20
 N=[];O=[[ (u&v).bit_count()for v in words]for u in words];pair=list(combinations(range(4),2));types={}
 for p in (0,1,2):
  for combi in combinations(pair,p):
   t=tuple(sum(x in e for e in combi)for x in range(4))
   types.setdefault((p,t),[]).append(combi)
 for i,w in enumerate(words):
  allow=[j for j in range(n)if i!=j and O[i][j]<=1];pool=[]
  for d in (0,2,4):
   p=(4-d)//2
   for st in combinations(allow,d):
    if any(O[j][k]>=2 for j,k in combinations(st,2)):continue
    rem=[2-((w>>x)&1)-(A[x]&w).bit_count()-sum((words[j]>>x)&1 for j in st)for x in range(16)]
    if not all((p,tuple(rem[x:x+4])) in types for x in (0,4,8,12)):continue
    pool.append(sum(1<<j for j in st))
  N.append(pool)
 print(rnx,'pool',Counter(tuple(sorted(Counter(m.bit_count()for m in u).items()))for u in N),flush=True)
 cnt=0;acc=Counter();oo=open('fourfree_T-%d.txt'%rnx,'w')
 # select masks for a vertex, propagating both adjacency symmetry and pair budgets on any two vertices
 def compat(i,a,j,b):
  e=(a>>j)&1
  return e==((b>>i)&1) and (a&b).bit_count()+O[i][j]<=2-e
 comp={}
 for i,rr in enumerate(N):
  for ai,a in enumerate(rr):
   for j,ss in enumerate(N):
    if i!=j:comp[i,ai,j]=sum(1<<bi for bi,b in enumerate(ss)if compat(i,a,j,b))
 def rec(P,done,bm):
  global cnt
  cnt+=1
  if not P:
   e=sum(m.bit_count()for m in bm)//2
   acc[e]+=1
   if True:
    print(*bm,file=oo)
   return
  i=min(P,key=lambda j:P[j].bit_count());m=P[i]
  while m:
   bit=m&-m;m^=bit;ai=bit.bit_length()-1
   PP={j:(s&comp[i,ai,j])for j,s in P.items()if i!=j}
   if all(PP.values()):
    bm[i]=N[i][ai];rec(PP,done|1<<i,bm)
 rec({i:(1<<len(v))-1 for i,v in enumerate(N)},0,[0]*20)
 print(rnx,'full nodes',cnt,'by e',sorted(acc.items()),flush=True);oo.close()

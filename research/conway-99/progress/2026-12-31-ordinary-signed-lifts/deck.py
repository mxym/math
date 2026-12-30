from itertools import combinations,permutations
from collections import Counter
def bits(a):
 while a:
  b=a&-a;yield b.bit_length()-1;a-=b
def prep(cols):
 g=[sum(1<<(j+8)for j,v in enumerate(cols)if v>>i&1)for i in range(8)]+list(cols)
 pp=[(1<<i)|(1<<j)for i,j in combinations(range(8),2)if (g[i]&g[j]).bit_count()==1]
 nn=[(1<<i)|(1<<j)for i,j in combinations(range(8,16),2)if(g[i]&g[j]).bit_count()==1]
 assert len(pp)==len(nn)==8
 msk=lambda g,t:sum(1<<g[k] for k in bits(t))
 aut=[]
 for p in permutations(range(8)):
  cb=[msk(p,c)for c in cols]
  if set(cb)!=set(cols):continue
  r=p+tuple(cols.index(z)+8 for z in cb);aut.append(([pp.index(msk(r,t))for t in pp],[nn.index(msk(r,t))for t in nn]))
 return g,pp,nn,aut
def decks(cols):
 g,pp,nn,aut=prep(cols);seen=set();decks=[];stat=Counter()
 for pi in permutations(range(8)):
  if pi in seen:continue
  orb=set()
  for p,q in aut:
   y=[0]*8
   for i,j in enumerate(pi):y[p[i]]=q[j]
   orb.add(tuple(y))
  seen|=orb
  W=[a|nn[j] for a,j in zip(pp,pi)]
  if any((g[i]&z).bit_count()>2-(z>>i&1) for i in range(16)for z in W):continue
  rem={}
  for i in range(8):
   for j in range(8,16):
    ij=1<<i|1<<j;rem[ij]=2-(g[i]>>j&1)-sum(m&ij==ij for m in W)
  if min(rem.values())<0:continue
  w=tuple(W+[ij for ij,k in rem.items()if k>0]);stat[len(orb)]+=1;decks.append((w,pi))
 assert len(seen)==40320 and len(decks)==243 and sum(k*v for k,v in stat.items())==1820 and len(aut)==8
 print('orbits',len(decks),'labeled',sum(k*v for k,v in stat.items()),'group',len(aut),stat,flush=True)
 return decks

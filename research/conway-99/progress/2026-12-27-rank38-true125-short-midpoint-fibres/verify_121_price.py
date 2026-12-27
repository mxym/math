from itertools import combinations,permutations,product
from collections import defaultdict,Counter
from functools import lru_cache
from math import comb
def masks(c):return sum(1<<i for i in c)
def sites(m):return [i for i in range(m.bit_length())if(m>>i)&1]
d=[53,77,83,106,154,166,169,212];td=[sum(1<<i for i in range(8)if d[i]>>j&1)for j in range(8)]
core=[m<<8 for m in d]+td
EM=list(combinations(range(14),2)); mate=tuple(range(6,12))+tuple(range(6))+(13,12)
EM=[e for e in EM if e[1]!=mate[e[0]]];idx={e:i+14 for i,e in enumerate(EM)}
F={}
for U,V in product(combinations(range(8),2),combinations(range(8,16),2)):
 if any((core[a[0]]&core[a[1]]).bit_count()!=1 for a in(U,V)):continue
 for ps in permutations(U):
  for ms in permutations(V):
   r=ps+ms;rm=masks(r)
   connect=[masks(j for j,z in enumerate(r)if(core[q]>>z)&1)for q in range(16)]
   adj=tuple(connect[q]for q in r)
   if any(h.bit_count()>1 for h in adj):continue
   if (adj,tuple(connect),r)not in F:F[adj,tuple(connect),r]=1
@lru_cache(None)
def descriptor(adj,sg,codes):
 # physical candidates external positives are split into two fixed subsets encoded in sg, -1=not on D.
 # codes[i] is the actual intersection of the i-th external T-positive's two tips with the named four.
 # Return possible board embedding respecting all named positive-positive incidences.
 for (J,reg,r)in F:
  if J!=adj:continue
  A=tuple(i for i in range(4)if sg[i]>=0)
  opts=[[v for v in range(8*sg[i],8*sg[i]+8)if v not in r and reg[v]==codes[i]]for i in A]
  if not all(opts):continue
  for V in product(*opts):
   if len(set(V))<len(V):continue
   if any(((core[V[k]]>>V[l])&1)!=int({A[k],A[l]}=={0,1})for k,l in combinations(range(len(A)),2)):continue
   # A T positive not embedded cannot be the unique site common to both same-shore footprint sites.
   if any(sg[i]<0 and codes[i] in (3,12)for i in range(4)):continue
   return True
 return False
def candidates(i,j,ton=()):
 NE=[(0,1),(2,3),tuple(sorted((4,i))),tuple(sorted((5,j)))]
 assert all(e in idx for e in NE)
 ngpos=[(1<<a)|(1<<b)for a,b in NE];out=[]
 for X,Y in combinations(EM,2):
  if set(X)&set(Y):continue
  r=X+Y # 2 positive, then 2 negative
  J=tuple(masks(k for k,y in enumerate(r)if y==mate[x])for x in r)
  if not any(J):continue
  p=sum(x<6 for x in X);q=sum(x<6 for x in Y)
  # p and q are # T positives needed off the center in positive and negative D shores.
  if p==2 and q==2:continue
  U=idx[Y];V=idx[X]
  if U in ton or V in ton:continue
  codes=tuple(masks(k for k in range(4)if ngpos[h]>>r[k]&1)for h in range(4))
  # Actual exterior positive pair if old common neighbor is one of these T positives.
  for A in combinations(range(4),p):
   if p==2 and set(A)!={2,3}:continue
   for B in combinations([v for v in range(4)if v not in A],q):
    if q==2 and set(B)!={2,3}:continue
    sig=tuple(0 if h in A else 1 if h in B else -1 for h in range(4))
    if not descriptor(J,sig,codes):continue
    ap={idx[NE[h]]for h in A};bp={idx[NE[h]]for h in B}
    f1=tuple(sorted(set(X)|{U}|ap));f2=tuple(sorted(set(Y)|{V}|bp))
    typ=(4-p-q, tuple(sorted((p,q))))
    out.append((X,Y,f1,f2,typ))
 return out
def sym():
 reps={}
 for i,j in product(range(6,14),repeat=2):
  if i==10 or j==11:continue
  ob=set()
  for sw,u,v,w,z in product(range(2),repeat=5):
   p=[(2*sw+(x^u))if x<2 else 2*(1-sw)+((x-2)^v) if x<4 else(4+(x-4)^w)for x in range(6)]
   p+=tuple(6+t for t in p)+tuple(12+(a^z)for a in range(2))
   r,s=p[i],p[j]; ob.add((s,r)if w else(r,s))
  reps[min(ob)]=len(ob)
 return sorted(reps.items())
def knnon(u,v,positive):
 if u>=14 and v<14:u,v=v,u
 if v<14:return mate[u]!=v
 if u<14:return u not in EM[v-14]
 if u in positive and v in positive:return {u,v} != {idx[(0,1)],idx[(2,3)]}
 return False
def checks(rows,i,j):
 cons=defaultdict(list);rhs={};pset={idx[(0,1)],idx[(2,3)],idx[(4,i)],idx[(5,j)]}
 def row(q,k,c):cons[q].append(k);rhs[q]=c
 for k,(X,Y,P,M,typ) in enumerate(rows):
  row(('u',*X,*Y),k,1)
  for S in (P,M):
   for tri in combinations(S,3):row(('t',*tri),k,1)
  for a,b in product(P,M):
   if knnon(a,b,pset):row(('n',*sorted((a,b))),k,2)
 keys=sorted(cons)
 return keys,[cons[t] for t in keys],[rhs[t]for t in keys]
def posdat():
 L=[]
 for a,b in combinations(range(5),2):
  L += [(a,b)]*(2 if (a<2 and b>=2)else 1)
 R=[];constraints=defaultdict(list);prices={}
 def rc(k,i,r):constraints[k].append(i);prices[k]=r
 for z in range(5):
  C=[(u,v)for u,v in combinations(range(16),2)if set(L[u]).isdisjoint(L[v])and set(L[u]+L[v])==set(range(5))-{z}]
  for A,B in combinations(C,2):
   if not set(A).isdisjoint(B):continue
   ix=len(R);R.append((z,A,B))
   for T,S in ((A,B),(B,A)):
    for s in S:rc(('u',z,*T,s),ix,1)
   for u,v in product(A,B):rc(('n',*sorted((u,v))),ix,2)
 return R,[(k,constraints[k],prices[k])for k in sorted(constraints)]

def main():
 import json,zlib,base64
 tr=(0,4,1,5,2,6,7,3)
 assert {masks(tr[k]for k in sites(v))for v in d}==set(td)
 assert len(F)==192 and Counter(sum(v.bit_count()for v in J)//2 for J,_,_ in F)=={1:64,2:128}
 R,K=posdat()
 L=[(a,b)for a,b in combinations(range(5),2)for _ in range(2 if a<2<=b else 1)]
 def wt(i,j):
  a,b=sorted((L[i],L[j]))
  if a==(0,1) and b[0]<2<=b[1]:return 1
  if a==b and a[0]<2<=a[1]:return 1
  if a[0]==0 and b[0]==1 and a[1]==b[1] and a[1]>=2:return 1
  if a[0]>=2 and b[0]>=2:return 2
  return 0
 assert len(R)==108 and sum(wt(i,j)for i,j in combinations(range(16),2))==36
 assert {sum(wt(i,j)for i,j in product(A,B))for z,A,B in R}=={2}
 C=json.loads(zlib.decompress(base64.b64decode('eNrVl0uS4yAQRC/EgvrwO4vD97/GAJnIRiPZPTExi9l0tm2BUOXLAj0eOeSQtAQPki08HsWCPMOjOCRBMqRAatAhbUpViEEckiAYVzGutiktQgSiwYZgeMPwhts2DG8Y3jBcYqTKvFaiUo3fOzVRC7VSsW4RziNCVSrnEY6XTOU8wnmE61HOo1yHGtWpiZqphVqpWI+2RMW8xnUYx7tjXs+YJ/f1TxsS7lMyrmt8vqaRzznde44hoYTk/WsNra/m8ZDg447zrzgkTRkYODho4KCBgwYOGjiQCBCmVplWVszXgWgAogGIBiAagZgjOENHwoCEAwlRMFHBRAUTBUwUMJHBRCITiUxUMlHJRCEThUxkMpHIRCITlUwUMlHIRCYTlUwkMlHIRCETmUxUMpHIRCMThUzMBx5Q8J/MKziT1vUDqyqG4ogJVTG3GRX1UQN/6ounOqtpEde7kB8DF95tG797Qw3yaALTXGiNcKOSiJYwXyvkRSODYcrEZCdyOZHxEhmCorL+Gc6Bxn5j65+CdoRn5zEQ5yDOQJyBOANxBuAMvAlAs6vOowBNwRmiATk6j4AyA2UGygyUGSibUm87jpIuJV36peMo6VLSpaRLTx2HyaWyUwjnees4fuo4RriMbPmp4xjRMpIlJItGUumnOUnCeIu4zhPulzlvdu4SZd1nFUbLukPjozqv7RyMYoGDXpfU1zJAiBsItoHgH0C43ILsAwh2BULaQFCAoABB30F4bUFCIOwjEPk3IIRAGIEwAgHl+AsQ1tZjJxCMINgNCEYQ7AYEJQi6Gd/QZc3X1teOraSvNfXn6TP1u/etBFMQRcPCHeVO4LYbmmCob4Y6DHUYit4z71thzA+SXTGuoY6E7XWmSB8MdWwj9kcBZ7Ai6/mDgDt9NQbdbgLO1kp/yMVxtKAPyhAptzHlNqYc/yHQ0MRAxyPY2CrW8706EleW5ynlOb+beZXZuJ2Nm0cFnEd4HDk17vcjo6yTI/v3pcsGl21zmf1bt9gKXPar/k2XFS7rKbVCl40u28nl1c71lNp1cPQttXakdz9AkhJh6i4OjquN+0169a/b+LKu36tXpc8g+S21qL3hBjxA5HhKLW1V2KpbahWpddhqH14I9vD6m61xnf4uXwj28Ppmq7Mp25fw+slWZ1O2m/D6tjvzgHyENx+2nsObGd5lr/yD8PbnWw+2vhlx5BFxoDEt12n5OI+Fwj4tcFzguMBxgeNzH4/v734Vn16HrYt3ONte19rNJlluNkH//L51xORcT9ZFeb3Wr3WD5hWHfmGP3HiBDcVfteELIUtEu1gpq+8FS/H/KNGPSjKWvM4pvhZQ1ktvSnPnf/4C4LPLdA==')))
 assert [((i,j),ns)for (i,j),ns in sym()]==list(zip([(x[0],x[1])for x in C],[4,4,8,8,16,1,4,2,2]))
 assert sum(ns for _,ns in sym())==49
 total=0; highest=0
 for i,j,m,den,s,wts in C:
  R=candidates(i,j); ks,cs,bs=checks(R,i,j); assert len(R)==m and den>0
  cover=[0]*m; score=0; assert len(dict(wts))==len(wts)
  for k,n in wts:
   assert 0<=k<len(ks) and n>0
   for v in cs[k]:cover[v]+=n
   score+=n*bs[k]
  assert min(cover)>=den and score==s and score<43*den
  total+=m;highest=max(highest,score//den)
  print((i,j),'rows',m,'budget',str(score)+'/'+str(den))
 assert total==4595 and highest==42
 print('PASS 108 positive slots / total weight 36; 192 labelled 016 footprints; 49 positive-tip placements / 9 orbits; 4595 negative slots; 36+3*42=162.')
if __name__=='__main__':main()

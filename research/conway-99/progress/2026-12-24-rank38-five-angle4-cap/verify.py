from itertools import combinations,permutations,product
from collections import Counter
from functools import lru_cache
def canon(B,k):
 best=None
 for p in PC[k]:
  q=tuple(sorted(p[b]for b in B))
  if best is None or q<best:best=q
 return best
PC={k:[[sum(((m>>i)&1)<<p[i]for i in range(k))for m in range(1<<k)]for p in permutations(range(k))]for k in range(1,7)}
shapes={()}
for k in range(5):
 new=set()
 for B in shapes:
  C=sorted(Counter(B).items())
  def rec(i,left,rows,bb):
   if i==len(C):
    if rows!=[2]*k or len(B)+left>14:return
    Q=bb+[(1<<k)]*left
    if any((a&b).bit_count()>3 for a,b in combinations(Q,2)):return
    new.add(canon(Q,k+1));return
   mask,ct=C[i]
   for n in range(min(left,ct)+1):
    nv=[v+n*((mask>>j)&1)for j,v in enumerate(rows)]
    if max(nv,default=0)<=2:rec(i+1,left-n,nv,bb+[mask]*(ct-n)+[mask|1<<k]*n)
  rec(0,4,[0]*k,[])
 shapes=new
 print('row',k+1,'shapes',len(shapes),flush=True)
print('supported columns',Counter(len(b)for b in shapes),'max degrees',Counter(max(t.bit_count()for t in b)for b in shapes))

def features(T):
 S=[sum(1<<j for j,g in enumerate(T)if g>>i&1)for i in range(5)]
 bad=[(1<<i)|(1<<j)for i,j in combinations(range(len(T)),2) if (T[i]&T[j]).bit_count()>=3]
 def proj(m,n):return (sum(m)*sum(n)-4*sum(x*y for x,y in zip(m,n)))*pow(16,-1,7)%7
 Q=[]
 for pp in combinations(range(14),4):
  P=sum(1<<a for a in pp)
  if any(P&b==b for b in bad):continue
  l=[(s&P).bit_count()for s in S]
  if max(l)>2:continue
  m=tuple(2**a for a in l);v=proj(m,m)
  for h in range(7):
   if (v+h*h)%7==0:Q.append((P,m,h))
 A=[0]*len(Q)
 for i,(P,m,h)in enumerate(Q):
  for j,(V,n,g)in enumerate(Q[:i]):
   k=(P&V).bit_count()
   if k<=2 and (proj(m,n)+h*g)%7==1<<k:A[i]|=1<<j;A[j]|=1<<i
 return S,Q,A

def matchings(T):
 n=len(T);z=14-n;D=list(range(n))
 distinct=[];gs=set()
 for p in permutations(range(5)):
  ch={x:sum(((x>>i)&1)<<p[i]for i in range(5))for x in T}
  if sorted(ch[x]for x in T)!=list(T):continue
  assert len(set(T))==n
  gs.add(tuple(T.index(ch[x])for x in T))
 def rec(rem,pr,un):
  if not rem:
   if len(un)>z or (z-len(un))%2:return
   key=tuple(sorted(pr))
   if key!=min(tuple(sorted(tuple(sorted((P[i],P[j])))for i,j in pr))for P in gs):return
   pp=pr+[(i,n+k)for k,i in enumerate(un)]+[(i,i+1)for i in range(n+len(un),14,2)]
   distinct.append(tuple(pp));return
  i,*r=rem
  rec(r,pr,un+[i])
  for j in r:
   if T[i]&T[j]:continue
   rec([v for v in r if v!=j],pr+[(i,j)],un)
 rec(D,[],[]);return distinct
def solve(T):
 import time
 t0=time.monotonic()
 S,Q,A=features(T);fixed=matchings(T);nodes=Counter();terms=Counter();tot=0;examples=[];vcounts=Counter()
 for group in fixed:
  def validfp(p):return all(not(p>>i&1 and p>>j&1)for i,j in group)
  D=[i for i,(p,m,s)in enumerate(Q)if validfp(p)]
  P0=sum(1<<i for i in D);groups=set(range(7))
  pm=[0]*len(Q);om=[0]*len(Q)
  def masks(p):
   chosen={g:0 if p>>i&1 else 1 for g,(i,j)in enumerate(group)if p>>i&1 or p>>j&1}
   pp=0;orr=0
   for q,(i,j)in enumerate(combinations(range(7),2)):
    if i in chosen and j in chosen:pp|=1<<(4*q+2*chosen[i]+chosen[j])
    if i not in chosen and j not in chosen:orr|=1<<(4*q)
   return pp,orr
  for i in D:pm[i],om[i]=masks(Q[i][0])
  pms=[masks(p)for p in S];ss=0;oo=0;O1=sum(1<<(4*i)for i in range(21))
  def exceed(pp,oo):
   # one integer per nibble, n of unused actual orange+ used positive sites >4
   x=(pp&O1)+((pp>>1)&O1)+((pp>>2)&O1)+((pp>>3)&O1)+oo
   return (x+3*O1)&(O1<<3)
  for pp,oo1 in pms:ss|=pp;oo+=oo1
  if exceed(ss,oo):continue
  def rec(mask,pick,ss,oo,tt,dd):
   nonlocal tot
   nodes[len(pick)]+=1
   if len(pick)==6:
    tot+=1
    if len(examples)<2:examples.append((group,[Q[i][0]for i in pick]))
    return
   if mask.bit_count()+len(pick)<6:return
   left=mask;order=[];cols=[];c=0
   while left:
    v=left;c+=1
    while v:
     b=v&-v;i=b.bit_length()-1;left^=b;v&=~(b|A[i]);order.append(i);cols.append(c)
   for ii in range(len(order)-1,-1,-1):
    if len(pick)+cols[ii]<6:return
    i=order[ii];fp=pm[i];o2=oo+om[i];s2=ss|fp
    if not(exceed(s2,o2)or fp&tt):rec(mask&A[i],pick+[i],s2,o2,tt|(dd&fp),dd|(ss&fp))
    mask^=1<<i
  dd=0;tt=0;b=0
  for f,_ in pms:tt|=dd&f;dd|=b&f;b|=f
  rec(P0,[],ss,oo,tt,dd)
 assert (len(Q),len(fixed),tot) in [(1172,6,0),(1182,4,0),(1166,2,0)]
 print('type',T,'matchings',len(fixed),'nodes',nodes,'terminal',tot,'time',round(time.monotonic()-t0,2),'eg',examples,flush=True)
for T in sorted(shapes):solve(T)

print('PASS')

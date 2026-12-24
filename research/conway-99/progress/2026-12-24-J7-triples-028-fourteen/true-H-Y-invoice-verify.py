
from itertools import combinations,permutations
from collections import Counter
I=range(8);X=(53,77,83,106,154,166,169,212);T=tuple(sum((x>>j&1)<<i for i,x in enumerate(X)) for j in I)
def ks(m):return tuple(i for i in range(16) if m>>i&1)
def mask(v):return sum(1<<i for i in v)
def edges(X):return tuple((1<<i|1<<j)for i,j in combinations(I,2)if (X[i]&X[j]).bit_count()==1)
pe=edges(X);ne=edges(T);S=[]
for ap in combinations(I,3):
 for an in combinations(I,3):
  p=mask(ap);n=mask(an);dp=[(X[i]&n).bit_count()for i in ap];dm=[(T[j]&p).bit_count()for j in an]
  if sorted(dp)!=[2,2,3]or sorted(dm)!=[2,2,3]:continue
  a=ap[dp.index(3)];b=an[dm.index(3)];pb=p^(1<<a);nb=n^(1<<b)
  # y is negative double root of f (adjacent both pb); x is positive double root.
  y=[i for i in I if not n>>i&1 and T[i]&pb==pb];x=[i for i in I if not p>>i&1 and X[i]&nb==nb]
  if x and y and X[x[0]]>>y[0]&1:continue
  def leg(s,bank,core,ff,bb):return {e for e in bank if not e&core and (e&s[ff]).bit_count()==1 and (e&bb).bit_count()==1}
  nn=leg(X,ne,n,a,X[ks(pb)[0]]|X[ks(pb)[1]])
  pp=leg(T,pe,p,b,T[ks(nb)[0]]|T[ks(nb)[1]])
  S.append((len(x),len(y),pb,nb,p,n,a,b))
print('actual S',Counter((x,y)for x,y,*_ in S))
def Hboards():
 # Edge induced inside H-root contacts may only be matching; all outside H pair co-degrees checked.
 for perm in permutations(ne):
  words=tuple(zip(pe,perm));E=list(X)+list(T)
  if any(any((X[i]&n).bit_count()>1 for i in ks(p))or any((T[j]&p).bit_count()>1 for j in ks(n))for p,n in words):continue
  if any((p&q).bit_count()+(n&m).bit_count()>2 for (p,n),(q,m)in combinations(words,2)):continue
  if any(sum(bool(p>>i&1 and n>>j&1)for p,n in words)>2-(X[i]>>j&1)for i in I for j in I):continue
  g=[{i for i,(u,v)in enumerate(words)if k!=i and (p&u).bit_count()+(n&v).bit_count()==2}for k,(p,n)in enumerate(words)]
  left=set(I);bad=False
  while left:
   k=left.pop();U={k};fr={k}
   while fr:
    v=fr.pop();to=g[v]&left;left-=to;U|=to;fr|=to
   if sum(len(g[i])for i in U)!=2*len(U)-2:bad=True;break
  if not bad:yield dict(words)


from itertools import combinations_with_replacement as CR,product
from functools import cache
# Class m=2 or3: all signs have at most one exceptional arm. Sort by field and quotient overall sign swap.
profiles=lambda m: {min(tuple(sorted(ww)),tuple(sorted((z[1],z[0])for z in ww)))for w in range(m+1)for v in range(m+1)for ww in [tuple((int(k==w),int(k==v))for k in range(m))]}
C2=sorted(profiles(2));C3=sorted(profiles(3));allclasses=C2+C3
roles=[(c,s)for c in allclasses for s in set(c)]
@cache
def grids(rows,cols,ygrid):
 if min(rows+cols)<0 or sum(rows)!=sum(cols):return ()
 out=[]
 def dfs(i,u,bits):
  if i==5:
   if u==(0,0,0):out.append(bits)
   return
  for c in CR(range(3),rows[i]):
   d=tuple(c.count(k)for k in range(3))
   if any(w>z or w>y for w,z,y in zip(d,u,ygrid[3*i:3*i+3])):continue
   dfs(i+1,tuple(z-w for z,w in zip(u,d)),bits+sum(z<<(2*(3*i+k))for k,z in enumerate(d)))
 dfs(0,cols,0);return tuple(out)
@cache
def gridpass(rows,cols,Y,Hs,other):
 al=[]
 for m in other:
  R=tuple(a-int(m and i in Hs)for i,a in enumerate(rows))
  C0=tuple(a-int(m and i>0)for i,a in enumerate(cols))
  w=grids(R,C0,Y)
  if not w:return False
  al.append(w)
 if len(al)==1:return True
 # Each 2-bit digit sum at most 4; check physical capacities exactly; actual Y<=2.
 for u in al[0]:
  vgrid=tuple(Y[i]-(u>>(2*i)&3)for i in range(15))
  m=other[1]
  if grids(tuple(a-int(m and i in Hs)for i,a in enumerate(rows)),tuple(a-int(m and i>0)for i,a in enumerate(cols)),vgrid):return True
 return False
def samearm(m,other,domJ,domP,target,bb,a,fullJ,X0,locH,yg):
 # X0: 8 rows inside source private/old sign, entries on opposite sign. m=own mixed flag.
 # J: opposite sign includes fullJ and two biv; target lifts to one true H if own flat.
 opm=any(other);mT=m+sum(other)
 if mT>1:return False
 pp=ks(255^domP);bb0=(fullJ,)+ks(bb)
 # h private arm contacts J(t_j) and its cross to old-private vertices has the same degrees.
 rows=tuple((X0[i]&domJ).bit_count()for i in pp);cols=(1,2,2)
 hs=() if not opm else tuple(k for k,i in enumerate(pp)if target>>i&1)
 if not m:
  oldb=(target&domP).bit_count()
  if (opm and oldb)or (not opm and len(other)==2 and oldb!=2):return False
  # x outside own support so star reads old signed word target. Aggregate co-neighbor budget.
  if len(other)+1-mT>=2:
   if oldb==0 and not any(target>>i&1 and X0[i]>>fullJ&1 for i in pp):return False
 if opm and len(hs)!=2:return False
 return gridpass(rows,cols,tuple(yg[i][j]for i in pp for j in bb0),hs,other)
def classallow(D, grid=True):
 ids={v:k for k,v in D.items()}
 Y=[[2-(X[i]>>j&1)-sum(bool(p>>i&1 and n>>j&1)for p,n in D.items())for j in I]for i in I]
 Yt=list(zip(*Y))
 v=[]
 for x,y,p,n,Jp,Jn,a,b in S:
  al=set()
  for h,(c,ss) in enumerate(roles):
   for flip in (0,1):
    own=ss[::-1]if flip else ss
    if own!=(x,y):continue
    ins=list(c);ins.remove(ss)
    ow=tuple(z[flip]for z in ins);ou=tuple(z[1-flip]for z in ins)
    # x=positive mixed, sign star pair n in J- with H other side = actual f+ pair.
    if not samearm(x,ow,Jn,Jp,(0 if x else ids[n]),n,a,b,X,None,Y):continue
    if not samearm(y,ou,Jp,Jn,(0 if y else D[p]),p,b,a,T,None,Yt):continue
    al.add(h)
  if al:v.append(tuple(sorted(al)))
 return tuple(sorted(v))

Y=Counter(classallow(D)for D in Hboards())
assert sum(Y.values())==1816 and len(Y)==148
def wt(c,r):
 m=len(c)
 if m==2:
  if c==((0,0),(0,0))or c==((0,1),(1,0)):return 1
  return 2 if r==(0,0) else 0
 if c==((0,0),)*3:return 2
 if c==((0,0),(0,0),(1,1)):return 4 if r==(1,1)else 1
 return 6 # every such class has an absent role, checked below
hist=Counter();nh=Counter()
for v,numero in Y.items():
 for h,r in enumerate(roles):
  count=sum(h in k for k in v)
  if count:nh[h]+=numero
  if r==(((0,0),(0,0),(1,1)),(1,1)):assert count<=1
 for c in C3:
  if c in [((0,0),)*3,((0,0),(0,0),(1,1))]:continue
  for h0 in [h for h,(cc,rr)in enumerate(roles)if cc==c and rr!=(0,0)]:assert all(h0 not in k for k in v)
 costs=[]
 for kp in v:
  costs.append(max([0]+[wt(*roles[h])for h in kp if roles[h][0]in C2 or roles[h][0]in (((0,0),)*3,((0,0),(0,0),(1,1)))]))
 hist[sum(costs)]+=numero
assert max(hist)==28
assert nh[roles.index((((0,0),(0,0),(1,1)),(1,1)))]==8
print('actual rooted H boards 1816; distinct role-use lists 148; mixed-owner viable H boards exactly 8, split owners zero; twice local prices',sorted(hist.items()))
print('PASS all-rank T6 <= 14 a')


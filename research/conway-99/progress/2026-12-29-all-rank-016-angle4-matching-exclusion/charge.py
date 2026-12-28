from itertools import combinations
def bt(x):
 while x:
  t=x&-x;yield t.bit_length()-1;x-=t
c2=lambda u:u*(u-1)//2
def extra(k,id,G,pm,initff):
 # (G of all named stations; two native signed 016s supported on first 28)
 L=len(G);tools=[]
 for a,b,sg in [(0,1,1),(2,3,-1)]:
  if (G[a]&G[b]).bit_count()!=2:continue
  Y=[3*((i==a)+(i==b))-(r>>a&1)-(r>>b&1)-sg*(sum(x[i]for x in initff)if i<28 else 0)for i,r in enumerate(G)]
  if any(abs(x)>1 for x in Y):raise AssertionError
  P=sum(1<<i for i,x in enumerate(Y)if x==1);N=sum(1<<i for i,x in enumerate(Y)if x==-1);assert P.bit_count()==6
  ep=sum((G[i]&P).bit_count()for i in bt(P))//2;wp=sum(c2((G[i]&P).bit_count())for i in bt(P));budget=10-3*ep-wp
  re=budget
  for i,y in enumerate(Y):
   t=(G[i]&P).bit_count();nd=(G[i]&N).bit_count()
   if nd>t+4*(1+y):return None
   if y<0:re-=c2(t-1)
   if y==0:re-=c2(t)
  if re<0:return None
  for i,j in combinations(list(bt(N)),2):
   if not(G[i]>>j&1):continue
   tri=G[i]&G[j]&N
   if tri and any((G[t]&P).bit_count()!=2 for t in [i,j,*bt(tri)]):return None
  tools.append((a,b,P,N,re,Y))
 return tools
def word(AA,m,G):
 for a,b,P,N,re,Y in AA:
  z=-(m>>a&1)-(m>>b&1);assert z in (-1,0)
  l=(m&P).bit_count()
  if (m&N).bit_count()>l+4*(1+z):return False
  if c2(l-(z<0))>re:return False
  if z<0:
   for i in bt(m&N):
    adj=G[i]&N&m
    if adj:
     if l!=2 or (G[i]&P).bit_count()!=2:return False
     if any((G[j]&P).bit_count()!=2 for j in bt(adj)):return False
 return True

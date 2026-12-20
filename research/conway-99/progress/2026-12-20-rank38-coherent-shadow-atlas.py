"""Intrinsic closure of equal left/right transported mate involutions; no group action on full graph assumed."""
from itertools import permutations,product,combinations
from collections import Counter,defaultdict
from math import prod
def comp(a,b):return tuple(a[x]for x in b)
def inv(a):return tuple(a.index(i)for i in range(len(a)))
def twists(lam,flip):
 n=len(lam);off=[sum(2*l for l in lam[:j])for j in range(n)]
 out=[]
 for a in permutations(range(n)):
  if any(l!=lam[a[j]] for j,l in enumerate(lam)):continue
  for data in product(*[[(s,t) for s in (1,-1)for t in range(2*l) if t%2==((s<0)^bool(flip))] for l in lam]):
   out.append(tuple(off[a[j]]+(s*i+t)%(2*lam[j]) for j,(s,t)in enumerate(data) for i in range(2*lam[j])))
 return out
def primitive(S,xs,P=7):
 n=len(S)
 for j in range(n):
  v=next((k for k in range(j,n)if S[k][j]%P),None)
  if v is None:return 0
  if v!=j:S[v],S[j]=S[j],S[v];xs=-xs
  z=S[j][j]%P;xs=xs*z%P;w=pow(z,-1,P)
  for k in range(j+1,n):t=S[k][j]*w%P;S[k]=[(a-t*b)%P for a,b in zip(S[k],S[j])]
 return xs%P
def rk7(S,p=7):
 T=[q.copy()for q in S];t=0;ids=[]
 for i in range(len(S)):
  j=next((v for v in range(t,len(S))if T[v][i]%p),None)
  if j is None:continue
  T[j],T[t]=T[t],T[j];r=[b*pow(T[t][i]%p,-1,p)%p for b in T[t]];T[t]=r
  for k in range(t+1,len(S)):
   w=T[k][i]%p
   if w:T[k]=[(u-w*z)%p for u,z in zip(T[k],r)]
  t+=1;ids.append(i)
 return t,primitive([[S[i][j]for j in ids]for i in ids],1,p)
def coh(lam):
 # All roots are labelled/ordered initially, with consecutive pairs as physical mates.
 n=12;ns=list(range(n));gr=twists(lam,0);X=twists(lam,1)
 assert len(X)==len(gr)
 assert len(X)==len(set(X)) and len(gr)==len(set(gr))
 Z=tuple(sum(2*l for l in lam[:j])+(i+1)%(2*ll)for j,ll in enumerate(lam)for i in range(2*ll))
 G=[(a,inv(a))for a in gr];reps=[];und={x for x in X if all(i!=j for i,j in enumerate(x))}
 allcount=len(und)
 while und:
  pi=min(und);orb={comp(comp(a,pi),b)for a,b in G};assert orb<=und;und-=orb
  t=comp(pi,inv(comp(Z,Z)));maps=[Z,Z,t];A=[set()for i in range(39)]
  def E(i,j):A[i].add(j);A[j].add(i)
  for c in range(3):
   E(c,(c+1)%3)
   for i,j in enumerate(maps[c]):E(c,3+12*c+i);E(3+12*c+i,3+12*c+(i^1));E(3+12*c+i,3+12*((c+1)%3)+j)
  assert all(len(A[i]&A[j])<=2-int(j in A[i]) for i,j in combinations(range(39),2))
  TR=[p for p in combinations(range(39),3)if p[1]in A[p[0]] and p[2]in A[p[0]]&A[p[1]]]
  assert len(TR)==19 and not any(set(u).isdisjoint(v)and sum(y in A[x]for x in u for y in v)==3 for u,v in combinations(TR,2))
  components=[];left=set(range(3,39))
  while left:
   v=min(left);st=[v];got={v}
   while st:
    i=st.pop()
    for j in A[i]:
     if j>=3 and j not in got:got.add(j);st.append(j)
   left-=got;components.append(len(got))
  W=[[4-4*(i==j)-int(j in A[i])for j in range(39)]for i in range(39)]
  r,d=rk7(W);reps.append((pi,len(orb),tuple(sorted(components)),r,d))
 return gr,allcount,reps
def checkset(lam,pi):
 Z=tuple(sum(2*l for l in lam[:j])+(i+1)%(2*ll)for j,ll in enumerate(lam)for i in range(2*ll))
 m=[Z,Z,comp(pi,inv(comp(Z,Z)))];adj=[set()for _ in range(36)]
 for c in range(3):
  for i,h in enumerate(m[c]):
   u=c*12+i
   for v in (c*12+(i^1),((c+1)%3)*12+h):
    adj[u].add(v);adj[v].add(u)
 S=set(range(36));ans=[]
 while S:
  s=min(S)
  def find(es):
   v={s};st=[s]
   while st:
    u=st.pop()
    for w in adj[u]:
     if w not in v and (min(u,w),max(u,w))not in es:v.add(w);st.append(w)
   return v
  cur=find({});S-=cur
  E=[(v,w)for v in cur for w in adj[v]if v<w]
  cut=sum(len(find({e,f}))!=len(cur) for e,f in combinations(E,2))
  ans.append((len(cur),cut))
 return ans

if __name__=='__main__':
 for lam in [(6,),(4,2),(3,3),(2,2,2)]:
  G,n,rows=coh(lam);print('TYPE',lam,len(G),n,len(rows),Counter((comp,r)for _,_,comp,r,_ in rows))
  for k,(pi,N,cs,r,d)in enumerate(rows):print('  REP',k,'orbit',N,'W',cs,'rank',r,'disc',d,'monodromy',pi,'twoCuts',checkset(lam,pi))

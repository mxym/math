from itertools import combinations
from collections import Counter
def verify(force=True,control=False):
 D=5
 h=D;N=1<<h; J=range(N);K=range(h);full=N-1
 def bits(x):
  while x:t=x&-x;yield t.bit_length()-1;x-=t
 w=lambda x:x.bit_count()
 O=[];rows=[]
 for s in J:
  ns=[s^full]+[s^full^(1<<i) for i in K];pool=[]
  for l in [4,6]:
   for T in combinations(ns,l):
    if l>len(ns):continue
    k=[2-l//2+sum(not ((s^t)>>i&1) for t in T) for i in K]
    if min(k)<0 or max(k)>1:continue
    P=sum(1<<t for t in T)
    ds=sum(1<<(2*i+(s>>i&1)) for i,t in enumerate(k) if t)
    pool.append((P,ds))
  O.append(pool)
 Q=[[None]*N for s in J]
 for s,t in combinations(J,2):
  p=[0]*len(O[s]);q=[0]*len(O[t])
  for i,(A,B) in enumerate(O[s]):
   for j,(T,L) in enumerate(O[t]):
    if (A>>t&1)!=(T>>s&1):continue
    if w(A&T)+w(B&L)>2-(A>>t&1):continue
    p[i]|=1<<j;q[j]|=1<<i
  Q[s][t]=p;Q[t][s]=q
 # option masks for each of ten double-site neighbors and pairs
 col=lambda s,fun:sum(1<<i for i,(P,B) in enumerate(O[s]) if fun(P,B))
 U0=[(1<<len(P))-1 for P in O]
 DS=[tuple(col(s,lambda P,B:B>>j&1) for j in range(2*h)) for s in J]
 for j in range(2*h):rows.append(('deg',(0 if control else 6),(0 if control else 6),[(s,DS[s][j]) for s in J if DS[s][j]]))
 for j,k in combinations(range(2*h),2):
  if j//2!=k//2:rows.append(('com',0,2,[(s,DS[s][j]&DS[s][k]) for s in J if DS[s][j]&DS[s][k]]))
 # original M+D station codegree must also fit at paired double
 cond=[[(list(bits(P)),B) for P,B in o] for o in O]
 stats=Counter();first=[]
 def dfs(U,Q0):
  stats['node']+=1
  while True:
   while Q0:
    t=Q0.pop()
    for s in J:
     if s==t:continue
     V=sum(1<<i for i in bits(U[s]) if Q[s][t][i]&U[t])
     if not V:return True
     if V!=U[s]:U[s]=V;Q0.add(s)
   for key,lo,hi,ls in rows:
    ones=sum(not U[s]&~mask for s,mask in ls);poss=sum(bool(U[s]&mask) for s,mask in ls)
    if ones>hi or poss<lo:stats[key]+=1;return True
    if ones==hi or poss==lo:
     for s,mask in ls:
      if U[s]&mask and U[s]&~mask:
       U[s]&=(~mask if ones==hi else mask);Q0.add(s)
   if Q0:continue
   for s in J:
    good=0
    for i in bits(U[s]):
     S,B=cond[s][i]
     if all(sum(not U[t]&~DS[t][j] for t in S)<=2-((B>>j&1)|(B>>(j^1)&1)) for j in range(2*h)):good|=1<<i
    if not good:return True
    if good!=U[s]:U[s]=good;Q0.add(s)
   if not Q0:break
  if all(w(a)==1 for a in U):
   stats['valid']+=1
   if len(first)<2:first.append([next(bits(a)) for a in U])
   return True
  s=min((s for s in J if w(U[s])>1),key=lambda s:w(U[s]))
  for i in bits(U[s]):
   J0=U[:];J0[s]=1<<i
   if not dfs(J0,{s}):return False
  return True
 if control:U0=[sum(1<<i for i,(P,B) in enumerate(o) if P.bit_count()==6) for o in O]
 elif force:
  # Pick an M vertex with degree 4 and its antipode also joined; such a vertex exists
  # from total 60 double incidences: if none then 4 per degree-four station, forcing exactly 15 degree-four.
  # All missing antipodes occur in pairs, and degree-six vertices always retain the antipode, contradiction.
  T=full
  want=set([full]+[full^(1<<i) for i in range(2,h)])
  U0[0]=sum(1<<i for i,(P,B) in enumerate(O[0]) if set(bits(P))==want)
 done=dfs(U0,set(J));return done,stats,first
if __name__=='__main__':
 import sys
 done,pos,sol=verify(force=False,control=True)
 assert done and pos['valid']==1 and len(sol)==1
 print('positive control: all degree-six M neighborhoods + zero M-double demand PASS')
 done,s,sol=verify(force='--raw' not in sys.argv)
 assert done and not sol
 print('complete, nodes, valid:',done,s['node'],s['valid'])
 print('PASS')

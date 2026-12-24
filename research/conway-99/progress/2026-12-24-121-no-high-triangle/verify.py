from itertools import product, combinations
from collections import Counter
def profiles(A):
 vals=[]
 for D in product(range(3),repeat=3):
  if any(a==5 and d==2 for a,d in zip(A,D)):continue
  I=[a-3+d for a,d in zip(A,D)]
  for u in range(min(I)+1):
   J=[i-u for i in I]
   cost=[36+2*(2*a-sum(A)) for a in A]
   if any(s<=24 and j for s,j in zip(cost,J)):continue
   slack=[]
   for i in range(3):
    b=(i+1)%3;c=(i+2)%3;d=D[i]
    slack.append(cost[i]-2*J[i]-5*(6-d)-D[b]-D[c]-max(0,2*d-J[b]-J[c]))
   if min(slack)>=0:vals.append((D,u,tuple(J),tuple(slack)))
 return vals
P=profiles((4,4,4))
assert P==[((2,2,2),u, (3-u,)*3,(0,0,0)) for u in (1,2,3)]
assert not any(profiles(a)for a in ((4,4,5),(4,5,5),(5,5,5)))
# d=2 I=3 case: inspect every possible matching on either sign.
def match(t):
 if not t:yield ();return
 for i in range(1,len(t)):
  for z in match(t[1:i]+t[i+1:]):yield ((t[0],t[i]),)+z
M=list(match(tuple(range(6))));Q=(0,1);k=0
def fam(f,m,eps):
 return frozenset(tuple(sorted((2*a+(f[a]!=eps),2*b+(f[b]!=eps)))) for a,b in m)
x=(1,)*6;y=(-1,-1,1,1,1,1)
AA=[(fam(x,m,1),fam(x,n,-1)) for m,n in product(M,repeat=2)]
BB=[(fam(y,m,1),fam(y,n,-1)) for m,n in product(M,repeat=2)]
for a,b in AA:
 for c,d in BB:
  if a&d or b&c or len(a&c)+len(b&d)!=3:continue
  k+=1;sg=1 if len(a&c)==2 else -1
  assert sorted((len(a&c),len(b&d)))==[1,2]
  for pp,nn in ((a,b),(c,d)):
   pos=sum(all(t//2 in Q for t in e)for e in pp)
   neg=sum(all(t//2 in Q for t in e)for e in nn)
   assert (pos,neg)==((1,0) if sg==1 else(0,1))
assert k>0
# Signs of the exclusive point for each pair in the u=2 case.
feasible=[]
for sw in product((1,-1),repeat=3):
 for e in product((1,-1),repeat=3):
  for common in product((1,-1),repeat=2):
   if all(e[(i+1)%3]==e[(i+2)%3]==sw[i] and sum(common+(e[i],))==sw[i] for i in range(3)):
    feasible.append((sw,e,common))
assert len(feasible)==4 and all(len(set(sw+e))==1 and sum(c)==0 for sw,e,c in feasible)
# Graph of selected direction lines, joined if product has absolute value 4/5.
# Between any two root-edge classes the high pairs are a matching; high triangles forbidden.
low={}
for m in product(range(3),repeat=3):
 owners=[i for i,mi in enumerate(m)for _ in range(mi)]
 N=len(owners);ed=[(i,j) for i,j in combinations(range(N),2)if owners[i]!=owners[j]]
 hi=0
 for mask in range(1<<len(ed)):
  es={e for i,e in enumerate(ed) if mask>>i&1}
  if any(len({owners[j] for j in range(N) if (min(i,j),max(i,j)) in es})!=sum(i in e for e in es) for i in range(N)): continue
  if any((a,b)in es and (a,c)in es and(b,c)in es for a,b,c in combinations(range(N),3)):continue
  hi=max(hi,len(es))
 lo=len(ed)-hi;assert lo>=sum(m)-2
 low[tuple(sorted(m))]=lo
assert [low[m]for m in ((0,1,2),(1,1,1),(0,2,2),(1,1,2),(1,2,2),(2,2,2))]==[1,1,2,2,4,6]
print("PASS high triple tables",P,"physical d2/I3 matching rows",k,"u2 sign rows",len(feasible),"triangle low-edge bounds",low)

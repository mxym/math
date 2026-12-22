# The three-bridge field itself is unit339

In the 11 core triangles of any three-bridge pair from 053505aae1bda3424446d9f2dfa67f98846e88f8, use the same K6 labels: omit 01,23,24,25. Only six complete matching lines are needed. Earlier elementary neighbor-balance proves that the triple intersection size u of the three sets Y_i is 2 or 3. The exceptional pattern with no contacts to T,F or any U_i (the set Y of double blinds includes both these absences) occurs 3−u times; since each of the six grid lines must be hit, this support consists precisely of all six complementary rows, with labels 03,04,05,13,14,15. In the exhaustive binary mask ordering this is mask 8.

If u=2, that mask has population 1. The exact core one-/two-point counts from the preceding 12-fiber method then determine all populations uniquely: 2,9,10,10,2,10,2,2,1,9,9. Build all integer per-vertex contact vectors and whole-class valency, symmetry and second-moment rows, exactly as in 6685d046efb30531f122f3ac4e2f75d7102c5e7b. The companion script generates 506 rows on 419 possible profile columns. Its explicit 99-coefficient multiplier gives minimum column price 0 but RHS −643, impossible. No assumed 339 edge type or scalar palette is used. Thus u=3, the three common-ray marking g is a genuine unit339, not a negative-double raw339. Besides the three forced nonstation w_ij, the fourth field g is thus unit; no nonstation condition on g is inferred.

At u=3 the aggregated neighbor profile system permits integer ledgers, including choices where each of the w_ij positive triples is independent or one-edged. These are only relaxed controls, not graph constructions or a proof that three bridges actually exist.

Independent exact standard-library replay: 419 profile columns, minimum multiplier price 0 and required RHS −643. Run the Python below; it uses no input or solver.

```python
from itertools import combinations,product
from fractions import Fraction as F
from math import prod
def rowreduce(mat,right,nv):
 x=[list(map(F,r))+[F(b)] for r,b in zip(mat,right)];piv=[];i=0
 for j in range(nv):
  k=next((k for k in range(i,len(x))if x[k][j]),None)
  if k is None:continue
  x[i],x[k]=x[k],x[i]
  d=x[i][j];x[i]=[h/d for h in x[i]]
  for k in range(len(x)):
   if k!=i and x[k][j]:
    d=x[k][j];x[k]=[a-d*b for a,b in zip(x[k],x[i])]
  piv.append(j);i+=1
 assert all(not any(row)for row in x[i:]);return piv,x[:i]
def prepare(t,nfix=None):
 E=[frozenset(e)for e in combinations(range(6),2)if e not in [(0,1),(2,3),(2,4),(2,5)][:t]];k=len(E);rk=range(k)
 adj=[[2 if i==j else int(E[i].isdisjoint(E[j])) for j in rk]for i in rk]
 M=[m for m in combinations(rk,3)if len(set.union(set(E[m[0]]),E[m[1]],E[m[2]]))==6]
 masks=[bits for bits in product((0,1),repeat=k) if all(sum(bits[j]for j in m)==1 for m in M)]
 no=len(masks);ro=range(no);D=[[1]*no];rhs=[99-3*k]
 for i in rk:
  D.append([v[i]for v in masks]);rhs.append(3*(14-sum(adj[i])))
 for i in rk:
  for j in range(i):
   D.append([v[i]*v[j]for v in masks]);rhs.append(18-3*adj[i][j]-3*sum(z[i]*z[j]for z in adj))
 if nfix:
  j,x=nfix;D.append([int(j==i)for i in ro]);rhs.append(x)
 piv,r=rowreduce(D,rhs,no);assert piv==list(ro);n=[int(z[-1])for z in r];assert all(z[-1]==x>=0 for x,z in zip(n,r))
 A=[list(z)for z in zip(*masks)]+[[1]*no];p=[3]*k+n;B=adj+masks;nc=len(p);rc=range(nc);cols=[];stats=[]
 for s,g in enumerate(B):
  target=[6-g[i]+12*(s==i)-sum(g[j]*adj[j][i]for j in rk)for i in rk]+[14-sum(g)]
  piv,eq=rowreduce(A,target,no);fi=[j for j in ro if j not in piv];cap=[v-int(s==k+j)for j,v in enumerate(n)]
  prof=[]
  for f in product(*(range(1+min(14,cap[i]))for i in fi)):
   ys=[0]*no
   for i,a in zip(fi,f):ys[i]=a
   for j,row in zip(piv,eq):ys[j]=row[-1]-sum(row[i]*v for i,v in zip(fi,f))
   if any(v<0 or v>h or int(v)!=v for v,h in zip(ys,cap)):continue
   prof.append(tuple(map(int,ys)))
  stats.append(len(prof))
  for z in sorted(prof):
   v=tuple(g)+z;cols.append([int(s==i)for i in rc]+[int(s==j)*v[i]-int(s==i)*v[j]for i in rc for j in range(i)]+[v[i]*v[j]+int(s==i)*v[j]for i in rc for j in range(i+1)])
 b=p[:]+[0]*(nc*(nc-1)//2)+[2*p[i]*p[j]+12*int(i==j)*p[i]for i in rc for j in range(i+1)]
 return E,masks,n,stats,cols,b

e,masks,n,stats,cols,b=prepare(4,(8,1))
assert [e[i]for i,v in enumerate(masks[8])if v]==[frozenset(z)for z in [(0,3),(0,4),(0,5),(1,3),(1,4),(1,5)]]
assert n==[2,9,10,10,2,10,2,2,1,9,9] and len(cols)==419 and len(b)==506
v=[[0,3],[1,3],[2,3],[3,3],[4,3],[5,3],[6,3],[7,3],[8,3],[9,3],[10,3],[11,3],[12,3],[13,3],[14,3],[15,3],[16,3],[17,3],[18,3],[19,3],[20,3],[21,3],[99,223],[138,-145],[154,40],[169,-90],[171,-47],[172,-43],[173,203],[186,-55],[187,-46],[188,-269],[190,24],[206,99],[207,99],[223,-214],[227,3],[228,60],[230,-86],[231,-26],[243,140],[252,-26],[327,174],[328,174],[329,119],[330,-69],[331,-42],[342,69],[343,5],[347,-3],[351,-3],[360,-3],[364,-3],[373,99],[381,-90],[382,-126],[383,-116],[385,-133],[386,-75],[387,-40],[388,307],[399,-5],[406,59],[414,-152],[415,-121],[418,-119],[419,-34],[420,-66],[421,669],[422,-95],[423,293],[424,12],[432,-153],[436,-104],[437,-194],[438,-73],[439,537],[440,-29],[441,459],[442,320],[455,36],[458,-280],[460,-361],[461,-462],[463,61],[467,9],[468,-1],[471,-16],[472,-16],[474,102],[479,-15],[480,80],[481,196],[496,27],[499,-114],[501,-114],[502,-114],[503,7],[504,-30]]
assert min(sum(a*c[i]for i,a in v)for c in cols)==0 and sum(a*b[i]for i,a in v)==-643
print('PASS: u=2 excluded, 419 integer profile columns, minimum 0 but RHS -643')

```

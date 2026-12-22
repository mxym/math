# No station-type two-bridge marking can occur in a three-bridge configuration

Prerequisites: 053505aae1bda3424446d9f2dfa67f98846e88f8 (physical bridge, field, and K6 edge labels) and 3723c29d352efc7a693ec8d144b3fa5e0a427c4a (13-fiber arguments). Assume just one of the three pair fields w_ij is D1_P (triangle positives). Keep its one actual positive triangle together with the 11 original triangle fibers. Relabel the three bridge indices so the kept positive triangle is 25 and omitted virtual labels are 01,23,24. The fact that the other two virtual triangles need not exist is essential. The retained 12 disjoint triangles are labeled by the remaining edges of K6, with a matching between disjoint labels and no edge across intersecting labels, directly from the five projected triangle identities. Six old grids and the two grids forced by this sole station field are the eight full matching lines not using omitted labels.

There are nine exterior contact types: enumerate the 2^12 incidence bit patterns which hit each of these eight lines exactly once. The standard-library replay computes their populations uniquely by first and second host counts. Here is a self-contained derivation of every subsequent matrix row, including the integer premise. Partition the 99 vertices into n_c triangle-fiber classes (each 3) and n_o contact classes. For a site x in a core class j, its numbers of neighbors in each of the core classes i are fixed: 2 in its own, 1 in a disjoint-label class, 0 elsewhere; denote this symmetric core matrix by L. For an exterior site the corresponding numbers are simply the bits of its mask. For any site x in any of the classes s, write c_i for these known counts into core i. Let z_h be the number of neighbors of x in exterior class h. Then Σz_h=14−Σc_i; each z_h is an integer between zero and size(h)−[s=h]. For every core i the *exact* equation is

  Σ_{h hitting i} z_h = 6−c_i+12[s=i]−Σ_j c_j L_{ji}.

Indeed A²=12I−A+2J, and summing its x-th row on the three sites in class i gives 6−c_i+12[s=i]. Core neighbors contribute exactly the displayed subtraction. The same identity gives the earlier class population equations: the distinct two core classes i,j require Σ_{h hits i,j}|h|=18−3L_ij−3Σ_kL_ki L_kj; single core i requires Σ_{h hits i}|h|=3(14−ΣL_ij). These exact equations give nine populations, each 3 or 9.

Enumerate all integer z by rational row reduction with exhaustive free parameters bounded by their actual class sizes, no type symmetry or omitted coordinates. For each class s and each of its profiles we now have a vector v of neighbor counts in *all* 21 classes. Its multiplicity is a nonnegative integer. The exact rows are: (i) class populations; (ii) oriented edge inventories from a to b equal those from b to a; (iii) for every a,b, Σ_{x in host} v_a(x)v_b(x) + Σ_{x∈a} v_b(x) = 12[a=b]|a|+2|a||b|, by summing A²=12I−A+2J over both classes. This gives 462 aggregate rows on 145 profile counts. The fixed 17-row sum in the replay has odd RHS. It has even coefficients on all but ten columns. For each of those ten columns, a separate explicit signed integer multiplier gives a nonnegative coefficient on every other column and a positive coefficient d on the selected column, with RHS < d. Its physical multiplicity is therefore zero. The same 17 rows now have even LHS and odd RHS. This is an exact contradiction, no optimizer input necessary.

Thus in every actual three-bridge configuration, ALL THREE pair-field incidences are genuine native nonstation 339s with at least two isolated negative prisms. Its inverse supply strengthens again: #three-bridge pairs ≤ 2Σ_nonstation w C(k_w,2) ≤ 6 × #eligible nonstation fields (under k_w≤3), and ≤2(P−6G) using physical prism uniqueness. This does not by itself exclude three bridges.


Independent standard-library replay passed on all 462 rows and 145 columns: ten odd columns have upper bounds 54/102 or 54/90, hence vanish integrally; the residual 17-row parity is impossible. Run the code below with Python 3.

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

E,ms,n,stats,cols,b=prepare(3)
assert len(ms)==9 and n==[3,9,9,9,3,9,3,9,9] and len(cols)==145 and len(b)==462
ix=[4,8,9,12,14,97,98,125,138,153,169,186,204,205,223,321,434];assert sum(b[i]for i in ix)%2==1
cert={"46":[102,54,[[0,-15],[1,27],[2,75],[3,6],[4,-54],[6,75],[7,-30],[8,-21],[9,30],[10,24],[11,24],[12,171],[97,-25],[98,156],[124,-16],[140,3],[152,-144],[154,18],[155,63],[156,30],[171,-17],[184,-45],[186,-9],[187,9],[188,34],[224,4],[227,-6],[229,6],[285,-6],[312,6],[336,-6],[348,6],[349,6],[361,-29],[375,12],[378,-21],[379,6],[412,20],[414,6],[422,9],[424,5],[428,1],[430,6],[433,-12],[438,-3],[458,-3]]],"47":[102,54,[[0,-15],[1,27],[2,75],[3,6],[4,-54],[6,75],[7,-30],[8,-21],[9,30],[10,24],[11,24],[12,171],[97,-25],[98,156],[124,-16],[140,3],[152,-144],[154,18],[155,63],[156,30],[171,-17],[184,-45],[186,-9],[187,9],[188,34],[224,4],[227,-6],[229,6],[285,-6],[312,6],[336,-6],[348,6],[349,6],[361,-29],[375,12],[378,-21],[379,6],[412,20],[414,6],[422,9],[424,5],[428,1],[430,6],[433,-12],[438,-3],[458,-3]]],"48":[102,54,[[0,-15],[1,27],[2,75],[3,6],[4,-54],[6,75],[7,-30],[8,-21],[9,30],[10,24],[11,24],[12,171],[97,-25],[98,156],[124,-16],[140,3],[152,-144],[154,18],[155,63],[156,30],[171,-17],[184,-45],[186,-9],[187,9],[188,34],[224,4],[227,-6],[229,6],[285,-6],[312,6],[336,-6],[348,6],[349,6],[361,-29],[375,12],[378,-21],[379,6],[412,20],[414,6],[422,9],[424,5],[428,1],[430,6],[433,-12],[438,-3],[458,-3]]],"49":[102,54,[[0,-15],[1,27],[2,75],[3,6],[4,-54],[6,75],[7,-30],[8,-21],[9,30],[10,24],[11,24],[12,171],[97,-25],[98,156],[124,-16],[140,3],[152,-144],[154,18],[155,63],[156,30],[171,-17],[184,-45],[186,-9],[187,9],[188,34],[224,4],[227,-6],[229,6],[285,-6],[312,6],[336,-6],[348,6],[349,6],[361,-29],[375,12],[378,-21],[379,6],[412,20],[414,6],[422,9],[424,5],[428,1],[430,6],[433,-12],[438,-3],[458,-3]]],"52":[90,54,[[0,-15],[1,27],[2,75],[3,6],[4,-54],[6,75],[7,-30],[8,-21],[9,30],[10,24],[11,24],[12,171],[97,-25],[98,156],[124,-16],[140,3],[152,-144],[154,18],[155,63],[156,30],[171,-17],[184,-45],[186,-9],[187,9],[188,34],[224,4],[227,-6],[229,6],[285,-6],[312,6],[336,-6],[348,6],[349,6],[361,-29],[375,12],[378,-21],[379,6],[412,20],[414,6],[422,9],[424,5],[428,1],[430,6],[433,-12],[438,-3],[458,-3]]],"53":[90,54,[[0,-15],[1,27],[2,75],[3,6],[4,-54],[6,75],[7,-30],[8,-21],[9,30],[10,24],[11,24],[12,171],[97,-25],[98,156],[124,-16],[140,3],[152,-144],[154,18],[155,63],[156,30],[171,-17],[184,-45],[186,-9],[187,9],[188,34],[224,4],[227,-6],[229,6],[285,-6],[312,6],[336,-6],[348,6],[349,6],[361,-29],[375,12],[378,-21],[379,6],[412,20],[414,6],[422,9],[424,5],[428,1],[430,6],[433,-12],[438,-3],[458,-3]]],"54":[90,54,[[0,-15],[1,27],[2,75],[3,6],[4,-54],[6,75],[7,-30],[8,-21],[9,30],[10,24],[11,24],[12,171],[97,-25],[98,156],[124,-16],[140,3],[152,-144],[154,18],[155,63],[156,30],[171,-17],[184,-45],[186,-9],[187,9],[188,34],[224,4],[227,-6],[229,6],[285,-6],[312,6],[336,-6],[348,6],[349,6],[361,-29],[375,12],[378,-21],[379,6],[412,20],[414,6],[422,9],[424,5],[428,1],[430,6],[433,-12],[438,-3],[458,-3]]],"56":[90,54,[[0,-15],[1,27],[2,75],[3,6],[4,-54],[6,75],[7,-30],[8,-21],[9,30],[10,24],[11,24],[12,171],[97,-25],[98,156],[124,-16],[140,3],[152,-144],[154,18],[155,63],[156,30],[171,-17],[184,-45],[186,-9],[187,9],[188,34],[224,4],[227,-6],[229,6],[285,-6],[312,6],[336,-6],[348,6],[349,6],[361,-29],[375,12],[378,-21],[379,6],[412,20],[414,6],[422,9],[424,5],[428,1],[430,6],[433,-12],[438,-3],[458,-3]]],"57":[90,54,[[0,-15],[1,27],[2,75],[3,6],[4,-54],[6,75],[7,-30],[8,-21],[9,30],[10,24],[11,24],[12,171],[97,-25],[98,156],[124,-16],[140,3],[152,-144],[154,18],[155,63],[156,30],[171,-17],[184,-45],[186,-9],[187,9],[188,34],[224,4],[227,-6],[229,6],[285,-6],[312,6],[336,-6],[348,6],[349,6],[361,-29],[375,12],[378,-21],[379,6],[412,20],[414,6],[422,9],[424,5],[428,1],[430,6],[433,-12],[438,-3],[458,-3]]],"58":[102,54,[[0,-15],[1,27],[2,75],[3,6],[4,-54],[6,75],[7,-30],[8,-21],[9,30],[10,24],[11,24],[12,171],[97,-25],[98,156],[124,-16],[140,3],[152,-144],[154,18],[155,63],[156,30],[171,-17],[184,-45],[186,-9],[187,9],[188,34],[224,4],[227,-6],[229,6],[285,-6],[312,6],[336,-6],[348,6],[349,6],[361,-29],[375,12],[378,-21],[379,6],[412,20],[414,6],[422,9],[424,5],[428,1],[430,6],[433,-12],[438,-3],[458,-3]]]}
odd={str(j)for j,v in enumerate(cols)if sum(v[i]for i in ix)%2}
assert odd==set(cert)
for js,(den,cst,terms) in cert.items():
 j=int(js)
 assert all(sum(v[i]*w for i,w in terms)>=den*(k==j)for k,v in enumerate(cols))
 assert sum(b[i]*w for i,w in terms)==cst<den and den>0
print('PASS: 12 core fibers, 8 full matching lines, 9 outside supports, 462 exact rows / 145 columns;',len(odd),'individually subunit exceptional columns, residual parity 0=1')

```

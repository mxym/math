# Radius-sum caps 41/74 in every real double 337 cell and the shared short-pair stock

Zhang, Yongxian

For any three distinct genuine 337 fields with the same two eligible root slots, their three half-distances sum to **at most 41**. For any four, the six half-distances sum to **at most 74**. These strengthen 44 and 79. No rank, symmetry or absent mark assumption is needed.

## Ordinary cells and the six near-hard cases

We use the actual double-cell identities and notation of [the two-root occupancy proof](https://github.com/mxym/math/commit/1c50ad8b3c6048c0c7547229ec19ca0a866ffcb1). The positive roots are nonadjacent p,q, with two nonadjacent common neighbors C. Each has an independent zero quartet, all other ten neighbors negative. Let i be the number of zero common neighbors, J the number of incidences between C and the near mates of the two quartets, and h the edges between the two quartets (with the conventions of that proof). For m sources the sum of the pair half-distances is exactly m²ρ/2. For i=2 no two sources exist, and for i=1 the proved ρ≤6563/789 suffices. For i=0 with J+h≥2 the same three-vector projector evaluated at the two listed rational weights in the script gives ρ<28/3 in all remaining parameter cases. This gives the desired integer bounds. It remains to inspect (J,h)=(0,0),(0,1),(1,0).

Mark 12 old sites: roots p,q; the two C sites; Qp of size four then Qq of size four. The induced graph O has each root joined to C and its quartet, plus a single C–Qp edge if J=1 or one Qp–Qq edge if h=1; by symmetry either can be placed as in the code. All m fields equal s=(1,1,-1,-1,0⁸) there. For each remaining site put u equal to its twelve 0/1 adjacencies, and t equal to the number of the m fields in which it is negative. The sum of the vectors (1,u,u_i u_j [i<j],t,t u) has right side
```
(87,14−degree_O,2−O_ij−(O²)_ij [i<j],33m,m(6+4s+Os)).
```
The last block is the forced number of outside negative neighbors at each marked site, from the 337 eigenrelation. A root-adjacent unmarked site is negative in all m fields, and none can see both roots. For a doubly remote selected negative, its internal degree in the far negative set X is ψ+c−2, with ψ the number of its eight Q-neighbors and c its number of C-neighbors. This follows by subtracting its 4−ψ−c near negatives from its two negative neighbors in total. That degree is nonnegative and at most min(2,1+J+h): there are at most four distinct near parents, and e(X)=1+J+h. Each old–new adjacency satisfies u_i+(Ou)_i≤2, and an old pair having used all its common neighbors cannot both see this site. These are only necessary tests.

The six elementary integer prices in the verifier majorize t(m−t) on every remaining column. The sum of this expression is twice the radius sum. For (J,h) in the indicated order the bounds at m=3,4 are (42,74),(37,67),(38,68) respectively. No optimality of the relaxation is needed.

## Why the remaining value 42 is impossible

Only i=J=h=0 and m=3 remains. The cited occupancy proof shows that X, of size 17 per field, induces exactly one edge. Write a_j and b_j for remote sites with j=ψ and c=0 and 1, respectively. Among the two edge endpoints let u have c=1. The selected populations in (a2,b1,a3,b2) are (11+u,4−u,2−u,u). The established necessary constraints have 3993 possible censuses: the 51 a-sites and 20 b-sites have total ψ=64+e and 16−e, where e∈[0,4] is the number of links from Q to the four private near mates of C; a4≤6, and the remote squared ψ sum is at most 144+2e. They are enumerated in the script.

The sum of pair intersections of the three 17-sets is 51 minus the radius sum. In a pool of n sites for which the three sets use a total L visits, its minimum is (n−b)binom(t,2)+b binom(t+1,2), where L=nt+b. Equality forces use t or t+1 per site. Thus to reach 42 we require at most nine intersections. Direct finite integer checks leave exactly five possibilities, all balanced at equality, all e=4:
```
a0 a1 a2 a3 a4 | b0 b1 b2 | sum u
17  2 30  2  0 |  8 12  0 | 0
16  5 27  3  0 |  8 12  0 | 0
16  4 29  2  0 |  9 10  1 | 2
16  3 31  1  0 | 10  8  2 | 4
16  2 33  0  0 | 11  6  3 | 6
```

Here is the extra real-graph obstruction for all five, including the one with just two potential endpoint sites. Put P,C,Z for the indicator vectors of the two roots, their two common neighbors and the eight distinct zeros. Put a=AP,c=AC,ψ=AZ, and g equal to the number (0..3) of fields negative at the site. Each site has a feature vector
```
v=(1,P,C,Z,a,c,ψ,g).
Av=(14,a,c,ψ,12P−a+4,12C−c+4,12Z−ψ+16,18+3a+12P−4g).
```
The moment identity here is A²=12I−A+2J_all. The last identity follows by applying A+4I to the sum of the three fields, 3P−g. The complete feature census is forced. The two roots, two C sites and eight Z sites have the fixed features shown in the code. The four private mates of C all have c=ψ=1 since e=4. The other 12 private negative sites have total ψ=20 and squared sum ≥36; the displayed five censuses all have remote squared sum exactly 152, exhausting the full squared moment 224 after the roots' 32 and mates' four. Thus precisely four of the 12 have ψ=1 and eight have ψ=2. Their c=0. All remote counts of g are forced by the integer equality in each separate pool: no splitting ambiguity is being resolved by a choice.

In the last four cases the potential edge endpoints form exactly three sites T, each used twice. Each of the three fields uses two of them, necessarily the two endpoints of its unique edge. The three pairs are therefore all present, so T induces an actual triangle. Every outside site sees at most one T: two adjacent triangle vertices have already used up their one common neighbor. (The first profile has no such three-vertex assertion.) For the middle profile refine every feature class by T and θ=A1_T; the possible θ are 2 on T and 0,1 outside, and Aθ=12·1_T−θ+6. The refinement allows **all** splits of the known class populations.

For each refined class i, variable n_i is its true size. For every unordered class pair i≤j write x_ij for its edge count, using directed internal edges when i=j. Necessarily
```
sum_j x_ij v_j = n_i (Av)_i,     sum_(i over a fixed base class) n_i = known base size,
x_ij <= n_i (nameplate base size of j − [base(i)=base(j)]) .
```
The symmetric inequality is imposed as well. In cases with a triangle but without θ refinement, impose two T-neighbors on T and at most one outside (when there are only two endpoints these extra rows are not used). There is no integer-decision or numerical-infeasibility assumption: the attached five integer separating prices act on these explicit linear rows. The sum of all nonnegative variables is at most 99+1386=1485, since internal edges are counted twice and other edges once. A price with nonnegative upper-row multipliers, smallest column coefficient c, and right side R contradicts feasibility whenever 1485 min(c,0)>R. The five exact (lower,upper) contradictions are (−5940,−216996),(−1485,−40755),(−19305,−20620),(−1485,−4999),(−1485,−1667).

## Source matching and the actual global short-stock ledger

Take any collection of whole double cells, e.g. those with both slots unanchored. B* counts their fields, D_r all their unordered pairs at radius r. Distinct sources in a cell have 10≤r≤17. Let H_t use all r≥t. Every H14 wedge, with edge radii u,v, spends an **actual** opposite pair of radius ≤41−u−v≤13. The same low pair cannot be used by two centers: the four sources would give at least 4·14+2·10=76>74, and a low pair uniquely specifies its cell. Thus H14 has no triangles or four-cycles. There is no leftover equilateral-14 case. In particular H16 is a matching, since 16+16+10>41. The following are simultaneous, including mixed bins; they do not furnish independent copies of any short pair:
```
2(D16+D17) <= B*,
sum_b binom(deg_H15(b),2) <= D10+D11,
sum_b binom(deg_H14(b),2) <= D10+D11+D12+D13,
2 D <= B*+3(D10+D11+D12+D13) .
```
The last row uses binom(d,2)≥d−1 on positive degrees, counting each high edge twice. More finely, 17+15 wedges do not exist; 17+14 and 16+15 wedges require D10. On no-018/no-true-026, D13=0 by the real-switch inverse, so the old all-slot requirement becomes E20+M+(B*+3(D10+D11+D12))/2≥48616 (and the analogous E19 row ≥5588). Use 2D10+L28+V6^(6)≤N020[independent] and (D11−B1)_+/12+L27+V6^(5)+2H11≤N022[independent] on these **same receipts**. The residual D12 is real, not assumed zero. No exclusion of rank 38 or construction follows from this result.

Independent replay, standard Python only: `python3 -I verify.py`.

```python
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
def dot(x,y):return sum(a*b for a,b in zip(x,y))

weights=[[F(a,597)for a in [136,43,22]],[F(316,1311),F(692,9177),F(24,437)]]
for j,h in product(range(5),range(9)):
 if j+h<2:continue
 M=[[58,-56,-32],[-56,280-18*h,16-9*j],[-32,16-9*j,58]]
 assert min(26-7*(2*dot([8,8,-4],t)-dot(t,[dot(u,t)for u in M]))for t in weights)<F(28,3)
assert F(6563,789)<F(28,3)
duals={"103":[3,228,[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,12,0,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,0,0,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,12,-10,-10,-6,-6,-6,-6,-6,-6,-6,-6,-6,-6]],"104":[2,272,[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,12,0,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,0,0,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,10,-9,-9,-4,-4,-4,-4,-4,-4,-4,-4,-4,-4]],"003":[3,252,[0,0,0,0,0,0,0,0,0,0,0,0,0,0,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,0,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,12,-10,-10,-6,-6,-6,-6,-6,-6,-6,-6,-6,-6]],"004":[2,296,[0,0,0,0,0,0,0,0,0,0,0,0,0,0,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,0,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,10,-9,-9,-4,-4,-4,-4,-4,-4,-4,-4,-4,-4]],"013":[3,222,[0,0,0,0,0,0,0,0,0,0,0,0,0,0,12,0,12,12,12,12,12,12,12,12,12,0,12,12,12,12,12,12,12,12,0,6,6,6,6,6,6,6,6,0,0,0,0,0,0,0,0,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,12,-10,-10,-6,0,-6,-6,-6,-6,-6,-6,-6,-6]],"014":[2,268,[0,0,0,0,0,0,0,0,0,0,0,0,0,0,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,0,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,10,-9,-9,-4,-4,-4,-4,-4,-4,-4,-4,-4,-4]]}
def verify(j,h,m):
 n=12;O=[[0]*n for i in range(n)]
 def edge(x,y):O[x][y]=O[y][x]=1
 for i in range(2):
  for k in [2,3,*range(4+4*i,8+4*i)]:edge(i,k)
 if j:edge(2,4)
 if h:edge(4,8)
 s=[1,1,-1,-1]+[0]*8;ij=list(combinations(range(n),2));rr=[2-O[i][k]-dot(O[i],O[k])for i,k in ij]
 b=[87,*[14-sum(o)for o in O],*rr,33*m,*[m*(6+4*z+dot(o,s))for z,o in zip(s,O)]]
 den,cap,y=duals[f'{j}{h}{m}'];assert dot(b,y)==cap
 cost=0;nc=0
 for u in product(range(2),repeat=n):
  a=sum(u[:2]);c=sum(u[2:4]);psi=sum(u[4:])
  if a==2 or any(u[i]*u[k] and not v for (i,k),v in zip(ij,rr))or any(x+dot(o,u)>2 for x,o in zip(u,O)):continue
  for t in range(m+1)if not a else [m]:
   if not a and t and not 0<=psi+c-2<=min(2,1+j+h):continue
   w=[1,*u,*[u[i]*u[k]for i,k in ij],t,*[t*x for x in u]];assert dot(y,w)>=den*t*(m-t);nc+=1
 assert cap%(2*den)==0
 return nc,cap//(2*den)
res=[verify(j,h,m)for j,h in [(0,0),(0,1),(1,0)]for m in [3,4]]
assert res==[(673,42),(797,74),(773,37),(933,67),(744,38),(899,68)]
print('12-site integer prices',res)
from itertools import combinations_with_replacement as cwr
from collections import defaultdict
profiles=[[17,2,30,2,0,8,12,0],[16,5,27,3,0,8,12,0],[16,4,29,2,0,9,10,1],[16,3,31,1,0,10,8,2],[16,2,33,0,0,11,6,3]]
def system(k):
 pf=profiles[k]
 # base classes const,P,C,Z,a,c,psi,g
 v=[[1,1,0,0,0,2,4,0],[1,0,1,0,2,0,0,3],[1,0,0,1,1,0,0,0],[1,0,0,0,1,1,1,3],[1,0,0,0,1,0,1,3],[1,0,0,0,1,0,2,3]]; num=[2,2,8,4,4,8];su=2*pf[-1]
 for c in range(2):
  for psi in range(5-2*c):
   size=pf[5*c+psi];cnt={(0,2):33+su,(1,1):12-su,(0,3):6-su,(1,2):su}.get((c,psi),0)
   if not size:assert not cnt;continue
   t,b=divmod(cnt,size)
   for g,n in [(t,size-b),(t+1,b)]:
    if n:v.append([1,0,0,0,0,c,psi,g]);num.append(n)
 orig=[];V=[];D=[];tg=[i for i,(_,p,c,z,a,w,f,g)in enumerate(v)if not p and a==0 and w+f==3 and g==2]
 for i,(_,p,cc,z,a,c,psi,g)in enumerate(v):
  feat=v[i];dg=[14,a,c,psi,12*p-a+4,12*cc-c+4,12*z-psi+16,18+3*a+12*p-4*g]
  for th in ([2]if i in tg else [0,1]) if k==2 else [0]:
   orig.append(i);V.append(feat+[int(i in tg),th] if k==2 else feat[:]);D.append(dg+[th,12*int(i in tg)-th+6] if k==2 else dg[:])
 n=len(V);ij=list(cwr(range(n),2));sz=n+len(ij);A=[];b=[];U=[];d=[]
 def add(table,rhs,col):table.append(dict((i,x)for i,x in col if x));rhs.append(0)
 for i in range(n):
  inc=[(n+k,(j if i==h else h))for k,(h,j)in enumerate(ij)if i in(h,j)]
  for f,z in enumerate(D[i]):add(A,b,[(i,-z)]+[(k,V[j][f])for k,j in inc])
 for i,g in enumerate(num):
  add(A,b,[(j,1)for j,h in enumerate(orig)if h==i]);b[-1]=g
 for kk,(i,j)in enumerate(ij):
  for aa,bb in ((i,j),(j,i))if i!=j else [(i,j)]:
   cap=num[orig[bb]]-int(orig[aa]==orig[bb]);add(U,d,[(n+kk,1),(aa,-cap)])
 if k!=2 and sum(num[i]for i in tg)==3:
  for i in range(n):
   z=[(n+k,1)for k,(h,j)in enumerate(ij)if (i==h and orig[j] in tg)or(i==j and orig[h] in tg)]
   if orig[i] in tg:add(A,b,[(i,-2)]+z)
   else:add(U,d,[(i,-1)]+z)
 return sz,A,b,U,d

good=[];num=0
for e in range(5):
 for b2 in range((16-e)//2+1):
  b1=16-e-2*b2;b0=20-b1-b2
  for a4 in range(7):
   for a3 in range((64+e-4*a4)//3+1):
    for a2 in range((64+e-4*a4-3*a3)//2+1):
     a1=64+e-4*a4-3*a3-2*a2;a0=51-a1-a2-a3-a4
     if min(a0,b0)<0 or a1+4*a2+9*a3+16*a4+b1+4*b2>144+2*e:continue
     ns=[a2,b1,a3,b2];x=[11,4,2,0];sg=[1,-1,-1,1];us=[u for u in range(3)if all(0<=a+s*u<=n for n,a,s in zip(ns,x,sg))]
     if not us:continue
     num+=1
     for su in range(3*min(us),3*max(us)+1):
      ll=[3*a+s*su for a,s in zip(x,sg)]
      occ=sum((n-rem)*comb(val,2)+rem*comb(val+1,2)for n,l in zip(ns,ll)if n for val,rem in [divmod(l,n)])
      if occ<=9:good.append((e,[a0,a1,a2,a3,a4,b0,b1,b2],su,occ))
assert num==3993 and good==[(4,z,2*z[-1],9)for z in profiles]
P={"0":[[0,395],[4,-346],[8,5220],[12,-785],[13,-6478],[14,2008],[16,86],[20,-86],[22,-34],[24,34],[29,36],[30,-39],[32,34],[33,-53],[35,282],[36,-282],[38,-8],[39,87],[40,60],[41,-245],[43,-13194],[44,13201],[45,73],[46,-3],[47,-4419],[52,-86],[54,-26],[55,26],[56,26],[59,-74],[60,-4],[61,73],[62,-31],[63,-6],[64,26],[67,-22340],[68,22295],[69,150],[70,4470],[71,-8966],[75,17905],[76,-17924],[77,154],[78,48],[79,8870],[80,232],[81,72656],[82,38910],[83,99784],[84,-100000],[86,-18321],[87,49871],[90,1192],[94,-99],[95,22],[98,-5162],[99,-8970],[100,8917],[101,77],[102,4397],[103,-4474],[108,527],[109,-25700],[110,-293],[112,-17476],[113,54103],[116,25085],[250,5],[256,18174]],"1":[[16,3704],[17,11111],[22,-3704],[43,3704],[67,3704],[75,3704],[83,-33333],[109,7407],[112,7407],[113,7407],[114,-100000],[289,40741]],"2":[[0,3559],[6,1733],[7,-4344],[9,9950],[14,-4406],[16,283],[19,13420],[20,10039],[24,11671],[25,-7597],[26,3657],[27,-8073],[29,-661],[30,10092],[34,-2373],[35,-9027],[36,1871],[37,-1562],[39,-661],[40,307],[46,-273],[47,-1324],[48,11501],[49,5191],[53,444],[54,-5634],[55,-1070],[56,-2842],[57,2646],[58,19247],[59,5191],[61,-2539],[63,-5794],[64,9731],[65,1423],[66,1858],[67,-4337],[69,-2328],[70,-89],[71,1328],[74,-1165],[75,134],[76,-929],[77,3176],[78,-3],[79,-2328],[81,309],[83,4156],[85,1423],[86,1146],[87,-382],[89,-3617],[90,-89],[94,-946],[95,1775],[97,3849],[98,-17368],[99,-3617],[103,-8327],[104,12538],[105,711],[106,1146],[107,-4944],[109,-829],[110,-89],[113,-604],[114,-288],[115,66],[116,-997],[117,1281],[119,-829],[124,266],[127,-89],[129,89],[130,-89],[131,309],[133,10592],[134,-15782],[135,-1289],[136,-2788],[137,7425],[138,-19968],[139,89],[143,-2533],[144,2499],[145,-712],[147,-1215],[149,2876],[150,-89],[153,-1892],[154,-3245],[155,-2001],[156,-2788],[157,2864],[159,2876],[160,89],[163,-16274],[164,21074],[165,2531],[166,4561],[167,-9211],[169,-1850],[173,-5328],[174,5025],[175,1243],[176,1774],[177,-1698],[178,-19319],[179,-1850],[180,177],[182,6380],[183,13383],[184,-10673],[185,-383],[186,2253],[187,4528],[189,-2494],[190,89],[193,3628],[195,4349],[196,5486],[198,-13246],[199,-8515],[200,21112],[201,59426],[202,53724],[203,60215],[204,-100000],[205,-17412],[206,-16420],[207,40541],[208,-37493],[209,-7720],[214,-307],[216,712],[217,-609],[219,1377],[220,-89],[223,642],[224,-6051],[225,-1289],[226,-2076],[227,3470],[228,642],[229,1377],[230,89],[232,-8832],[233,-13741],[234,18267],[235,3243],[236,5273],[237,-8605],[239,-3349],[242,1472],[243,-2794],[244,2219],[245,1955],[246,2486],[247,-1091],[248,-18677],[249,-3349],[250,21062],[251,56936],[252,-55580],[254,-40059],[255,-16700],[256,-15708],[257,41147],[258,-36901],[259,-9170],[264,2212],[265,-9615],[268,-13087],[269,46881],[271,7463]],"3":[[105,6667],[106,-10000],[110,-1667],[111,3333],[119,1667],[125,-5000],[127,-3333],[314,1667],[331,1667]],"4":[[97,667],[98,-1000],[102,-167],[103,333],[111,167],[116,-667],[117,-333],[294,167]]}
for k in range(5):
 n,A,b,U,d=system(k);z=[0]*(len(b)+len(d));v=[0]*n
 for i,pr in P[str(k)]:z[i]=pr
 assert min(z[len(b):])>=0
 for pr,row in zip(z,A+U):
  for i,h in row.items():v[i]+=pr*h
 lhs=1485*min(0,min(v));rhs=dot(z,b+d)
 assert lhs>rhs
 print(k,'columns',n,'lower',lhs,'upper',rhs)
print('PASS 3993 censuses, no 42, universal three/four sums 41/74.')

```
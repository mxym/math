# A physical radius-eight 337 triangle's three secondary positives span at most one edge

Zhang, Yongxian

Suppose three genuine unit 337 fields share a genuine good slot (q,Q) and have pairwise half squared distance eight. At every rank, their three secondary positives X must induce either an edgeless graph or a single edge. This is not yet a ban on this triangle, let alone an exclusion of rank 38.

Use the [unrestricted matching-link and matched-cube reduction](https://github.com/mxym/math/commit/559676f39838224bdc862cc64d7e5bc4f89aa25d): the fields are b_i=t+w_i, where w_i=1_{P_i}−1_{C_i} are the alternating 4+4 vectors on the three disjoint cubes of an actual A2 frame. Each P_i contains exactly one selected x_i, the other positive of b_i. The common 25 exterior negatives form N. With P the union of the three positive cube shores, the median is t=1_q−1_N−1_P+1_X. The actual shadow Z=(A+4)w_i has the same sign as the 24 cube stations there. The root misses all the cubes; ten neighbours belong to N, and the remaining four Q are independent. A cube-positive station u has d_N(u)=1+4[u∈X]+d_X(u); a cube-negative station has d_N=2+d_X. Consequently the three cubes have respectively ten and eleven incidences from their positive and negative shores to N, giving sum_N Z=−1. In particular e(N)=22+e(X) by summing the N degree formula below on N.

Outside the cubes a vertex can meet each cube sign at most once; its signed contact is constant across cubes. There are sixteen stations of each extreme shadow sign E±: Z has norm 56, is unit, signed sum zero, and 24 signed coordinates on the cubes. An extreme meets one site of its sign on each cube. There are 43 balanced exterior stations, written L_j for those touching j cubes in one pair each. Every cube has 20 double-contact stations (12 edge caps and two witnesses at each of four unmatched opposite pairs); all these are balanced exterior. Every pair of cubes is a true 016 and has eight exterior height-two sites, exactly the balanced stations touching both cubes. Thus sum j|L_j|=60 and sum binom(j,2)|L_j|=24. Write c=|L_0|. The four sizes are c,33−3c,3+3c,7−c. Only 1≤c≤7 is assumed, since q belongs to L_0. Unlike the earlier five-positive 129 problem, small c is not discarded.

**Direct analytic check for three edges.** The centred field y=(b_1+b_2+b_3)/3+1/3 is a real −4 eigenvector of squared norm 62/3. Its coordinate sums on X, P minus X, the twelve negative cube stations, and {q} are v=(2,−3,0,4/3). On these four indicators the matrix of seven times the −4 projector (3I−A+J/9) is
```
10−2e    −3+2e   −5     1/3
−3+2e    24−2e   −15    1
−5       −15     28     4/3
1/3       1       4/3   28/9
```
where e=e(X). At e=3 the necessary lower bound 7 v^T K^{-1}v=133/6 exceeds 62/3.

**The path and the triangle together.** The standard-library checker below enumerates one overcover of single-station columns (not candidate full graphs). Its 13 sets are {q},N,X,L_0,L_1,L_2,L_3,E+,E−, three positive shores combined, three negative shores combined, N∩N(q),Q. Let z_i and v_i be membership and number of neighbours in each. With d=q-adjacency, u_± counts on the two cube shores, every station has
```
v_N=d+6+4t+Z−u_+ + v_X .
```
This follows from (A+4)t=−6−Z. Outside the cubes the E+ and E− neighbour counts agree: AZ=3Z and u_+−u_−=3Z there. On a cube-positive/negative site they are respectively (4,0)/(0,4), by the same equation and the sign of the contacts. On all sites A²1_U=12·1_U−A1_U+48 for the whole cube union U, furnishing the second scalar condition on v_{L_j} in the column generator. A near-q site has exactly one near-q neighbour, a remote non-q site exactly two; every site in Q has none in Q. At q the two counts are ten and four. N,Q,{q} and the cube union are disjoint except for the indicated overlaps with the auxiliary station classes; in particular q is not in N and neither N nor Q is in the cubes.

The rows are the station total; memberships and neighbour totals; sum_N Z=−1 and sum_X d_X=2e; the two optional unsigned triple-extreme budgets in the next paragraph; then all reciprocity and co-degree identities
```
Σ(z_i v_j−z_j v_i)=0,   Σ(v_i v_j+z_i v_j−12 z_i z_j)=2|i||j|.
```
One shared exact integer price gives every one of the 4,744 distinct columns nonnegative price. Applied to the required totals at e=2 its values for c=1,...,7 are −8419, −8289, −8163, −8041, −7923, −7809, −7699. At e=3 the columns do not expand: cube-positive selected sites have only two possible selected neighbours, in the other two cubes, and other columns are unchanged. The target drops by another 50,000. No floating solver is needed to verify the contradiction. The two optional upper-bound columns both have zero weight in the price.

**Additional restrictions that do not enter this price.** For edge ij put U=P_j∪C_i and V=C_j∪P_i. The neutral switch has two independent shores of size eight with crossing degree four. Write d_q=(3I−A)e_q. The midpoint c_ij=b_i−A1_U+3·1_V+1 has charge two, norm 44, and c_ij(q)=2. Indeed A1_U−3·1_V−1 has norm 27 and product 10 with b_i (its U and V coordinate sums are −7 and 1). Thus a_ij=c_ij−d_q has charge one and norm 31, not necessarily unit. Writing D_i=3·1_{C_i}−A1_{P_i} gives
```
a_ij=t+1+Z−d_q+D_i+D_j.
```
These three physical fields have mutual half-distance 16: for S=1_{P_i}−1_{P_j}, g=w_i−w_j, D_i−D_j=(3I−A)S−3g has norm 224−336+144=32. On the cubes a_ij is +1 on x_i,x_j, −1 on the three unselected positive-shore points of the remaining cube, and zero elsewhere. On E± its value is t−d_q; on a balanced station it is t+1−d_q minus the count of cubes of i,j hit.

A real charge-one cost-31 field has at most one +2 and one −2, and they must be adjacent if both occur. For two +2 stations subtract both d's: the charge-minus-one cost is 17−14e<21. For two −2 stations add them: the charge-three cost is 33−14e; even nonadjacent it would have to be nonpositive at the 33 floor but both shifted stations are +1. For a +2 and −2 at nonadjacent stations subtract the first d, add the second; the charge-one cost is 17. Triples of either sign are not needed. Hence for each pair ij at most one Q-station misses both cubes, and at most one station of N outside N(q) meets both cubes in balanced pairs. If both witnesses occur for the same ij, they are actual neighbours. Summing gives the two optional budgets ≤3. These retain more information than the older three unrelated radius-eight comparison invoices.

### Reproducibility

```python
from itertools import product
from collections import Counter
def get(c,e):
 # q,ext common negative,selected positive, L0,L1,L2,L3,E+,E-,C+,C-, q-negative,q-neutral
 sz=[1,25,3,c,33-3*c,3+3*c,7-c,16,16,12,12,10,4]
 out=[];memo=set()
 for typ in range(3,11):
  if not sz[typ]:continue
  zz=(typ in(7,9))-(typ in(8,10))
  up=[0,1,2,3,3,0,2,3][typ-3];um=[0,1,2,3,0,3,3,2][typ-3]
  for q0,n0,x0 in product(range(1+int(typ==3)),range(1+int(typ<9)),range(1+int(typ==9))):
   if q0+n0+x0>1:continue
   t=q0-n0-int(typ==9)+x0
   for dq in range(1+int(not q0 and typ<9)):
    n0q=dq*n0;zeroq=dq*(1-n0)
    z=[q0,n0,x0,*[int(i==typ)for i in range(3,11)],n0q,zeroq]
    for dx in range(min(up,3,1 if typ==10 else 3)+1):
     if q0 and dx:continue
     if x0 and dx>e:continue
     dn=dq+6+4*t+zz-up+dx
     if dn<0 or dn+dq>14-up-um:continue
     for Cp,Cm in ([(4,0)]if typ==9 else [(0,4)]if typ==10 else [(k,k)for k in range(8)]):
      y=14-up-um-Cp-Cm;w=48+12*int(typ>=9)-6*(up+um)-3*(Cp+Cm)
      for l3 in range(min(y,sz[6]-z[6])+1):
       for l2 in range(min(y-l3,sz[5]-z[5])+1):
        l1=(w-6*l3-4*l2)//2
        if 2*l1!=w-6*l3-4*l2 or not 0<=l1<=sz[4]-z[4]:continue
        l0=y-l1-l2-l3
        if l0<dq or l0>sz[3]-z[3]or typ>=9 and l0:continue
        if q0 and l0>min(c-1,6):continue
        if q0:opts=[(10,4)]
        else:opts=[(2-dq-n,n)for n in range(3-dq)if not zeroq or n==0]
        for nn,qq in opts:
         if nn>dn or qq+dq>14-up-um-dn or nn<0:continue
         v=[dq,dn,dx,l0,l1,l2,l3,Cp,Cm,up,um,nn,qq]
         en=[n0*zz,x0*dx,int(bool(n0 and not dq))*([0,0,1,3,0,0,0,0][typ-3]),zeroq*[3,1,0,0,0,0,0,0][typ-3]]
         row=[1,*z,*v,*en]
         for i in range(len(sz)):
          for j in range(i+1,len(sz)):row.append(z[i]*v[j]-z[j]*v[i])
         for i in range(len(sz)):
          for j in range(i,len(sz)):row.append(v[i]*v[j]+z[i]*v[j]-12*z[i]*z[j])
         row=tuple(row)
         if row not in memo:memo.add(row);out.append(row)
 n=len(sz);rhs=[99,*sz,*[14*s for s in sz],-1,2*e,3,3]+[0]*(n*(n-1)//2)+[2*sz[i]*sz[j]for i in range(n)for j in range(i,n)]
 return out,rhs

P={0:21,28:-25000,43:-2675,46:5,50:1322,51:431,55:4315,56:2153,64:-21,74:8,88:22,114:-2,120:-109,122:238,123:1886,126:2,130:-1411,131:-782,134:2876,135:-2199,136:-612,137:973,138:2562,140:362,141:-3276,142:798,145:40,146:67,147:37,148:14,149:230,151:414,152:136,153:44,154:51,155:24,156:22,158:114,159:2,160:179,161:63,162:15,163:22,164:5,168:-46,170:-15,171:-7,173:-111,175:-272,176:-70,177:-44,178:-36,180:65,181:47,184:8,189:8,190:920,191:914,192:-8,194:327,195:-8,197:-109,198:-274,199:-165}
assert P.get(29,0)==P.get(30,0)==0
seen=set(); cert=[]
for c in range(1,8):
 rows,rhs=get(c,2);assert len(rhs)==200
 dot=lambda x:sum(y*x[i]for i,y in P.items())
 m=min(map(dot,rows));v=dot(rhs);assert m>=0 and v<0;seen.update(rows);cert.append((c,len(rows),m,v));print(cert[-1])
assert len(seen)==4744
print("PASS")
```

# Complementary charge-two fields and true mixed 016/337 tickets, by angle

Zhang, Yongxian

Fix one genuine neutral anchor per occupied anchored slot, retaining every 337 entering it. This note counts only the tickets whose frozen anchor is an oriented 016. On the no-018/no-026 face these are all the mixed tickets M in the [whole-slot inequalities](https://github.com/mxym/math/commit/d7edddfd). The main inequalities otherwise apply at every rank to the indicated tickets; a stronger row below specifically assumes no genuine 026. They do not prove exclusion.

For an orthogonal charge-c field, use (A+4I)y=−2c·1, sum(y)=−11c, d_s=(3I−A)e_s, d_s·y=7y_s+2c. A true 337 b has two positive and 35 negative unit entries. Let f be the frozen 016, signed so the chosen root p is positive on both f and b. Its four negative neighbours Q are b-zero; the ten other neighbours of p are b-negative. The remaining four f-negative sites R are nonadjacent to p. Denote by t=f·b the angle and M_t the ticket count. Put
```
V=b+f−d_p,                K=f−b+d_p+Σ_{q∈Q}d_q .
```
Both have charge two, have value −1 at p, and squared costs 36+2t and 36−2t. V vanishes on all of N(p); K is +1 on Q, −1 on their four distinct matching mates in N(p), and zero on the remaining six. These identities also follow by expanding d_i·d_j (23 on the diagonal; 2−7A_ij off it). Every integer charge-c field has cost ≥11c and half excess Σ y(y+1)/2. This gives −7≤t≤3 since K already spends four units of half excess. For given V,f the root is the unique f-positive with negative V: the other f-positives are nonadjacent to p and there b+1≥0. Recover b=V−f+d_p. For given K,p, its four positive neighbours give Q and recover the frozen anchor and b.

### A support obstruction, including equality

Write P,N for the two independent shores of f. Use the [all-rank C8 classification](2026-12-20-rank-free-44/README.md) and [signed core and exterior heights](../unpublished-neighbor-sieve/shared-norm-18/n16-five-shore-cores.md). There are 8,64,11 exterior sites H,Y,Z seeing respectively 2,1,0 neighbours on *each* shore. Every signed site sees 2 H, 8 Y and 4 sites on the other shore. Each pair in one shore has one or two common opposite-shore neighbours (the deficient pairs form a simple C8). Set S=Σ_{P∪N}b and v_i=Σ b on exterior height i. From the b-equations on P, v_1+2v_2=−48−4S; and v_0+v_1+v_2=−33−S. Thus v_2−v_0=−15−3S. Since v_2≥−8 and v_0≤1, S≤−2. In equality all H are negative; there is a unique other positive x in Z, and every other Z is zero. On the old support there are p and exactly three negatives. Every such negative misses p (the four f-negative neighbours are b-zero and P is independent) and x. It consequently has exactly two negative neighbours, already its two H. In particular the three old negatives are independent and have no negative Y-neighbours.

Put u=|R∩b^-| and v=|R∩b^+|. At S=−2 a negative z∈R has two common neighbours with p; these are exterior (the signed support is bipartite with p,z in opposite shores), so at p both are b-negative and must be exactly the two H-neighbours of z. They are also exactly the H pair of p. Two such z,z′ would share those two H and at least one opposite-shore neighbour, impossible. We have proved S=−2 implies u≤1 and v=0. Generally S=t+2(v−u).

The u sites are exactly the negative doubles of V (there can be no value below −2); they are independent. For each choice of k≤u of them, W_k=V+Σd_z has charge 2+k and norm 36+2t+k+2k². Its half excess is 7+t+k²−5k, at least u since the k chosen −2 turn into +1 and the others remain −2. From these inequalities for all k and the equality case of S:
```
t               −7..−3    −2      −1    0    1    2      3
possible u       0         0,1      1    1    2    3     3,4 .
```
In addition v=0 whenever t≥−2 (use the S equality test). This is a necessary table, not a realizability assertion. At t≤−2 the charge-one minimum 21 excludes positive doubles of V when cost≤32: V−d_s at a positive double would have cost cost(V)−13<21.

### Uniquely decodable positive boards

We use the actual [norm-16 support-product inequality](../unpublished-neighbor-sieve/norm16-packing.md) and [signed +8 partner theorem](2026-12-24-rank38-016-joint-axis-and-frame.md). Here are the counts used below.

* A chosen f-positive p lies in at most 560 orientations: choose four independent neighbours, one from each of four of the seven matching axes (560 choices); a genuine (p,Q) determines f.
* Fixed distinct same-positive sites are nonadjacent and have two whole-graph common neighbours, at least one of which is f-negative. Choose a common negative (≤2); the remaining three neighbours at the first positive complete its slot in C(6,3)2³=160 ways if one only fixes the chosen negative. To obtain the sharper **80**, root instead at this common negative: the two specified positives are then both required in its four-neighbour signature. At that root there are C(5,2)2²=40 choices; two possible roots give 80. Reverse signs to use slot uniqueness.
* Four specified same-positive sites occur in at most two oriented f. In fact if shared by f,g, the support-product inequality gives at least four shared negatives. Each direction can have at most one opposite-signed site on the positive shore of the other: each such site would require all four of its neighbours on its own positive shore to avoid the four already common there, and two such sites would share four neighbours. Thus f·g≥6. If f≠g, ||f−g||²≤20. A neutral field of norm≤24 is unit (a signed double would give, by one d-shift, a charge-one field below 21). Thus signs at shared support agree, f·g≥8, hence exactly 8, the true upper bound for distinct 016 lines. Five common positives force equality of fields: the same argument gives at least four common negatives and dot>8. There is no triangle of distinct pairwise dot +8 directions: if f·g=8 then g and f−g are two distinct dot +8 partners of f and (f−g)·g=−8; the cited partner bound leaves no third. Therefore four fixed positives admit at most two directions.
* Three fixed positives occur in at most 30 oriented f. If they have a common neighbour it cannot be exterior (height≤2), hence is f-negative; an arbitrary one of these common neighbours as root gives ≤8 slot completions. With no common neighbour the six pair centres are all distinct; at least four are f-negatives since the three pairs among the positives span at most two deficiency edges of C8. Choose four centres and reverse the previous bound: 2·C(6,4)=30.

### Actual populations, with no independent reroot factor

Here U_{c,T} means genuine *unit* fields, positive charge c and cost T. Brackets restrict their actual positive sites. A0 is the usual most expensive 016/Hoffman stock (not another free summand). B denotes the true 337 population. Bounds apply to the same selected anchor ledger; no source multiplicity is inferred from a mere formal shell label.

|t|upper bound for M_t|
|--:|:--|
|−7|the old A0 [actual Hoffman and native flag prices](2026-12-24-rank38-costly016-native-three-station-prices.md)|
|−6|0|
|−5|1120 U_{2,26}|
|−4|240 U_{2,28}|
|−3|120 U_{2,30}|
|−2|10 U_{2,32}+120 U_{3,35}|
|−1|60 B; **20 B if no genuine 026**|
|0|3 U_{3,39}[three independent positives]|
|1|2 U_{4,48}[independent positives]|
|2|2 U_{5,61}[independent positives]|
|3|U_{2,30}[four independent positives]|

Proof. For t≤−3, V is unit, with h=7+t positive singles, all but at most one on f-positive sites (the exceptional one requires b's other positive). At −7 the negative 22-set is Hoffman. At −6 a unit 224 would have one positive x. The eight negative neighbours of x each need one negative neighbour; all negatives away from x need zero negative neighbours. Hence the eight neighbours comprise four complete matched axes at x. The other fifteen negative sites must be far from x and avoid these eight neighbours. A far site has two parents on distinct axes; there are only C(3,2)·4=12 such sites on the three unused axes (every parent pair has at most one common neighbour besides x). The next three rows now use respectively two choices of one positive, three choices of a pair, four choices of a triple in V with preceding prices. In any case f,V recover b,p.

At −2,u=0 the support equality puts the other positive x in Z; the five positive singles of unit V include four f-positives, giving at most 5·2 possibilities. For u=1, W_1 has norm 35 and its entire half excess is taken by the sole positive z; it is true unit 335. This recovers z,V; at least three of V's four positive singles are f-positive. The bound is 4·30.

At −1, W_1 has norm 37 and half excess two, one already at z. A further negative double would need neighbour sum +2 (charge three at −2), impossible with only one positive unit; so W_1 is unit 337. There are two candidates for z. If V has no positive double, at least four of its five positives belong to f, giving at most 10 directions. Otherwise its single positive double and two positive singles lie in f (the double requires b's only spare positive); these give ≤30 directions. A positive double can occur only at a neighbour of z (since W_1 is unit), and then yields a second W_1-positive adjacent to z. When 026 is absent both ends of every 337 are eligible and its positives nonadjacent, so this exception disappears.

At zero, u=1,v=0 and S=−2. Write z for the unique negative in R. The four old positive neighbours of z are b-zero (all old negatives are independent; p misses z; x∈Z sees no signed sites). Their V entries are +1. Its only b-negative neighbours are the two common H with p, at which V=0. Every other neighbour of z is outside P and N, misses p (the two common neighbours are exhausted), and sees neither a nonzero b entry nor a d_p correction: x also misses z. Thus V has precisely these four +1 entries on N(z), the other ten entries all zero there. Away from z V is unit, with six positives (five in P, plus x). It follows that W_1=V+d_z is genuine unit 339, with positive set z,x and the remaining y∈P, all independent. Given actual W_1 and designated z, the four zero neighbours of z are precisely its genuine four f-positive neighbours, so the signed slot at z reconstructs f; then V and p,b are determined. Thus the price divides neither by sign nor by root count: at most three possible z per W_1.

At t=1,2 take k=u=2,3. W_k spends all its half excess on precisely the chosen k positive sites, independent. Hence it is respectively a true unit 448 or 561, and knowing the full set of positive sites recovers V uniquely. If V has no positive double, it has six positives of which at least five must be f-positive; any two possible f share at least four, so there are at most two by the no-+8-triangle argument. If there is a positive double, its site and all three remaining positive singles are f-positive, also giving at most two. At t=3 the complementary K has norm30; all its half excess four is spent on the four positives Q, hence it is unit with those four independent positives. Three of Q have at most one common neighbour (two common neighbours would themselves have three common neighbours); p, the frozen anchor and b are recovered.

The angle strata are disjoint but shell reserves need not be. In particular t=−3 and t=3 both use true unit 230: if aggregated with only one U_{2,30} coordinate the safe coefficient is 121, not 120 or 1. The B population used at t=−1 is the existing B. Stocks already appearing in a short-edge or other comparison inequality are the same physical variables, unless a separate injective disjointness argument is provided.

### Exact rank-38 folded input populations

In the original 138-coordinate atlas with atoms as in the [native three-site price](2026-12-24-rank38-costly016-native-three-station-prices.md), independent triples and pairs have respectively 98406 and 4158 physical flags. The three double-transfer populations have these **exact** counts:
```
U_{3,39}[3 independent positives] = 98406 (344 atom1022 − 343 atom1023);
U_{4,48}[2 independent positives] = 4158 ·344 atom261;
U_{5,61}[3 independent positives] = 98406·344 atom1284.
```
The flags use the full positive half-excess at these norms, so the field is unit with exactly the displayed sites as positives. The first centered norm is isotropic (9·39−11·9=252), the next two are not. For U_{2,30}[four independent positives], the same argument with three marked positives gives an upper bound 98406·344 atom885/4 (four independent triples per eligible K); not an equality for the unqualified raw triple. The canonical folded triples are (−6,72,2,2,2), (−4,50,2,2,2), (−7,85,2,2,2) for 339,561,230; the 448 pair is (−5,59,2,2).

### Scope of numerical effect

Replacing the ordinary K36 shell by the actual three-independent-positive 339 population is a real inverse-image restriction, not a whole-rank contradiction. As a non-certifying continuous feasibility diagnostic, on one previous no-018/no-026 minimum-demand corner the three caps for t=0,1,2 are approximately 526176,359777,0. The third population is not zero throughout that near-optimal slice: a separate numerical maximization with the old demand within 0.001 of its minimum gives roughly 229504 *fields* of type 561 as its relaxed optimum. These numbers describe a relaxation, not an actual graph and not a new rigorous lower/upper bound. The same-domain lower bounds of 27102 and 48616 for E24+M and E26+M have not been met by an upper bound.

### Independent arithmetic

```python
import sys,gzip,json
from fractions import Fraction as F
from itertools import combinations
M=[53,77,83,106,154,166,169,212]
A=[[a>>i&1 for a in M] for i in range(8)]
for rows in (A,list(zip(*A))):
 assert all(sum(row)==4 for row in rows)
 D=lambda i,j:sum(x*y for x,y in zip(rows[i],rows[j]))
 assert all(D(i,j) in (1,2) for i,j in combinations(range(8),2))
 assert all(sum(D(i,j)==1 for i,j in combinations(tri,2))<=2 for tri in combinations(range(8),3))
 assert all(sum(D(i,j)==1 for j in range(8) if j!=i)==2 for i in range(8))
tab=[]
for t in range(-7,4):
 pairs=[(u,v) for u in range(5) for v in range(2)
           if u+v<=4 and t+2*(v-u)<=-2
           and (t+2*(v-u)!=-2 or (u<=1 and v==0))
           and all(7+t+k*k-5*k>=u for k in range(u+1))]
 if t>=-2:assert all(v==0 for u,v in pairs)
 tab.append(sorted(set(u for u,v in pairs)))
assert tab==[[0]]*5+[[0,1],[1],[1],[2],[3],[3,4]],tab
def solve(m,y):
 t=[[F(x)for x in row]+[F(y[i])]for i,row in enumerate(m)]
 for j in range(len(t)):
  i=next(i for i in range(j,len(t))if t[i][j]);t[i],t[j]=t[j],t[i]
  d=t[j][j];t[j]=[x/d for x in t[j]]
  for i in range(len(t)):
   if i!=j:
    u=t[i][j];t[i]=[x-u*y for x,y in zip(t[i],t[j])]
 return [row[-1]for row in t]
def fold(E,a,c,vals):
 m=[[1,1,1,-9]]+[[3 if i==j else -E[i][j] for j in range(3)]+[1] for i in range(3)]
 z=solve(m,[a,*vals]);sh=[-(x.numerator//x.denominator)for x in z]
 n,h=sh[:3],sh[3];A=a+sum(n)
 dt=23*sum(x*x for x in n)+2*sum(n[i]*(7*vals[i]+2*a) for i in range(3))
 dt+=2*sum(n[i]*n[j]*(2-7*E[i][j])for i in range(3)for j in range(i))
 return (A-9*h,c+dt-22*A*h+99*h*h,*(vals[i]+3*n[i]-sum(E[i][j]*n[j]for j in range(3))+h for i in range(3)))


def fold2(E,a,c,v):
 m=[[1,1,-9]]+[[3 if i==j else -E for j in range(2)]+[1]for i in range(2)]
 z=solve(m,[a,*v]);sh=[-(x.numerator//x.denominator)for x in z];n,h=sh[:2],sh[2];A=a+sum(n)
 dt=23*sum(x*x for x in n)+2*sum(n[i]*(7*v[i]+2*a)for i in range(2))+2*n[0]*n[1]*(2-7*E)
 return (A-9*h,c+dt-22*A*h+99*h*h,*(v[i]+3*n[i]-E*n[1-i]+h for i in range(2)))

out=[]
for j,c,T,key,idx,kind in [(3,3,39,(-6,72,2,2,2),1022,'T0'),(2,4,48,(-5,59,2,2),261,0),
          (3,5,61,(-4,50,2,2,2),1284,'T0'),(3,2,30,(-7,85,2,2,2),885,'T0')]:
 y=min((fold([[0]*3 for _ in range(3)],s*c,T,[s]*3) if j==3 else fold2(0,s*c,T,[s]*2)) for s in (-1,1))
 assert y==key
 if len(sys.argv)>1:
  raw=json.load(gzip.open(sys.argv[1]))['raw']
  assert raw[idx]==[kind,'W',list(key)]
  if idx==1022:assert raw[1023]==[kind,'C',list(key)]
 out.append(idx)
print('PASS: both C8 shores, eleven angle rows, four native folded incidence prices',out)
```

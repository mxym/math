# A genuine 230 pays at most two distinct three-field 125 clusters in the whole fourth branch

Zhang, Yongxian

Assume the two rank-38 fourth supports with genuine 125,230 and no 018,026; 228 need not be absent. The [fixed positive matching theorem](https://github.com/mxym/math/commit/53ae1155ce0a454783b0eac75854b4334a397b9c) classifies the actual three-source fibers of genuine 125s through a two-edge matching X. A fiber of size three has one Fano pair and one distinguished complementary genuine 230 payment W. Here **the same physical W permits only one physical Fano line in the entire graph and at most two such X**. Thus the total number of three-field fibers is at most 2 V_0, where V_0 counts genuine 230s with independent positive shore (fields, not rooted flags). This is a cross-X capacity, not a proof that two uses can occur or a whole-support contradiction. A second use is not ruled out by the certificate.

## The Fano and three private positive triples are recovered from W

Use S for the Fano support and B for its fifteen blind points. The preceding theorem gives exactly six negative W sites on S and twelve on B. Indeed (A1_S)=2·1_S−2·1_B+2·1 gives W·1_B=3(W·1_S)+6=−12. All B1 blind sites are W negative and the other three blind sites are zero. Thus S∪B contains 18 actual negative sites of W. Two Fano lines supporting W would have to overlap their corresponding S∪B masks on at least 18+18−26=10 sites. In the [no-026 physical Fano contact table](../2026-12-21-fano-endpoint-injections/no026-fano-small.md), after the [global orthogonal exclusion](../2026-12-24-no-orthogonal-fano/), the light contact has |S∩S'|=2, |B∩S'|=|S∩B'|=2 and |B∩B'|=2; heavy contact has 4,0,0,0. The mask intersections are therefore 8 or 4, never ten. This proves full-line uniqueness, allowing the unavoidable sign reversal. Fix a sign henceforth.

The private positive triples of the first two 125s are P,N, the three W-negative sites in the positive and negative Fano shores respectively. The third private triple I consists of the three blind W-zero sites. Write p,n for the other four sites on each Fano shore and i for the other twelve blind sites. At any admissible X, the single-neighbor layer B1 equals the symmetric difference supp(f) △ supp(W): on B1 exactly one of these fields is supported, on the six private Fano points both are supported, and elsewhere neither. In particular all candidate X have exactly the **same B1, of size 32**. It contains p,n,i and exactly twelve Fano-bright sites. Split the latter into C, the four positive W sites, and M, the other eight (these are W-negative). The common selected negative in each original source is isolated since it sees only one X neighbor and just one private positive at its Fano-bright positive/negative label. Thus C is independent (so W counts toward V_0) and sees no B2 site for any of these X. For every source the B1 negative sets are, in order, n∪C, p∪C, M. All remaining points are bright; X and B2 are bright since X sees a Fano neighbor while B2 sees no blind point *at itself*, i.e. B2 contains no Fano blind or supported site. The latter is exactly the preceding theorem's forced k=0.

## Different X have disjoint matching endpoints and disjoint two-neighbor layers

For two different candidate X,X' put L=X△X'. Since (3I−A)1_X is odd precisely on the same B1, (I+A)1_L vanishes modulo two. Let m=|L|≤8. Every inside vertex has odd internal degree and every outside vertex has even L-degree t. If e is the number of internal edges and w=sum_inside binom(deg_L,2), the SRG pair count yields
    14m−2e = sum_out t ≤ 2 sum_out binom(t,2)
            = 2(2 binom(m,2)−e−w).
Consequently m≥8, and equality forces w=0 and every outside t equal to 0 or 2. L consists of four disjoint edges; the two X are disjoint and mutually anticomplete. A two-neighbor site for X cannot be in X' or have even one neighbor in X'. Thus B2(X) misses X' and the B2 layers for distinct keys are disjoint.

Write b_j(v)=deg_{B2(X_j)}(v). For v outside X_j with h_j=deg_{X_j}(v), counting (A²1_Xj)(v) gives deg_B1(v)=8−2h_j−2b_j. Hence the b_j agree at sites in the common B1 or blind to all X_j. On a site of B2(X_j) the other b_k equal b_j+2 since there h_j=2 and h_k=0. A site of X_j has five neighbors in B2(X_j), no neighbors in the other B2 sets (by the preceding parity argument), and just its mate among all X. These facts do not suppose that any two candidates are isomorphic.

## Eleven physical classes and an exact obstruction to three keys

It suffices to test three different keys, choosing any three if there are more. Label the following classes by this order, with their masses shown for r=3:
```
P,N,I          3,3,3        private triples; Fano+, Fano−, blind
p,n,i          4,4,12       other Fano+, Fano−, blind sites
C,M            4,8          common bright B1 sites
D              16           remaining bright sites
X,H            12,30        unions of the r endpoint sets and r B2 sets
```
The general mass of D is 58−14r. All 70 bright points are accounted for and the classes are disjoint. The Fano-color degree rows into (Fano+,Fano−,blind,bright) are respectively (0,4,0,10), (4,0,0,10), (0,0,0,14), (1,1,3,9): these follow from the bipartite Fano support, the two Hoffman endpoints, and ordinary degrees. A Hoffman 22-coclique has exactly four neighbors at each exterior station.

Here are the full local-column rules used in the standard-library checker. At a class T vertex v enumerate its numbers pp,nn,ff of neighbors in P,N,I, from zero to three, with complementary counts in p,n,i fixed by its four-color row. For a distinguished source index choose h=deg_Xj and b=b_j with the other r−1 values h',b', as follows:
* for T=P,N,I,D use (0,b; 0,b), 0≤b≤4; for P,N,I specifically b≤2 by the five-positive neighbor count;
* for T=p,n,i,C,M use (1,b; 1,b), 0≤b≤3, with b=0 on C;
* for T=X take j to be the owner and use (1,5; 0,0);
* for T=H take its owner and use (2,b; 0,b+2), 0≤b≤2 since an H site is negative of negative degree at most two in the owner's fields.

For the owner's three fields, their respective signs at v are
```
y1 = [T in {X,P}]−[T in {H,C,n}]
y2 = [T in {X,N}]−[T in {H,C,p}]
y3 = [T in {X,I}]−[T in {H,M}].
```
The individual equations AY=−4Y−2 now determine the bright neighbor counts in C and M:
```
c = h+pp−b−deg_n+4y1+2 = h+nn−b−deg_p+4y2+2,
m = h+ff−b+4y3+2.
```
Neighbors in the whole endpoint and B2 unions number h+(r−1)h' and b+(r−1)b'; the remaining bright count is deg_D. Every class count is nonnegative and within its size minus one for the current vertex's own class. For an endpoint impose pp=nn=ff=0 and c=1,m=2: its B1 negative sets have two selected neighbors per field; it sees one site in p and one in n because it is Fano-bright. It sees no residual bright D because its nine bright neighbors are thereby accounted for by mate, five B2 and three bright B1. Finally insist on deg_B1=8−2h−2b outside its owner's X and deg_B1=8 at X. These are necessary tests; no type asserted realizable.

There are 122 allowed (own class, local row) types for r=3. Each actual site contributes one such column. The first 11 equalities give class populations. The next 55 are edge handshakes between all pairs of different classes. For each unordered class pair a,b, including equality, count ordered common-neighbor witnesses: with d the neighbor-count vector and s the class-size vector,
```
sum_v (d_a(v)(d_b(v)−[a=b]) + [v in a] d_b(v))
     = 2 s_a (s_b−[a=b]).
```
The edge term restores the debit for adjacent pairs. These 66 rows bring the total to 132. The explicit stored integer price on these rows evaluates nonnegatively on **every one** of the 122 columns, but gives −8991 on the required margins. No such three keys can occur. No numerical solver is involved in replay.

Run `python3 -IB verify.py`. Two-key multiplicity is not known to occur. Taking complements, independent coclique directions, or using one W to pay an unrelated primitive configuration does not grant extra independent sums from this theorem.

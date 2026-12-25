# Actual same-direction norm-26 pressure in rank 38: restored full-domain prices and the 121 eight-pack

Zhang, Yongxian

Use **unoriented** real axes for D=G016/2, L=G024/2 and T=true signed-unit 026/2 (one axis per pair of opposite directed fields); g=G121 and B=G337 count the positive-charge fields **once**. The [physical centered norm-26 pool](../2026-12-24-rank38-projective26-pool.md) has M=T+4g+B axes: the raw neutral cost-26 fields and the centered positive-charge 337's, counted projectively. A 337 center is of the form b+1/3 and cannot coincide with a neutral integral axis. Opposites from positive and negative charge are already identified once. A nonunit neutral 026 has one double or opposite doubles, never a true line. All have the same nonzero squared residue 5 in the original square-determinant six-space. There are exactly 8,428 antipodal norm-5 directions. Several *different real* axes can occupy one direction.

### Universal prices and their scope

Throughout rank 38, with **no absent marking or sector**:
```
M+100D+300L ≥ 9,822;       M+300D+1000L ≥ 11,301.
```
More sharply **if M≤8428**, then D+3L≥18; if in addition L=0, then D≥185, and if D=0, then L≥25. The condition M≤8428 is necessary, not sufficient, for there to be no repeated directions. None of these is a global contradiction. In fact each of the last three prices extends to every M at its stated shelf scope: the checker reports the positive rational p and constant v in `target+p(M−8428)≥v` for target D+3L, D, or L, respectively. These give lower costs for each permitted excess beyond the nominal direction count.

The first two new exact 221-coordinate witnesses have respectively 93/21 and 87/26 strictly positive / signed equality rows, using only the existing **unrestricted** physical row library and global colored identities. The three other witnesses have 84/40, 85/54 and 74/67 terms, including one positive coefficient p for the illustrative bound 8428−M. The verifier removes that row, so exactly the restored price above holds without assuming M≤8428. When only L=0 all 024 boxes and the 018 angle yielding an 024 vanish; similarly, only when D=0 are the 016/016 pairs, genuinely mixed pairs and 016 boxes set to zero. The two short shells cannot contain multisite-doubled axes: for s≤24 a doubled coordinate lets a station shift drop to absolute charge one at cost s+23−28≤19, below the absolute minimum 21.

### Dropping two more absences from the 11,363 threshold

Only **D=L=0** is needed to force M≥11,363. The sharper bound is
```
T+p_B B+p_g g ≥ v
v   =17043030408951412186725264/1499974574601887852605,
p_B =1441799156983566824181/1499974574601887852605 (less than 1),
p_g =5684922182669037829894/1499974574601887852605 (less than 4).
```
So M≥v+(1−p_B)B+(4−p_g)g. **Proof:** in [the preceding T price](https://github.com/mxym/math/commit/2c975824da638a135d7771a00c023a5ddd717edb) remove precisely the two signed zero rows for B and g and move their original forms with the displayed costs to the objective. Every one of the 110 remaining rows is valid assuming only D=L=0; the code starts with the unrestricted rank-38 cone, registers only those two absence families, and checks the equality in all 221 coordinates. Hence at least 2,935 unordered same-direction physical pairs exist on this larger face. These can involve charged or nonunit axes: only when g=B=0 is this a mandatory count entirely among true 026 axes. The 32,100 trimmed-slot repeat certificate of the preceding work was stated for its four-absence face and is not being asserted here.

### Which of those pairs already belong to a 121?

A true 121 u has a unique positive graph edge ab, three isolated positive darks C, a reflection mate u′=d_a+d_b−u with the other three positive darks C′, and d_i=(3I−A)e_i. Their six darks induce K3,3 minus a perfect matching; a,b miss all six. This is the proved [121 geometry](../2026-12-24-121-triangle-dark-nine/README.md). The [nonunit 026 inverse](https://github.com/mxym/math/commit/5f21abfdbdc2d6eb9e20c8302c4f9a57eabd22f2) gives six one-double and two double-double unoriented axes per reflection pair. Explicitly, oriented to one common original residue, the eight vectors are
```
d_i−u       for i=a,b or i∈C;
u′−d_j      for j∈C′.
```
Their pairwise differences are zero-residue neutral sums of station vectors with total station coefficient zero, hence native. The two central lines have two opposite doubles, the six others a unique double; the pivot inverse of the cited theorem identifies exactly this reflection pair, with the two possible endpoint pivots identifying the same central lines. Thus eight *distinct* members form one block, and different blocks have no common member. There are g/2 blocks, not g; no block uses a true 026 or a 337 center.

For each same-direction pair orient both axes to the same residue; set r=||x−y||²/2. In every eight-pack the 28 internal unordered pairs have exactly
```
r=21 : 18;         r=28 : 7;         r=35 : 3.
```
Indeed inside the first five there are nine nonedges and the one edge ab; inside the last three all pairs are nonedges. Six more cross differences reduce to differences d_i−d_j at nonadjacent stations. Each nonadjacent difference has norm 42, the adjacent one has norm 56. For the nine remaining differences use d_i+d_j−d_a−d_b with i∈C and j∈C′. Its square is 70−14A_ij, and six of these pairs are edges. All eighteen r21 differences have an entry of absolute value three; the ab difference at r28 has a four, and the three r35 differences have a three. Those native axes are *unavailable* as differences of any pair of true unit 026 fields. The six other r28 differences are not declared to be unavailable. Distinct internal **pairs** need not use distinct difference axes; subtracting their counts from an inventory of axes would be erroneous.

Define a cross-block pair to include any two axes in different 121 blocks, one block axis and one singleton, or two singletons (all true 026s and charged 337s are singletons). In every rank-38 candidate the number of same-direction pairs is at least
```
14g + beta(T+B+g/2, 8428),
```
where beta(n,k) is the minimum of the sum of binomial(m_i,2) over k bins of total n, i.e. k·binomial(floor(n/k),2)+(n mod k)·floor(n/k). Compress each block to one representative, retain all singletons, and count same-bin pairs of the representatives to obtain the second term. All these are cross-block; internal pairs give the separate 14g. More precisely the internal contributions by radius are 9g, 7g/2, 3g/2. On the two-absence face this forces at least max(0,ceil(v−8428+(1−p_B)B−(p_g−1/2)g)) true cross-block coincidences even without knowing the detailed bin occupancies. These are not necessarily true–true coincidences unless B=g=0.

### What can cover the genuinely unit–unit excess?

On the four-absence face of the preceding paper all 2,935 pairs are true unit pairs. Separate native half squared differences r=14,21,28 from r=35,42. Let τ be the smallest number of true lines whose removal kills all the first three sorts of edges. In a single remaining bin three distinct oriented neutral fields with all their r≥35 would have sum of square 234−2Σr≤24, nonzero residue 3v and even norm 24 modulo 14. The sum would therefore be an actual neutral 024, since square ten is below the minimum. This is impossible even if there are charged 335 fields elsewhere: all three summands are neutral. Thus every remaining bin has at most two lines. Each double bin pays one ordinary neutral sum of norm 34 or 20 (respectively r35 or 42), entries of absolute value at most two, with direction fixed by multiplication by 2 on the input norm-5 residue. Distinct double bins cannot pay the same projective sum. If U is the number of norm-5 bins actually carrying at least one of these eligible sums at doubled residue, then
```
τ + U ≥ T−8428 ≥ 2935.
```
Here the native differences for τ must have **all 99 coordinates of magnitude at most two**; for example none of the 4,158 nonadjacent station differences at norm 42 or the 693 adjacent station differences at norm 56 qualify. Those station axes are individually distinct up to sign because the unique entries of largest magnitude identify their marked pair. The ordinary 020/034 axis inventories can be further cut by their actual doubled-residue directions; an upper bound small enough to contradict this inequality is not known. The scope of this τ bound is unit pairs with no 024, not the whole mixed pool.

**Replay:** `python3 -I verify.py ATLAS_DIR SMALL_SHELVES_VERIFY_PY PRIOR_T_JSON`. Use the same two SHA-pinned atlas files and Git-blob-pinned row generator as [before](../2026-12-24-rank38-global-small-shelf-prices/); PRIOR_T_JSON is the T.json of commit 2c975824da638a135d7771a00c023a5ddd717edb. The ASCII archive contains only the five exact JSON witnesses compressed with standard gzip/base64. The standard-library checker also rebuilds the physical eight-station Gram and the counts of forbidden native difference types.


# Three common vertices of two actual equitable 33-sets

Zhang, Yongxian

Let T,U be distinct equitable 33-sets in a putative SRG(99,14,1,2), each with induced degree 2 and exterior degree 6. If |T∩U|=3, **their three common vertices never induce a two-edge path**, without rank or support assumptions. On the selected rank-42 three-type face below, actual 333 pairs meeting in exactly three vertices with *one* edge are restricted to **at most 2S different total indicator vectors**, or **at most 32S unordered pairs**, in the whole graph. In particular they do not occur at all when S=0. Independent three-sets remain possible; triangle three-sets are the complement pairs of the [triangle-reflection result](https://github.com/mxym/math/commit/12508b26d2f0423af1b72cf14616d0aec8c7c308).

Put d_x=3e_x−1_{N(x)}, a charge-one field of squared norm 23; for any charge-a field g, its coordinate sum is −11a and g·d_x=7g_x+2a. The field t=−1_T has charge 3; similarly u=−1_U. Write K=T∩U, and e for the number of graph edges in K. The field
```
 v = Σ_{x∈K} d_x + t+u+1
```
has charge zero, squared norm 42−14e, and coordinate 2−deg_K(x) on K. (Equivalently (3I−A)1_K=Σd_x.) A two-edge path would give a zero-sum integral −4 eigenvector of norm 14. Such a field is ±1 on two Fano shores of seven and zero elsewhere: each shore point has at least four opposite neighbors, the 7·binom(4,2)=42 common-neighbor incidences already use the complete quota 2·binom(7,2). For completeness if any entry had absolute value at least two, the opposite mass would be at least eight by the eigen-equation, whereas each sign mass is at most seven by the integral norm-14 and zero sum. In particular all common neighbors of two same-shore points are on the other shore. The two ends of the path would be +1 but their common middle point has value zero, a contradiction.

## A genuine additional 123 for every one-edge pair

Now K contains one edge xy and an isolated point s. Define
```
 w = 1_T+1_U−1−d_x−d_y .
```
It has charge 1, norm 23, and w(x)=w(y)=−1, w(s)=1. The norm also follows from w=d_s−v and v(s)=2. In particular w is not any of the 99 original d_z: no original field has an entry +1. At every other point z the formula is w(z)=1_T(z)+1_U(z)−1+|N(z)∩{x,y}|. Since xy has one common neighbor, there are no entries below −1 and, apart from the indicated values on K, at most one entry +2 (at the triangle tip). Thus using its mass and norm it is one of:

* six +1, seventeen −1;
* one +2, three +1, sixteen −1.

In the second case at the tip z, f=w−d_z has squared norm 23+23−2(7·2+2)=14 and charge zero, so is a Fano. We have f(z)=−1, f(x)=f(y)=0, hence
```
 (1_T+1_U−1)·f = (w+d_x+d_y)·f = 14−7 = 7.
```
On the [specified rank-42 face](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd) every true 333 is orthogonal to the Fano, if there is one (the two shores each meet it in k=2 or k=3). The second case is therefore impossible on this face. The path exclusion above did not need this orthogonality.

Use the exact face normalization: selected unit support contained in `{026,228,230}`, hence raw 016,018,020,024,121,125,127,226,337 absent, and universal 224 excluded. Write B=N014 (0 or 2), and S=G123−99−7B as in the [signed ledger](https://github.com/mxym/math/commit/6ad3a9280a5985dbae804b68117bade9b9cf786c). The 7B distinct Fano shifts d_z+f, f(z)=−1, have +2 precisely at z; the 99 originals d_z have +3. Hence the number of remaining all-unit 123 fields is at most S.

For such a w let P,Q be the positive and negative sets of sizes 6,17, and write e_P,e_Q for the internal edge counts. A positive x has 6+deg_P(x) negative neighbors; a negative y has 2+deg_Q(y) positive neighbors, by Aw=−4w−2. Equating the edge counts gives e_Q=e_P+1. Count positive pairs with a negative common neighbor, using at most one witness for an edge and at most two for a nonedge:
```
 17+4e_Q+Σ_{y∈Q}binom(deg_Q(y),2)
 = Σ_{y∈Q}binom(2+deg_Q(y),2) ≤ 30−e_P .
```
Thus 5e_P+Σbinom(deg_Q(y),2)≤9, so e_P≤1, e_Q≤2. The witness edge xy must be one of these at most two real edges. For each such choice the total indicator 1_T+1_U=w+d_x+d_y+1 is fixed; thus there are ≤2S possible sums. This is not yet a count of the pairs.

## A physical rank bound for the number of decompositions of each sum

Fix a total indicator with |K|=3. Write W for the 36 points outside T∪U and Z=K∪W for the 39 points where the alternatives in a splitting agree. The field g=1_K−1_W has charge 3. Its eigen-equation Ag=−4g−6 gives the number of edges K–W as 30+2e and the number in W as 51+e. Thus Z has 81+4e edges. Let H=(3I−A+J/9)[Z,Z]. It is positive semidefinite; tr H=364/3 and
```
 tr(H²)=351+26+169/9+(14/9)(81+4e).
```
By Cauchy rank(H)≥ceil((tr H)²/tr(H²)). This gives rank≥28 at e=1, and ≥29 at e=0. The real −4 eigenspace on 99 stations has dimension 44; the subspace vanishing on Z has dimension 44−rank(H). This is at most 16 at e=1, 15 at e=0.

Each unordered splitting gives a half-difference v=(1_T−1_U)/2 supported on the other 60 stations. For two different splittings their cross-intersections are j and 36−j. Both are at most 20 on this face, so j=16,17,18,19,20. The paired residues of T and U are antipodal since |T∩U|=3. Thus the same four-sector Gram computation as in the [reflection proof](https://github.com/mxym/math/commit/12508b26d2f0423af1b72cf14616d0aec8c7c308) applies *without assuming that the common set is a triangle*: Gram=14I+Z₀BZ₀ᵗ and its least eigenvalue is at least 14−3m/4 for any m representatives. It is positive for m≤18. Taking d+1 representatives would contradict the dimension d just proved. This gives ≤16 splittings per one-edge sum, hence ≤32S unordered pairs in total, and ≤15 splittings per independent-three sum. There is no upper bound here on how many different independent-three sums actually occur.
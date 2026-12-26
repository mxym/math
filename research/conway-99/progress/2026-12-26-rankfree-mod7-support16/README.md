# Whole-graph short mod-seven eigenfields: no weight 13, and a nonisotropic integral −4 reduction has weight at least 16

Zhang, Yongxian

Let A be the adjacency matrix of any SRG(99,14,1,2). All statements except the last application are **rank-free**. Let 0≠h∈F₇^99 satisfy Ah=3h. Its weight is its number of nonzero physical coordinates; nonisotropic means h·h≠0 in F₇. An integral −4 lift means an integral H satisfying AH=−4H and H mod 7 equal to h. The dot product for lifting is the physical 99-coordinate dot product. We prove:

* There are no such modular eigenfields on fewer than 12 sites or on exactly 13 sites.
* On 12 sites every h is, up to F₇-scaling, the reduction of the difference of two disjoint anticomplete triangular prisms. None can have an integral −4 lift.
* The only possible weights ≤15 with an integral −4 lift are **14 sites, seven +c and seven −c**. Such a field is isotropic. In particular every nonisotropic reduction of an integral −4 field needs **at least 16 sites**.
* More precisely, before requiring this last lift, the only other patterns allowed by the covering test are weight 14 with six +1, six −1, one +2 and one −2, and weight 15 with six +1, eight −1 and one +2, up to scaling. If realized, these patterns lift exactly to integer +3 eigenvectors, not −4 eigenvectors. No pattern is claimed to be realized.

## 1. Exhaustive color and local bounds

Write S=supp(h), s=|S|, n_a=|{p:h(p)=a}| for a=1,…,6. Summing the eigenrelation gives (14−3)Σh=0, hence Σa n_a=0 mod 7. Enumerate all nonnegative six-tuples with that congruence and Σn=s, keeping their lexicographic representatives modulo multiplication by F₇*. No projective color or orientation is lost.

At p∈S let d_p be its number of neighbors in S. At z∉S write k_z for the same count. We have d_p≥1, k_z≠1. Counting all common neighbors of p and S minus p gives
```
Σ_{z∼p, outside}(k_z−2) + Σ_{q∼p, inside}(d_q−1) = 2s−16.
```
Both sums are nonnegative. In particular d_p≤2s−15 by applying this identity at any of its inside neighbors. At least 30−2s−d_p+Σ_{q∼p,inside}(d_q−1) of its exterior neighbors have k_z=2. Each sees a second field value necessarily opposite to h(p), and each such opposite vertex has at most two common neighbors with p. Hence that expression is ≤2n_{−h(p)}. Summing gives, with M=Σ_a n_a n_−a,
```
2M ≥ s(30−2s)+Σ_p d_p(d_p−2).
```
For each inside color a enumerate all possible six-color neighbor profiles q, using class capacities (exclude the center itself), 1≤Σq≤min(14,2s−15) and Σ_j j q_j=3a mod 7. Iterate the above local conditions using the minimum still-possible degree in each neighboring color, and consistency that an edge from a to j requires at least one candidate j-row seeing a. All true rows survive each iteration. The function d(d−2) increases on integers d≥1. This alone excludes every profile below 12, as in [the earlier graph-field support bound](../2026-12-25-rank42-n412-global-022-angular-frame/).

## 2. Exact full-graph row-cover contradictions

For each surviving histogram let m_(a,q) be the number of stations of inside color a and profile q; use a separate outside color 0 and enumerate **every** q≤n with Σq≤14 and Σ_j j q_j=0 mod 7 there. All are nonnegative; the rows with q=0 are included. Write summation over all rows with multiplicities m. The exact system is:
1. The different center colors occur n_a times inside and 99−s times outside.
2. Σ q_i=14n_i for every nonempty inside color.
3. Σ_{a=i}q_j=Σ_{a=j}q_i for distinct i,j.
4. For i≠j, Σ q_i q_j + Σ_{a=i}q_j = 2n_i n_j. For i=j, Σ q_i(q_i−1)+Σ_{a=i}q_i=2n_i(n_i−1). Indeed a distinct pair has precisely 2 common neighbors minus its adjacency.

Write this system E m=b. Each integer price vector y in the two JSON price files is checked on **every generated candidate column** to satisfy Eᵀy≤0, but bᵀy>0, an exact contradiction even allowing nonnegative real multiplicities. No LP or floating-point solver is used by the checker. The full verification is:

|s|canonical six-tuples|after local sieve|strict integer contradictions|remaining tuples|
|---:|---:|---:|---:|---:|
|12|154|5|4|1|
|13|204|36|36|0|
|14|283|193|191|2|
|15|371|364|363|1|

For s=1,…,11 the complete canonical counts are 0,1,2,4,6,14,19,33,49,75,104 and none survive the local sieve. Across the remaining four weights the verifier checks all **594** integer prices against **183,842** local row columns. The smallest positive priced RHS is 1. This omits no color pattern and does not identify feasibility of the four survivors with existence.

## 3. The integral lift is rigid

After multiplication by a nonzero scalar, the four surviving histograms have ordinary integer representatives w:
```
s=12: six +1, six −1,                 ||w||²=12
s=14: seven +1, seven −1,             ||w||²=14
s=14: six +1, six −1, one +2, one −2, ||w||²=20
s=15: six +1, eight −1, one +2,       ||w||²=18.
```
All sum to zero over the integers. On the sum-zero space A²+A=12I. Therefore z=(A+4I)w/7 is the orthogonal projection to the +3 eigenspace and w−z that to the −4 eigenspace. **Both are integral**: (A+4I)w≡0 mod 7 from the given eigenrelation. They are neutral since w is neutral.

Every nonzero integral +3 eigenfield has squared norm at least 12. Indeed at norm ≤10 its positive and negative masses are equal and at most five. An entry of absolute value ≥2 would need at least six units of its own sign in its neighbors, impossible. With unit entries each same-sign induced graph has minimum degree three and at most five vertices. Four vertices would force a clique; with five, a degree-four vertex has a matching among its neighbors, giving another vertex degree at most two, whereas 3-regular on five is impossible. The smaller sizes are immediate. Squared norm of a neutral integer vector is even.

Every nonzero integral −4 eigenfield has squared norm at least 14. At norm ≤12 both signed masses are at most six; an entry of magnitude ≥2 would need opposite mass at least eight. With m≤6 units on each shore, every vertex needs at least four opposite neighbors. Counting pairs on one shore through the other gives 6m ≤ 2 binom(m,2), impossible for 1≤m≤6. Thus a nonzero pair of projections would cost at least 26, exceeding all four candidate squares. Consequently **w itself** is a pure real +3 or −4 eigenvector.

At weight 12 it is +3. Each shore has six sites with minimum internal degree three. A vertex of degree five contradicts the matching on its neighborhood; for degree four each of its four neighbors would also need the remaining sixth vertex as neighbor, giving the center and that sixth vertex four common neighbors. Thus each shore is cubic. Its complement is a six-cycle or two triangles: the latter gives the forbidden K_3,3, whose two same-shore sites have three common neighbors, and the former gives a triangular prism. Both shores have no cross edges since their degree three already accounts for the full eigenvalue. Conversely the anticomplete-prism difference is known to be a true +3 field by its Rayleigh equality; only the necessity is needed here.

In both mixed ±2 cases, suppose w were −4. Its positive double must see the entire available opposite mass eight. At any other positive unit, its negative neighbors are then also neighbors of the positive double; the two positive sites have at most two common neighbors. At most one negative site is doubled, so their combined negative mass is at most three, contradicting the required opposite mass at least four. Thus the mixed patterns are +3. A +3 integer vector w of squared norm 12,18 or 20 cannot reduce to a scalar multiple of an integral −4 eigenvector H: orthogonality would give 0=w·H≡c w·w (mod 7), false for c≠0. The remaining balanced 14-site pattern has square 14, hence isotropic modulo 7 regardless of the real eigenspace. This proves all claims.

## 4. Actual rank-42 application

On the [N412, unique-extra-123 endpoint](../2026-12-25-rank42-n412-global-022-angular-frame/) the 99×2 field matrix Φ=QRᵀ is built from genuine signed 022 axes Q and their normalized residual columns R. Its Gram ΦᵀΦ=I over F₇. For every nonzero t∈F₇², Φt lifts to an integer −4 field (take any integer lifts of the combination coefficients of Q). Its norm t·t≠0, since −1 is nonsquare. Thus all eight projective scalar evaluations have support at least **16**. Each nonzero row of Φ is counted in seven of these supports, forcing at least **19 nonzero physical stations** instead of 14. At most u−16 of the u nonzero stations can lie on any one projective line, by applying its perpendicular form.

The prior cost argument now charges at least 6u+2 max(0,64−3u)≥128 excess square units in total (the four nonsquare lines have at most 4(u−16) stations). Its 022 angular price becomes 3D5+5D6+7D7+9D8+11D9 ≥5440−2ab≥3928, compared with the earlier 5438−2ab. This small scalar change is a corollary; the main result is the all-rank exclusion/classification of actual small-support eigenfields. Neither the N412 face nor the complete graph is excluded.

## Reproduce

```sh
python3 -I -B verify.py
```
Python standard library only. No private input, external solver, graph sample or numerical status is needed. The JSON contains signed integers in the row order generated by the checker.

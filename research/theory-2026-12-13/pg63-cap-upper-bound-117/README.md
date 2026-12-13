# Excluding the last two widths at size 118 in PG(6,3)

Author: Zhang, Yongxian.

**Claim.** The published inputs below and the computations supplied here imply that a 118-cap in PG(6,3) does not exist. This gives the upper bound 117, not an exact maximum. Only the final two widths are new here. The computations in this archive need no external data; they are not a rerun of the cited theorems.

A cap is a set with no three collinear points. Width denotes the number of cap points in a subspace. Throughout, solids, cuts and hyperplanes have projective dimensions 3, 4 and 5. All commit references are to mxym/math.

## 1. Precise external inputs

Assume there is a cap of size 118. Use the following results, all for this size except the explicitly local geometric inputs.

* Every solid has width at most eight and some hyperplane has width at least 52 by 6bdf9d318cfc8b77e4abdde30f68d61b268818d6.
* The maximum width is at most 53 by b2cfee6ff520916b704e0eab0098f456212bbead, using 17b035f236983395efd6bd4d7e5c854f4063c21c and dbf4d5e5e8bd754592e55d71c354d247de6a65ba. Section II of b2cfee6f also gives, for every actual 19-cut of a hyperplane of width 52 or 53, **all** three other widths at most 42. We do not use its width-54-only second cut bound at these smaller widths.
* For a true 20-cut in that hyperplane, the other widths are at most 43 by 439091f0e39dec87f5ff8bc831d27db9673be92f. In type Delta they are at most 42 by c94f2d71dd0e4b50194f9213b4312c035bc2cb29 and the solid bound.
* Use only the local geometry of hill44 and commoncut at add49445486c2b428dcb3683525174fd72d747e7. In particular any hyperplane of width ≥44 with the solid bound lies in a 56-point Hill parent. In a fixed chart on an intact 20-cut the entire affine part of another Hill parent with the same cut is a signed translate of the chart's 36-set. For this last fact use the intact transfer on the **parents**, not a lower-width classification on a puncture.

Fix a hyperplane H of width 56−m with m=3 or 4. Put the standard Hill parent B on H and write its missing points as u₁,…,u_m. Use six trits for points of H with first nonzero trit one. The 56 points have supports 123,124,245,345,135,146,156,236,256,346 or full support with an even number of ones. Of the 364 projective normals there are 308 giving parent width 20 and 56 giving 11. On the 20-cuts distinguish Delta and Gamma by the maximum secant count at an exterior point of the cut, respectively 6 and 10.

## 2. Which parent cuts are forced?

Fix one of the 308 parent 20-cuts and let p of its points be among the m omissions. The actual cut has width 20−p. We consider p=2,3,4. Any other member of this pencil of width at least 44 has a Hill parent whose cut also has width 20, not 11. Whether it must be the **same** twenty directions is important.

geometry.py checks, as point sets, the chart transports of 214d7cec3210e05c0e0932c12b3f656564011760, using maps.json. Four nonsingular matrices preserving all 56 points carry the three starting parent cuts (lexicographic indices 0,2,8) to all 308. The checked five-coordinate maps on these three sources match the cut points and the corresponding affine 36-sets up to sign and translation with one of the two charts given by normal 000001 or 000111. To get affine coordinates, normalize the normal evaluation to one and drop its pivot coordinate. For the cut just drop that coordinate and normalize projectively.

For each chart and every omitted set Q of p directions, list points that could be added to the remaining cap of size 20−p. Exclude current points, both further points on each secant, and all points of every solid in this cut that already has size eight. The resulting list contains Q. The counts are:

| Chart | p=2 | p=3 | p=4 (list size: frequency) |
|---|---:|---:|---|
| Delta | all 190 lists of size 2 | all 1,140 lists of size 3 | 4:2125, 5:2080, 6:560, 7:80 |
| Gamma | all 190 lists of size 2 | all 1,140 lists of size 3 | 4:2895, 5:840, 6:1080, 8:30 |

For p=2 and p=3 completion is therefore unique. At p=4 any different completion must use **four entirely new points**: keeping even one point of Q gives a 17-set already covered by p=3. Thus a second completion is possible only for the 30 Gamma lists of size eight. In each, the other four listed points together do give another 20-cap with the solid bound, checked directly and recorded by SECOND. We call these cuts exceptional and make no common-parent assumption on them.

## 3. Local exclusion on the nonexceptional cuts

For p=2,3,4 and a unique completion, we exclude companions of width ≥44 except on a specified subset of Delta cuts with m=4 and p=2. There we exclude only width ≥46, and independently show that at most one of the three companions has width ≥44. This weaker conclusion suffices. To test a designated companion of width ≥44, use the common twenty directions in V=F₃⁵ and their chart 36-set A. Denote the forty signed representatives of the directions by Ω. In coordinates (v,s,t) choose transverse generators e=(1,0), f=(0,1), absorbing the signs and translations of the two parents independently. This identifies H's bank on e with A minus R and the companion bank on f with A minus S. Put r=|R|, s=|S|; then

    p+r=m∈{3,4},   r≤2,   p+s≤12,   s≤10.

Use C and Z for the actual labels on e+f and e−f respectively. No containment or order of their widths is assumed. Let Y be C outside −A, and X be Z outside Ω. The identities with the **actual** deletion counts are

    |C|+|Z|=26+p+r+s,        t=|X|+|Y|.

The point (0,e−f) is external because the leading banks have a common label. Project from it via (v,s,t)↦(v,s+t). The 56 reference image points are A on the affine chart and the full twenty directions at infinity. A fiber has at most two cap points. Precisely the t labels above project outside the reference, counted with multiplicity. Thus t=118−112+L=6+L, with L the sum of the deficits from two on the reference fibers. In particular an external image exists. It lies on ten secants of this Hill model with disjoint endpoint pairs, checked by direct enumeration. Each secant lifts to a plane which holds at most four cap points, including one with that exterior image. Hence L≥10 and **t≥16**. For the plane bound, a five-cap in PG(2,3) would have four secants and no tangent at each point, impossible by counting its five points through any exterior point.

An old label −a∈C with a∈A requires a∈R∪S by the sum of two leading points, so there are at most r+s such labels. If N reference axes still have any possible signed label on Z, at most N+p old Z labels can occur: each of the 20−p actual axes allows at most one sign, and the other p allow both. Therefore every completion must have

    t ≥ max(16,26−N).

This is a dynamic threshold, not only a lower bound of sixteen.

### Row padding and transformations

Enlarge R to **any** pair R′⊂A containing it. Use U′=A minus R′ only as a subset of the true first bank. This weakens the compulsory column deletions, cross-pair prohibitions and forbidden old signs below. It does not change any preceding count, which was deduced with r, not two. The table moves.py checks explicit affine permutations a↦La+d of A with L preserving the twenty directions. Each record lists the image of 0 and of the five unit vectors in order of increasing trit weight. The verifier checks bijectivity on all 243 vectors, activity on the twenty directions and all 36 points, and the disjoint pointwise images of each representative pair. These are legitimate common changes: in seven coordinates apply (v,s,t)↦(Lv+(s+t)d,s,t). Thus both leading banks transform together, X is acted on by L and the Y labels by Ly+2d. The missing axes are transported too; no fixed choice of them is used by the search. Under the 160 and 720 checked maps the 630 possible pairs R′ split into 11 and 3 sets respectively. Each includes its indicated representative. It suffices that the maps give this verified coverage, without an assumption of group completeness.

### Direct prefix conditions

Within X or within Y, two labels differing along a reference direction force that direction missing. Collect required missing axes J. For a chosen x∈X force a column a∈A deleted from the second bank if x+a∈U′. For y∈Y do so if y−a∈U′. For a cross-pair x,y forbid −x−y∈U′ and force the column x−y deleted if in A. Indeed the negative sum and the difference of (x,e−f) and (y,e+f) are (−x−y,e) and (x−y,f). Collect all forced columns in F. Every true configuration obeys |F|≤s≤10, |J|≤4. For the two narrower Delta tests we use |F|≤8, as specified below. A potential old sign z∈Ω on Z is impossible if −z−y∈U′ for a selected y; discard it in counting N.

The integer label of a vector is its five-trit lexicographic index. Tags for X are the labels themselves, tags for Y are 243 plus the label. The recursion takes the largest chosen tag next, visiting all subsets in decreasing order. Each candidate holds its own compulsory bits, including interactions with all earlier choices; deleting a candidate for a conflict or a mask overflow is permanent on this branch. Bits 0–35 are columns and 36–55 are missing directions, with bit 60 for an immediate conflict. If even the remaining tag count plus the chosen count cannot meet the current lower bound on t, the branch fails, since N can only decrease. Meeting the bound in this relaxation would print OPEN and exit unsuccessfully. No prefix rejection uses a presumed value of the final t.

### Domains and results

Use the full ten-column budget on the nine Delta representatives with masks 3,9,17,65,129,65537,131073,524289,196608 and all three Gamma representatives 3,9,33. As verified explicitly in INCIDENCE.md and incidence.py, when r≤1 every Delta case can pad to one of those nine (the empty R can use any pair). The remaining two Delta masks 589824 and 8454144 need only be used when r=2, so necessarily m=4 and p=2. The companion width is then 54−s. A companion of width ≥46 costs ≤8 columns and is covered by the eight-column tests. In the terminology of INCIDENCE.md the one-large-bucket bound is an independent three-bank test: all 486 sign/shift possibilities give at least 23 disjoint triples of forbidden labels, more than the available 2+10+10 deletions. This is a direct calculation, not a use of any size-119 ambient constraint.

| Chart and column budget | Representative pairs | Physical pairs covered | Search nodes |
|---|---:|---:|---:|
| Delta, 10 | 9 | 550 | 117,214,066 |
| Delta, 8 | 2 | 80 | 1,437,153 |
| Gamma, 10 | 3 | 630 | 66,539 |

All fourteen searches in this table ended normally, and none reached OPEN. An earlier search on mask 589824 with the larger budget 10 hit its limit; we retain its receipt but **do not** count that search or assume its desired conclusion.

## 4. The energy interval

For the rest of the proof let a be a projective normal of H, p the number of deletions in the corresponding parent section (when it has size 20). Set H at infinity. The outside affine set X now has n=62+m distinct elements of F₃⁶, unrelated to the local tag set. For i=0,1,2 let n_i(a) count points x with a·x=i. These are the outside counts in the three other hyperplanes through the section. With ω a primitive cube root of unity, put

    E(a)=|Σ_{x∈X} ω^(a·x)|²=(3Σ_i n_i(a)²−n²)/2.

Let E20,E11 sum these over the 308 and 56 corresponding projective normals. By Parseval, E20+E11=n(729−n)/2. Let D be the 112 signed representatives of B. Its Fourier coefficients at nonzero frequencies are 3·20−56=4 and 3·11−56=−23. Hence

    0 ≤ 729 Σ_{x,y∈X} 1_D(x−y) = 112 n² + 8 E20 − 46 E11.
    E20 ≥ [23 n(729−n)/2 − 56 n²]/27 = 9620 (n=65) or 9603 (n=66).

We use nonnegativity, not equality: some points of B are missing. The following table bounds each n_i by subtracting the true section size from the companion width.

| Cut | Bound c on n_i | Source |
|---|---:|---|
| p=0, Delta | 22 | width ≤42 |
| p=0, Gamma | 23 | width ≤43 |
| p=1 | 23 | width ≤42 |
| p=2, ordinary | 25 | width ≤43 |
| p=2, narrower Delta test | 27, at most one above 25 | width ≤45 and at most one ≥44 |
| p=3 | 26 | width ≤43 |
| p=4, unique | 27 | width ≤43 |
| p=4, exceptional | 37 | global width ≤53 |

The first three rows use §1. In the exceptional row, n=66; by writing the Fourier sum with coefficients n_i−c we simply bound E by (3c−n)²=2025.

### Common first and second moments

Let T=Σ x in F₃⁶. For n=65 translate the entire outside set once to set T=0, possible since 65 is invertible; this is an ambient shear fixing H pointwise. For n=66 the intact Delta normals all have n_i=22 and therefore annihilate T. Their rank is six for every deletion orbit, as checked by geometry.py. Thus T=0 in both cases. In particular n_1≡n_2 modulo 3. The global homogeneous quadratic polynomial

    Q(a)=Σ_{x∈X} (a·x)² ≡ n_1+n_2 (mod 3)

is 2 on all intact Delta normals: when n=65 the bucket sizes are necessarily (21,22,22) in order by T=0, and when n=66 they are (22,22,22).

The space of homogeneous quadratics has dimension 21. On the intact Delta normals the rank of evaluation is exactly 22−m; the m quadratics L_i(a)=(a·u_i)² are independent. Both rank tests are direct over F₃ using the 21 triangular products; on a square the off-diagonal coordinates are scaled by the invertible factor two. Each L_i evaluates to 1 at every such normal. Thus **all** possible Q have the form Σ α_i L_i with Σ α_i=2 in F₃: this family has dimension m−1, the full dimension of the affine solution space. This does not assume a global decomposition of X.

### Finite sum

Four checked permutations on the 56 points of B suffice to cover the deletion sets by 8 orbits of triples and 42 of quadruples. Their sizes sum to 27,720 and 367,290 respectively. For each representative and each of the 9 or 27 possible weight vectors α, use the *same vector* at all the normals. For normal a with deletion index set I inside its cut, Q(a)=Σ_{i∉I}α_i. Maximize E(a) by direct enumeration of integer triples of sum n, each count ≤c and with n_1−n_2≡0, n_1+n_2≡Q(a) mod 3. When there is no allowed triple the weight vector is impossible. Summing maxima for the other weight vectors is a relaxation; the local maxima need not occur simultaneously.

geometry.py computes the baseline, using c=25 for **all** ordinary and narrower-test p=2 rows. The latter occur only for m=4, and at n=66 for every value of Q at least one admissible triple exists at c=25. Thus no weight vector is lost by using the baseline and correcting it as follows. By INCIDENCE.md there are at most 24 narrower-test rows per orbit and each may increase its energy by at most 81. The two exceptional orbits (each of size 840) have one nonunique Gamma cut each and zero narrower-test Delta rows. The bounds are:

| Deletions | Number of orbits | Baseline upper bound | Corrected upper bound | Necessary minimum |
|---|---:|---:|---:|---:|
| 3 | 8 | 8972 | 8972 | 9620 |
| 4, no exceptional cut | 40 | 7146 | 7146+24·81=9090 | 9603 |
| 4, one exceptional cut | 2 | 8946 | 8946 | 9603 |

Each row is contradictory. The only possible maximum widths 52 and 53 are both excluded. Since any larger cap would contain a 118-cap as a subset, this proves the stated upper bound.

## 5. Independent replay

In a fresh directory with Python 3.10+ and a GNU C++17 compiler on Linux x86-64 supporting POPCNT:

    sha256sum -c SHA256SUMS
    python3 -B -S verify.py
    python3 -B -S verify.py --full

Run only the last command if a single combined replay is wanted. The quick command checks hashes, verifies all maps, orbit counts, completions, energies, incidences and disjoint triple systems, reads the native receipts, and checks the initial masks, every retained tag pair and old-sign drop independently using seven-coordinate projective points. Two literal partial caps per representative (79 or 81 points) give positive controls for the initial masks, not examples of size 118. Full mode additionally rebuilds the unmodified sources and reproduces all fourteen **successful** runs, with exit 0 and byte-identical stdout. The truncated run is never used.

The first Delta representative (mask 3) uses r52.cpp with arguments 10 3 and axis0 as stdin; stdout is r52a.txt. r52rest.cpp differs only in its node limit. rest.receipt binds eight subsequent Delta successes and the unused truncated run to run0-*.txt. new.receipt binds the two narrower Delta and three Gamma tests to new0-*.txt and new1-*.txt. In both ledgers the numeric field before the executable is the remaining integer CPU limit, and the final field of an EXIT line is cumulative measured CPU time. The arguments are the column budget and the deletion mask. The chart table and both axis files are regenerated from the stated Hill coordinates in the verifier. geometry.log and incidence.log are in order the two portions of the standard output of incidence.py. No private file or network access is needed for this replay. The earlier geometric and width results of §1 are mathematical prerequisites and not proven anew by this archive.

Archive: `s52finish.tar.gz`, SHA-256 `0366c0a5f69241cb62b35e5daf7983bd9906a8633e7ad7fcdd54cf95ee337ef8`. A clean full replay ended with PASS following 118,717,758 search nodes in fourteen successful runs. The [112-point construction is documented in Corollary 7.6 of Barát, Edel, Hill and Storme](https://combinatorialpress.com/article/jcmcc/Volume%20049/vol-049-paper%202.pdf#page=20); this proof narrows the interval to 112–117, not an exact maximum.

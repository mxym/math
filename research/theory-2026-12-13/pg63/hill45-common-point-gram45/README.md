# Two common-point orbits: 143 projected residue profiles per orbit

Author: Zhang, Yongxian.

## Hypotheses

As in *Balanced common-point case: projected Fourier constraints and a graph on the 15-cuts*, mxym/math b54c9edf5eb18c0560638f8fa52ccd8624f10833, take a 118-cap X of PG(6,3) with hyperplane maximum ≤46 and four-space maximum ≤19, all 19-cut pencils of widths 46,43,43,43, and the eight-point solid bound in every hyperplane of size at least 45. Suppose the ambient Gram is aaᵀ+bbᵀ for two distinct actual cap points. Fix a 45-section G of rank-one type with b its common 18-cut point (1d44672d654a9d98e9f58776f1d36d38206d8190). Use G as infinity and a as affine origin.

The preceding note gives an injective set of 72 nonzero vectors L in the quotient by b. For each of the 121 projective quotient normals p let h(p) be its cut size in G, nⱼ(p) its three counts in L, and

    ρ(p) ≡ −(nⱼ(p)−24)/3    (mod 3),

independently of the phase j. Write W,B,D for h=18,15,9 respectively, of sizes 44,66,11. On W the counts are all 24. The projected residue vector ρ is a degree 2,4 even evaluation minus the constant one, and vanishes on W. Its values on B,D belong to a 16-dimensional affine space. The 308 edges from the preceding note forbid two entries equal to one at their ends.

We show that for either of two explicit orbits at most **143** of these projected residue vectors survive a further test. If there is a hyperplane of width 46 anywhere in X, at most **132** survive per orbit. These are upper bounds on projected profiles and the retained examples satisfy only the tested necessary conditions. No actual lift or new overall bound is claimed.

## Gram test at a full phase

Delete a **once** and use Y=X∖{a}. Every 19-cut of X contains a,b: its four hyperplanes have widths 46 or 43, hence each contains both by the ambient Gram. Thus every four-space in Y has width at most 18. Every hyperplane through b has size divisible by three in Y: its size in X is congruent to 1−1_{a not in the hyperplane} modulo three, and deletion removes one exactly when a belongs to it. Thus these sizes in Y are ≤45. The hyperplane at p with phase i has size h(p)+nᵢ(p) in Y. It is called full when this equals 45.

A full hyperplane G′ meets G on the actual h(p) points, since a∉G. G′ has 45 points in Y and inherits the solid bound from a 45- or 46-section in X. We use the local Hill containment input, mxym/math add49445486c2b428dcb3683525174fd72d747e7 (hill44 component SHA-256 2a98dbca86afaec383cf0ffdfbb861cef8a3e693335a347c9d491b23c3ee2490), and the two-spectrum calculation in 1d44672d. Its Gram is 0 or t′t′ᵀ with t′ an actual point. In the latter case t′ belongs to G: the cut restricted from G in G′ has Gram evaluation 45−h(p)≡0. This is why tests use actual points of the fixed G, not all projective points.

Fix another direction q independent of p. Write l for their four-direction projective line. The section of G on both constraints has

    s(l) = (Σ_{r∈l} h(r)−45)/3

points. At any two phases i,j on p,q the external cell has size (Σ_{r∈l} n_{i(r)}(r)−72)/3: take the same phases at the common cell, using i+j and i−j on p+q,p−q and negating if the normal is negated. Each noncell point counts once and each cell point four times. Hence the cut size inside G′ modulo three is

    s(l) + 8 − Σ_{r∈l} ρ(r).

On the other hand its residue has to be zero or −(q·t′)², with the **same** t′ in G∩G′ on all 40 lines through p. Here q uses the projected coordinates; the phase part vanishes on the infinity point t′. The all-zero vector is already represented by b, whose projection is zero. The choice of a different q on the same line does not matter because p annihilates t′. The test compares the entire vector against this list of actual possibilities.

The full table in b54c9edf gives exactly the following implications:

* A B-direction is full in at least one phase if and only if ρ=1. Both possible triples then have a 30. A failed Gram test **rejects** the profile.
* A D-direction can be full only at ρ=2. The converse is false, for instance (18,27,27) has no 36. A failed Gram test **only forbids fullness** at that direction.
* W never has a full phase. A width-46 hyperplane in X must contain both a,b. It is distinct from G and has a full phase zero in Y. Thus the absence of any possible full phase is a contradiction only with this extra existence assumption.

## Finite coverage

Apply the four checked linear generators in verify.py to the deleted points in the original rank-one flag list. Breadth-first closure on 56-bit deletion masks gives orbits of size 5,040 from representatives 6107236932 and 6912543368. The 80 printed rows have 79 distinct masks across flags, 31 in the first orbit and 48 in the second. These projectivities send the unique common point to the unique common point, induce invertible maps on the quotient by that point, and preserve the cuts and Gram tests. They can be extended to take the affine origin to the affine origin. The two orbits under these generators need not be inequivalent under larger groups.

On each representative, evaluate the 60 reduced even monomials of degrees two and four at W, with right hand side one, and eliminate over F₃. The evaluation on B followed by D, subtracting one in the affine part, is injective on the 16-dimensional solution space. In split.cpp build tables of all eight-trit half-combinations, including the particular solution on one side. Two disjoint bit masks encode the one and two positions. For addition the new ones are (0,1),(1,0),(2,2); the twos are (0,2),(2,0),(1,1). For each of the 6,561² pairs, visit each one-bit among the first 66 coordinates in order and reject exactly when a higher-index neighbor is still present. The script re-evaluates all returned profiles by ordinary scalar arithmetic and rechecks every edge.

| Deleted mask | Full domain | Pass edges | Fail mandatory Gram | liveB | liveD | no46 |
|---:|---:|---:|---:|---:|---:|---:|
| 6107236932 | 43,046,721 | 691 | 548 | 132 | 0 | 11 |
| 6912543368 | 43,046,721 | 962 | 819 | 132 | 0 | 11 |

Here liveB has at least one mandatory full B-direction and no mandatory failure. With no mandatory B, liveD retains at least one possible full D-direction and no46 retains none. These tags do not certify any choice of counts, moments or phases. The two JSON lists record [base-three index, 77 trits, tag, mandatory B, possible D before Gram, failed B, passing D]. Indices are zero-based in the B,D order, each block in lexicographic order on normalized quotient normals. For example the first liveB indices are 709080 and 1917668, while index 39366 is no46 in both. The log includes every edge survivor in the initial 27·6561 prefix, including the 13 of the first orbit.

A further observation checked by extra.py is that all 957 potential full incidences across the surviving profiles in **each** orbit have zero Gram residue on each of the 40 lines. Thus any actual full G′ here has Gram zero or bbᵀ, since the projected intersection point annihilated by all q must be zero. The script additionally reports the histograms of trit counts. This says nothing about nonfull hyperplanes.

## Reproduction

GNU C++17 with 128-bit integers and Python 3.10+ with assertions. Pinned inputs are verify.py and verify.log from 1d44672d, and fourier.py from b54c9edf. The two JSON files are regenerated under the same names; rechecking hashes after replay verifies byte equality.

    sha256sum -c SHA256SUMS
    python3 -B -S fourier.py > data-check && tail -1 data-check
    python3 -B -S check.py > replay && cmp replay check.log
    python3 -B -S extra.py > second && cmp second extra.log
    sha256sum -c SHA256SUMS

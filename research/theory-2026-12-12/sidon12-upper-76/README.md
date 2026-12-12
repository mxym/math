# Binary Sidon sets in dimension twelve: upper bound 76

Author: Zhang, Yongxian.

This calculation rules out a 77-point binary Sidon set in dimension twelve. The interval becomes **66–76**; the exact maximum is not determined.

## Statement and fixed inputs

Let $s_2(12)$ be the largest size of a subset of $\mathbb F_2^{12}$ in which distinct unordered pairs have distinct sums. To prove $s_2(12)\le 76$ it suffices to exclude sizes exactly 77, by heredity. This would not determine the exact maximum; the known lower bound remains 66.

* [Size77 reduction, §1](https://github.com/mxym/math/blob/b9fd9463aefa0dad791bada0a265e98a59016cf0/research/theory-2026-12-11/sidon12-size77-polar-rank/README.md#1-actual-nine-and-ten-sections). A 77-set has largest eleven-section $m=45$ or 46. If $m=46$, every actual eleven-section $H$ of size 46 contains a ten-section $A$ of size 30; all nine- and ten-sections have size at most 21 and 30, respectively.
* [Exclusion of maximum 45](https://github.com/mxym/math/blob/fe4eea2d276454bfeadd6959347319a9affdb25b/research/theory-2026-12-11/sidon12-size77-max45-excluded/README.md). Thus only $m=46$ need be considered.
* [Fixed local input proofs Q22/T20/K9/K8-low](https://github.com/mxym/math/blob/ed7ebf7559e0a82f72ade9a0060c30b506f4cb60/research/theory-2026-12-11/sidon12-upper-77/proof.md#fixed-external-and-computational-inputs). In the stated local size bounds, an actual $A$ has a true 21+9 split by T20 plus the Jaffe obstruction. A true 21+9+9+7 is excluded by K9. K8-low excludes configurations with a true 21+9+8+8 split when the actual peak normals in the ten-space span dimension at most nine.
* [Complete affine nine-dimensional source catalogue and its mass verification](https://github.com/mxym/math/blob/8022fae01a2c79356c0cb3c9123a778bac0fb986/research/theory-2026-11-20/binary-sidon-eleven/exact48/README.md#2-certified-source-classes). Its [archive](https://github.com/mxym/math/blob/8022fae01a2c79356c0cb3c9123a778bac0fb986/research/theory-2026-11-20/binary-sidon-eleven/exact48/Sidon11_exact48_v1.zip), Git blob `ca20bb5717a3a397b810db43ea18dd3e42ff201f`, contains `d9.txt` with SHA-256 `07437663dfc421d915982716164cdfaa407c5de02c6dc319fe6fd539b269c534`. Its **738** C21 classes, in the archived order, are the source universe; `prelude.js` embeds the exact compressed input bytes.

Here **rank ten** refers exclusively to the span of actual 21+9 peak normals inside the ten-dimensional affine hull of the 30 points. No ambient polar rank hypothesis, exclusion or computation is used.

For completeness, the lower bound uses the familiar norm circle, not the search. In $\mathbb F_{64^2}$, the group $U=\{x:x^{65}=1\}$ has 65 points. If distinct $x,y\in U$ have sum $s$, then $xy=s/s^{64}$, so the unordered pair is determined by its sum. A sum of three distinct circle points cannot be zero: dividing by one would give $a+b=1$ with $a,b\in U$, hence $ab=1$ by the same formula and $a^2+a+1=0$. This is impossible since $3\nmid65$. Thus adjoining zero gives a Sidon 66-set.

## The four physical banks

Identify the eleven-space with $V\times\mathbb F_2^2$, $V=\mathbb F_2^9$, writing the actual sets as $C,R,Q,B$ with sizes $21,9,8,8$, in label order $00,01,10,11$. The exterior pair must be 8+8: the cap 30 prevents putting 10 or more exterior points on either of the two parallel nine-banks when paired with $C$, and K9 excludes 9+7. This argument applies to every actual C21 peak of $A$, so the Walsh coefficient of the entire exterior 16-bank vanishes at every peak normal. A peak normal includes the chosen split normal $e$ of the 10-space. Use an invertible affine map of $V$ to put $C$ in one of the exact catalogue rows. A linear shear into $V$ from the two label bits then independently translates $R$ and $Q$, leaves $C$ fixed, and transports $B$ by their sum. Thus the normalizations of $R$ and $Q$ are independent, and the last bank must be tested in its **actual** coordinates; there is no separate translation quotient for it.

Write $c(u), r(u), q(u), b(u)$ for the four signed Walsh sums on $V$. True nine-cap 21 in each of $C\cup R$, $C\cup Q$, and $C\cup B$ implies, for all $u\ne0$,
$$
 |c(u)|+|r(u)|\le12,\qquad |c(u)|+|q(u)|\le13,\qquad |c(u)|+|b(u)|\le13 .
$$
This uses the two affine lifts into the indicated ten-space and $\max(|a+d|,|a-d|)=|a|+|d|$. Likewise, applying the true ten-cap 30 to the 46-set gives $|W_A(v)|+|W_{Q\cup B}(v)|\le14$ for every nonprincipal frequency $v$ of the ten-space, with both sums expressed in the same $V\times\mathbb F_2$ chart.

The nondistinguished peaks correspond exactly to those $u$ with $|c(u)|+|r(u)|=12$; since both coefficients are odd, the lift sign $s=\operatorname{sgn}(c(u)r(u))$ is unique. Their projected directions are these $u$, and the exact local rank is one plus their linear rank because the distinguished normal $e$ is already present. The true balance condition is $q(u)+s b(u)=0$. On the other lift the Walsh bound now implies $2|q(u)|\le14-\bigl||c(u)|-|r(u)|\bigr|$; the fourth bank has exactly $(8+s q(u))/2$ points with $u\cdot x=1$. No quota is inferred from an unrealized split.

Sidon is tested physically: all four true within-bank pair-difference sets are pairwise disjoint; each bank is itself Sidon; and $C+R$ is disjoint from $Q+B$. Indeed any forbidden four distinct points either lie wholly in one bank, are split 2+2 between two banks, or use all four different bank labels. The latter pattern is the same equation regardless of the pairing.

## Owner order and covers

For a physical C21 in its ten-space, count the number of triples of distinct points attaining each target. The key is the histogram for multiplicities 0 through 7 over all 1,024 targets, together with the sorted list over its 21 points of the sum of multiplicity-minus-one of the triples containing that point. All representations of a fixed target are disjoint, so the maximal multiplicity is at most 7. The key is invariant under invertible affine coordinate maps, including changing the identification of a nine-section within its ten-space. Points of the source table are regarded as lying in one affine 9-flat of the ten-space when this key is taken.

Bucket order is assigned on the exact catalogue by decreasing numbers of the absolute Walsh values 11, 9, 7, followed by catalogue index; the first occurrence of a key sets its bucket. Independently recomputing these integer keys gives **717** buckets for **738** actual affine classes. Different classes with colliding keys are never identified. Every class in a collision bucket is searched and comparisons use `<`, not `<=`.

If a genuine $H$ existed, choose $A$ inside $H$, and then choose an actual 21+9 peak of $A$ of *minimum bucket* among its real peaks. The whole matched $C,R,Q,B$ chart exists in a search for a source in that bucket. The search prunes a bank $R$ only if it finds a strictly lower bucket attending another actual peak of the very same $A$. Thus it cannot prune this smallest-bucket realization. Equivalently, all same-key sources in a bucket have to be covered before counting any conclusions that appeal to a lower bucket. Chronological execution need not be in ascending order; the checked combined source coverage determines this logical order. The ordinary runs marked `NO_OWNER=1` do not use this cut at all.

The current driver may further quotient normalized $R$ by a genuinely verified affine automorphism of the current physical $C$. The multiplication table checked in the driver is linear, bijective, and has a translation carrying the literal $C$ back to itself. Its linear part acts on (R,Q,B); the common affine translation and the normalization of $R$ can be absorbed in the exact two-label shears. At a skipped $R$ an actual smaller normalized rank-ten word is present in this very same list; the active data confirm this by lookup. The actual peak ranks, owner key buckets, signed conditions, Sidon property and existence of a matching tail are invariant under the coordinate transport. Descent inside the finite list cannot remove all representatives of a physical chart. This reduction is permitted only for the whole source slice; a timeout in automorphism generation merely omits additional maps.

## Finite search

For each source `C`, `Stage::seed/look/hit` grows every normalized $R$ and $Q$ of the needed widths. A Sidon word has a unique pair attaining its smallest nonzero pair difference $d$. Translating by the first or second endpoint gives the two candidates starting with $0,d$; take the lexicographically smaller. Every remaining point in either candidate exceeds $d$. The recursive graph removes all smaller pair differences, all directions already used by $C$, repetitions of pair differences as soon as they arise, and partial Walsh sums whose correction by all remaining points still violates the bound. Its clique coloring uses independent classes in the compatibility graph, so pruning at fewer colors than the required number of vertices is necessary. The recorded rank is exactly $1+\operatorname{rank}$ of the projected true-peak directions; `full=2` checks only rank ten. K8-low supplies the neglected smaller ranks. Neither a cutoff on time nor a rank condition on $Q$ or $B$ is used.

For each surviving $R,Q$, start the actual $B$-pool at $\{x:(x+Q)\cap(C+R)=\varnothing\}$. Before descending the C++ code enforces the exact peak quotas just proved. A fourth-bank point can only use pair differences unused by the previous banks and by any already chosen $B$-pair; those prohibitions are checked recursively. The extra coarse/fine coloring checks again only bound clique capacity in the actual current pool. At a true width-eight leaf the driver checks every applicable signed coefficient and records `NATIVE_LEGAL`; the source succeeds negatively only with `Q21_NATIVE_END id 0` and zero legal leaves in the actual full `NATIVE_DONE` row. The algorithms only test necessary conditions: exhausting these broader physical sets suffices.

## Complete calculation

The supplied full ledger has 738 distinct source terminals in all 717 invariant buckets, all negative under the scope just proved. Applying minimum-owner choice and K8-low eliminates the remaining maximum-46 branch; the fixed independent maximum-45 exclusion then completes the upper bound.

## Reproduction and archival scope

Download and extract the [complete reproducibility archive](sidon12-upper76-repro.tar.gz). The archive contains 83 files, including the raw terminal receipts, both native drivers, the input catalogue, the source index and the checksums. Use the included `verify.py` in the extracted directory. The [independent audit](AUDIT.md) records what was independently replayed and the provenance limits of older receipts.

The concatenated prelude and old/current drivers have SHA-256 `3fcc0f0a9effa6375492293694365537cae5ad714df04d51578da4b544abe685` and `ee22cdfde2b319e3d518d2958a32702607d95b4795c82379f582e7ed29d078ad`. The actual embedded C++ programs are byte-identical and the owner-key and priority implementation is byte-identical; the current wrapper additionally implements the actual affine reduction above. Historical old receipts search all normalized rank-ten words before minimum-owner pruning. Current receipts say which normalized words survived the affine reduction. Shape-only auxiliary receipts have no tail status and never count towards exclusion.

To run the full current computer-assisted argument from scratch on Linux with Node.js, Python 3 and a C++17 compiler, concatenate `prelude.js` and `driver.js` and run the exact whole source interval:
```sh
cat prelude.js driver.js > native.js
sha256sum native.js
SOURCES=0:737 node native.js
```
The sources can instead be split over disjoint full-source ranges. For an individual truly ordinary recapture use `NO_OWNER=1 SOURCES=id node native.js`. For the historical wrapper substitute `old-driver.js` in the concatenation. No source-processor exit alone proves a negative: verify each actual terminal and all complete limits, no `NATIVE_LEGAL`, and verify the complete 738-list including all collisions. The ordinary source-730/731 prefix contains an unfinished trailing 732; the latter needs the separate complete replay, not a fabricated historical terminal. It is expressly not claimed that the entire actual historical corpus came from a single new-source run. The standard-library receipt checker validates artifact bindings and coverage, not by itself a second physical exhaustion.

Quick standard-library audit (integrity and exact scope, not a second tail computation):

```sh
sha256sum -c SHA256SUMS
python3 -B -S verify.py .
```

SOURCE-INDEX.tsv identifies each actual physical source. The run-ledger.json also records exact entry parameters, every source-bound original receipt, and any helper receipt that is intentionally not counted as an exclusion.

# Any two actual axes determine at most one genuine 018 box

Zhang, Yongxian

**All ranks, all palettes.** An actual box is an unordered triple of pairwise perpendicular, unoriented neutral axes P,Q,h for which all sign choices (±P±Q±h)/2 are actual signed-unit 018 fields. Count the box once, not its eight directed vertices. The hypergraph of all such boxes is linear: two prescribed axes occur together in at most one box, irrespective of their lengths. Thus also for actual axis counts d=L016, x=L020, y=L024, one has
~~~
B(16,16,40) ≤ d(d−1)/2;  B(16,20,36) ≤ dx;
B(16,24,32) ≤ dy;        B(20,20,32) ≤ x(x−1)/2.
~~~
Counts at the first two distinct-length slots are not doubled. This includes overlapping supports on the two 016s: the older disjoint-support prohibition is **not** being applied to all 016 pairs. This is not an assertion that a particular box type is empty.

**Exchange into a four-axis frame.** If P,Q have two different unoriented completions h,h', set r=(h+h')/2 and t=(h−h')/2. These are nonzero perpendicular integral neutral fields: take differences of genuine corners with P,Q signs fixed in the two boxes. Both completions have the same norm since each box has squared lengths summing to 72. All sixteen half-sums with independent signs on P,Q,r,t are genuine 018s, because ±r±t is one of ±h,±h'. The four axes are mutually perpendicular, and their squared lengths sum to 72. Each is a difference of two distinct 018 lines (choose the other three signs equal); equality up to a minus sign is impossible by those three nonzero perpendicular terms. From the [rank-free 018 pair shelf](../2026-12-24-rank38-thirteen-physical-boxes/README.md) and its angle exclusions, absolute inner products cannot exceed ten or equal nine. Thus all four costs are even, at least 16, and not 18. The only possibilities are (16,16,16,24) and (16,16,20,20). Even without advance purity, each of these short integral neutral axes is signed-unit: at a coordinate of absolute value at least two the station correction would yield charge ±1 with norm at most 24+23−28=19, below 21. At each site there are either zero or two nonzero axes: all the signed sums divided by two are integer and have magnitude at most one. Hence precisely 36 sites are active.

**Four splits at a fixed 016.** Designate a 016 axis f and write the others as u,v,w. Their half-sums
~~~
 (u+v+w)/2, (u−v−w)/2, (−u+v−w)/2, (−u−v+w)/2
~~~
are four distinct splitting midpoint lines at f, with an explicit orientation making their sum zero. Their pairwise **sums** in this orientation are the remaining axes with signs, each axis appearing twice up to sign. At the 16 sites of f the doubled midpoint sign mask must be one of nine words V up to overall negation. This is the [canonical ordinary 016 support and nine native masks](../2026-12-29-016-split-orthogonal/README.md): take all four-plus/four-minus subsets on each shore, one representative modulo complement, retain the at-least-eleven crossing and non-full native degree, then convert the half to the midpoint sign word. Everything is regenerated below. On any single native mask, distinct midpoints oriented to agree there have product exactly 4: core contribution 16/4, private support disjoint on either crossing type by the [all-palette equal-mask result](../2026-12-29-016-orthogonal-five-all-palettes/README.md).

Of 495 four-mask multisets and eight sign patterns modulo simultaneous negation, a signed zero sum on the native sites occurs only for two copies each of two masks (72 patterns) or four copies of one (27 patterns). In the latter case, orient the four to agree on the single mask: the real Gram is 10I+4J since midpoint norm is 14. It is positive definite, contradicting the displayed linear relation in any orientation. In the former case each of the two classes has opposite core signs within its pair, as the two mask vectors are nonproportional. The sum of those two actual midpoints vanishes on the core and has norm 14+14−2·4=20. This is one of the three remaining physical axes. It immediately rules out (16,16,16,24).

**The two 020s.** In the other case denote by A the 020 vanishing on f, and by g,B the other 016 and 020. The 16 sites of f and 20 of A are disjoint and fill the entire 36 active sites. Each supports exactly one of g,B, so the supports of g and B are disjoint. The two masks on f give, after orienting the axes,
~~~
 g|f = (s+e t)/2,      B|f = (s−e t)/2,
~~~
where s,t are distinct members of V and e=±1. Indeed take the two midpoint pairs whose sums are A and −A. Their within-pair differences on f are the two masks s and ±t, and as actual fields those differences are g+B and ±(g−B), up to harmless orienting and interchange. Both assignments of the two expressions to g and B are covered by changing e, and the argument below is symmetric.

If x in the core of f belongs to g, the only potentially nonzero B-neighbors of x are in that same native core. A site outside f with nonzero B has axis labels {A,B}; x has labels {f,g}. Such a pair cannot be adjacent: freely choose the four signs to put both sites on the positive shore of **one and the same** genuine 018; this shore is independent. The other exterior sites have B zero. Since B is a neutral −4 eigenfield with B(x)=0, the sum of B over the native neighbors of x must be zero. Similarly at a native x belonging to B, the sum of g over native neighbors must vanish. This uses the *actual* four native neighbors in the canonical 016 bipartite support, not the entire degree of x. Check all 2·binom(9,2)=72 possibilities: 32 violate this zero equation at four native sites, the remaining 40 at eight. This eliminates the second and last case.

Run `python3 -IB verify.py`. It uses only integer arithmetic and the standard library; there is no LP assumption or experimental extension.

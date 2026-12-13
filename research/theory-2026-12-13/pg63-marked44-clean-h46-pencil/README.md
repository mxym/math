# A marked 44-section cannot meet a small-solid 46-section in 18 under local width bounds

Author: Zhang, Yongxian.

## Claim

Let X be a 118-cap in PG(6,3). Suppose two distinct hyperplanes H and G have the following properties.

* H contains 46 cap points. Every projective four-space in H contains at most 19 cap points, and every projective solid (dimension three) in H contains at most eight.
* G contains 44 cap points. Every projective four-space in G contains at most 18 cap points, and at least one solid in G contains nine.
* Their common projective four-space K contains 18 cap points.

Then **at least one of the two remaining hyperplanes through K has width ≥47**. In particular these sections cannot coexist at that intersection size if every hyperplane has width at most 46.

We need no global balance of 19-point pencils, no rank or sum hypothesis on H, and no bounds on solids of unrelated hyperplanes. We do not remove the local restrictions on H or G. This is not a new unconditional upper bound for PG(6,3).

## Why the 26 fixed inputs suffice

The 18-set in K has no nine-point solid since it lies in H. Thus G satisfies all three hypotheses of *A unique asymmetric 44-cap in PG(5,3) under three incidence conditions*, mxym/math f8a9ed20e231c8346f929269a2a5206f7c89c002. Carry all of G to that representative. This is a genuine GL₆ change on the vector space for G and extends to ambient dimension seven by completing a basis. We use all 26 clean cuts in the representative, with normalized normals

    19 21 30 32 49 58 97 99 104 121 138 149 160 164 167 171 231 238 254 256 260 271 308 337 349 354.

At each, the earlier certificate tries each possible added point, verifies that the two admissible points **together** give the unique 20-cap D extending the actual 18-set K₀ subject to the eight-point solid bound, and supplies an actual GL₅ map carrying D onto a specified Hill direction list. Apply the same map to the 26 exterior labels B of G. The label data are not inferred from a spectrum. The targets.txt here is byte-identical to that certificate (archive SHA256 1ffe6173542039a4c45e17224bc38a8caa3d11145464417fa6734d788a7cb576). Each line is [normal, chart, 18 labels of K₀, 26 labels B, 36 labels A] using five-trit integers, most significant trit first.

The location of the other section H needs a separate input. By *Local Hill containment down to 44 under the eight-point solid bound* in mxym/math add49445486c2b428dcb3683525174fd72d747e7 (hill44 archive SHA256 2a98dbca86afaec383cf0ffdfbb861cef8a3e693335a347c9d491b23c3ee2490), **H itself** lies in a Hill 56-cap. Its parent has width 11 or 20 on K, hence 20 since 18 actual points are present. Its directions there are D by the verified uniqueness under the solid bound. In these very coordinates the intact common-cut classifier (commoncut archive SHA256 15d4824fdeabfa919f0cdb485febafe6e968157cc1747baddf3fb0fbf88274e9, the intact 20-cut input and its single-exchange extension) puts the 36 off-cut points of this parent in a signed translate of the chart's A, hence equal to it up to sign and translation. No punctured classifier requiring absence of another 20-cut is being applied to a full Hill parent. No Hill-parent conclusion for G is used.

Choose generators e of H modulo K and f of G modulo K. The exterior banks are normalized as u+e and b+f, with K identified with the projectivization of F₃⁵. Replacing e by a signed and translated lift absorbs the signed translate into its definition and gives **U⊂A with |U|=28**; this fixes K pointwise and does not change f. The two other directions in the two-dimensional quotient are e+f and e−f. Reversing e exchanges these directions up to overall sign, and translations merely change their label origins. We always test both directions in one common coordinate system. The missing directions of D are never used as actual cap points.

## The entire deletion domain for U

For each input take the 36-bit masks deleting eight positions of A. Test the bound of 19 inside H. A hyperplane of H other than K has a normalized equation p·x+t z=0 in coordinates x+ze with p nonzero and projectively normalized, t=0,1,2. The set K₀ together with A on e has at most 20 points on each such hyperplane since it lies in the parent. For each size-20 row at least one of its positions in A must be deleted. These are exactly the constraints: smaller rows cannot increase, and K contains just K₀. After equal masks are merged there are 126 demands per input.

The recursion keeps the selected and available deletion positions disjoint. At the first unmet demand branch by its first selected future hit, excluding the earlier possibilities within that demand. Every valid completion belongs to exactly one branch. If no demand remains, choose the smallest future deletion among all still available. With no remaining deletions, accept only when every demand is met. This covers every possible U exactly once in the given cut coordinates. The resulting counts refer to indexed banks, not distinct ambient projective equivalence classes.

## Two opposite banks

The ambient cap is partitioned into the 18 actual points in K and the four affine banks. Besides U and B, the remaining banks on e+f and e−f, normalized with coefficient of e equal to 1, lie in

    C₊ = F₃⁵ ∖ {u+b : u∈U, b∈B},
    C₋ = F₃⁵ ∖ {u−b : u∈U, b∈B}.

This follows directly from the two further projective points on the line through u+e and b+f. Their actual bank sizes sum to 118−18−28−26=46. If both remaining hyperplanes have width ≤46, each remaining bank has at most 28 labels and hence **at least 18**. Necessary conditions on two upper bounds are thus minimum at least 18 and sum at least 46.

Each remaining bank avoids every pair with projective difference in K₀. The graph of those forbidden pairs uses the true 18 directions, **not** D. Starting from all current candidates, take a vertex and intersect the still-eligible members of its color with its neighbors. Repeat until the color is exhausted; remove its vertices and start again. Thus each color is a clique in the conflict graph and at most one point can be chosen in it. The number of colors is an upper bound. Test the smaller pool first, using the plus pool on ties. Even when both individual bounds pass, no joint existence is inferred.

For speed the two candidate pools are constructed with four blocks of nine deletion bits. Each precomputed entry removes every sum or difference contributed by retained labels of the block. Intersect the four entries for each sign. The program also reconstructs the two sets directly on the first bank and every 65,537 banks thereafter, with 747 such controls. As separate positive controls it checks that initial 18- and 28-subsets of A avoid all real K₀ differences and affine zero triples, and verifies that the graph bound gives 18 and 28 on them. These are individual artificial pools, not joint solutions.

| Stage | Count |
|---|---:|
| Cut indices | 26 |
| Deletion recursion nodes | 162,662,133 |
| Feasible eight-deletion masks | 47,845,294 |
| Pass both raw sizes and their sum | 35,772,542 |
| Smaller pool also passes the first color bound | 629,360 |
| Pass both color bounds and their sum | 3 |
| Pass the separate tail test | 0 |

The three unresolved color tests are deliberately kept as OPEN records in the native log for cut 256. In each, plus has color bound 25, minus 21. The independent tail test does **not** claim those bounds are attained. It reconstructs both pools using direct set operations and tests just the difference pool for 18 points, without using a coloring. On a present forbidden pair or triple it branches by deleting each of its members in turn. Any valid subset must omit at least one. A forbidden triple is a distinct triple summing to zero, precisely an affine collinearity over F₃. Sets smaller than 18 fail; a conflict-free set of sufficient size would be a surviving witness. Exact repeated subproblems are memoized.

| Eight-deletion mask | Plus pool | Minus pool | Distinct tail nodes | 18-point subset |
|---:|---:|---:|---:|---|
| 9399566882 | 42 | 27 | 843 | none |
| 11555340320 | 41 | 29 | 1774 | none |
| 9407955204 | 42 | 29 | 2289 | none |

Thus not even the separate necessary conditions can be met, proving the claim. We have not had to decide compatibility between positive individual choices.

## Independent checks

The original package `marked26public.tar.gz` has SHA-256 `57e450d86f4ca2c3022a3b368cfcdadfb7cae31870155481c6e05bdec4bc2014`. All 26 native logs and the three exact tail tests were independently rerun. The additional `independent-deletion-control.cpp` replaces the hit-directed recursion with brute enumeration of all 30,260,340 eight-deletion masks on each of cuts 164 and 256. It independently matches the passing counts and the same three residual masks; its order-dependent fingerprints differ as expected. See both replay logs. No earlier external threshold catalogue generation was rerun.

## Reproduction

From an empty extraction directory, with CPython 3.10+ and assertions enabled:

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u verify.py --full

The short mode checks every input record, source hash and terminal, recomputes all three tails and checks the counts. Full mode additionally uses g++ with C++17 and -mpopcnt to repeat every native search in a fresh temporary directory, byte-comparing all 26 logs. PINS and INPUTS fix the compiler, original search scope and sources, and each input line. The final HASH field within a log is a traversal fingerprint for diagnostics only, not a justification of coverage. RAW and FIRST count necessary conditions passed, OPEN is before the independent tail replay, and DIRECT counts extra direct pool checks.

The earlier 44-class catalogue, full-rank direction maps and local Hill classifications are cited dependencies. They are not rerun by these commands.

# Local Delta companions at size 117: the six-label gap

Author: Zhang, Yongxian.

Let a cap of size 117 in PG(6,3) have a 56-point hyperplane H. Take a 20-point four-space K in H of type Delta. Assume **every other member through this K of width ≥43 has at most eight points on each solid**. Then every other member through this K has width ≤42.

A member means a hyperplane in the pencil on K. Width counts cap points. Solids have projective dimension three. In contrapositive form, if there is any companion of width ≥43 then **some** such companion contains a nine-point subset in a solid. We do not infer that every companion of width ≥43 is marked, or that the assumption always holds. Nothing here excludes H outright or gives a Gamma bound. All commit references are to mxym/math.

## Entry

The 56-cap in PG(5,3) is projectively unique; see [Barát, Edel, Hill and Storme, §2.2, p. 12](https://combinatorialpress.com/article/jcmcc/Volume%20049/vol-049-paper%202.pdf#page=4). In the standard coordinates of six.py, H consists of points with normalized support one of the ten indicated triples, or full support with an even number of ones. The physical maps of 214d7cec3210e05c0e0932c12b3f656564011760 and 4294abf3e812cdc4b22f3ba5e1676cc9e00a47da put any Delta cut in this model at the standard cut of normal 000001; the affine 36-set A is unchanged up to sign and shift. Write V=F₃⁵ for the coordinates of the cut and Ω for the forty signed representatives of K.

Suppose some other member has width at least 43. By the **intact Delta** entry of commoncut at add49445486c2b428dcb3683525174fd72d747e7, its bank outside the actual K belongs to a signed translate of A. This local result uses the solid bound in the individual member, not an ambient total. Independently absorbing the two signed shifts into two transverse generators e,f puts H on e with labels A, and the designated second member on f with labels A minus S, b=|S|≤13. Use C,Z for the sets of labels on e+f and e−f respectively.

A third such member would give three signed Delta banks with individual losses 0,≤13,≤13 and total at most 26. This is impossible by the **three-bank first-cover** computation of signed119 at add49445 (component SHA-256 15ed61d2074ef89f1daad966a9391e76da7c31a6ab003f7a04066d3b61ec6b8b). Its search imposes only the deletion caps 13 per bank and 32 total and the three-bank forbidden triples. The smallest Delta first-cover leaf has 30 deletions. Every cover satisfying the caps would contain such a leaf. Neither the later fourth-bank check nor its original size-119 arithmetic is used.

Thus

    |C|, |Z| ≤22,    |C|+|Z|=117−20−72+b=25+b,
    |C|, |Z| ≥3+b.

Put X=Z outside Ω and Y=C outside −A. The center (0,e−f) is not a cap point: a common label on the two leading rays gives a secant through it. In particular 0 is not in Z. There are 202 possible labels for X and 207 for Y. Differences within one ray cannot follow any direction of K; nor may three distinct labels on a ray sum to zero.

## The new exact-six calculation

Suppose |X|=6. For each chosen x every column a∈A such that x+a∈A must be in S. Indeed (x+a,e) minus (a,f) gives (x,e−f). Write F for the union of these compulsory columns, so |F|≤b≤13. At most one of each pair ±k, k∈K, can occur in Z. For upper bounding the number of old labels Z∩Ω keep a sign z only if z−x is outside Ω for all x∈X. Count the axes with at least one surviving sign; call this number η. This deliberately omits any other old-label interactions.

six.py enumerates all six-element subsets of the 202 labels with |F|≤13 and no forbidden difference or zero-sum triple. Increasing order gives each subset once. On adding x, a later label y may be discarded if its columns with the current prefix exceed 13, its difference from x is banned, or −x−y was selected previously. A suffix too short for six needs no visit. No symmetry or search bound on η is used to generate the sets.

There are **2,520** surviving six-sets before the η test. Every one needs **at least twelve** columns deleted and leaves **at most eight** old axes. On the other hand

    |Z∩Ω|=|Z|−6≥b−3≥|F|−3≥9.

This is a contradiction. The receipt includes the joint histogram, a reproducible digest of the full six-set list, and a real local control. The six labels (1,2,121,149,203,229) in lexicographic five-trit indexing force 13 columns; the script verifies by all secants that the 20 cut points, 36 first labels, 23 remaining columns and these six points form an 85-cap in seven coordinates. This is not a size-117 example.

## The two complementary ranges

We explain the use of the fixed size-118 searches at 439091f0e39dec87f5ff8bc831d27db9673be92f (y.cpp and xcov.cpp), with the one Delta leaf replacement at c94f2d71dd0e4b50194f9213b4312c035bc2cb29. Their ambient size assumptions do not carry over, so we verify each search entry separately.

**At least seven X.** In the 36-by-36 ordered difference board with edges A_i−A_j=x for selected x, all edges are hit by the missing columns S. A matching of size m on a prefix therefore satisfies m≤b≤13≤19. Also |Z|≥3+b≥3+m. Consequently if d labels have been chosen and η′ is a valid upper bound on the old signs still possible, the prefix needs at least max(7−d,3+m−η′−d) additional labels. For an exact prefix one needs at least 3+m−d old signs, and b≤d+η′−3. These are precisely the pre-cover conditions of xcov.cpp on an intact cut, with its weaker total cap 19. The same true-axis and triple restrictions hold. The ordering uses simultaneous affine actions and allows swapping the two leading banks: in the relaxed difference-board test this transposes the board and negates X, preserving the unordered pair of deletion counts. No assumption of twelve per side is made until the cover routine. In the full Delta runs xc0.txt, xc31.txt, xc32.txt only one such call occurs. Its 42-edge replacement at c94f2d71 checks both signs: at most twelve old labels there give b≤16; covers through that budget have side sizes (0,16) or (2,14), or their transposes. None has both sides ≤13. The continued search includes proper extensions. Thus this range fails.

**At most five X.** Project from the external center by (v,u,w)↦(v,u+w). The 56 reference fibers have deficits from multiplicity two

    λ_i=[i∈S]−[−A_i∈C],    δ_j=1−|Z∩{±k_j}|.

All are nonnegative because a line has at most two selected points. Put λ=Σλ_i, δ=Σδ_j. Every other label counted off the reference is an X or a Y, with multiplicity. At size 117 the identities are

    |X|+|Y|=5+λ+δ,    |Y|=|C|−b+λ≥3+λ.

In particular |Y|≥λ+δ when |X|≤5. For a Y prefix put edges between affine indices i,j for y=A_i+A_j and between affine i and direction j for y+A_i=±k_j. Each edge gives a projected secant with a selected exterior image −y, so the two endpoint deficits sum to at least one: the corresponding plane has at most four cap points. A plane five-cap is impossible since it has no tangent at a selected point and every exterior point would then partition five into pairs. The ordered affine edges also require at least one row or column deleted, here the column. With edges taken in both orientations any matching of size m on just the ordered affine board therefore has m≤b≤13, m≤2λ. A matching of size M on the full ordered board has M≤2(λ+δ). It follows for every prefix that

    m≤19,    M≤46,    max(3+ceil(m/2),ceil(M/2)) ≤ |Y| ≤23.

These are the actual inequalities of y.cpp with argument dmax=6, independently derived here for the new range **|X|≤5**, not for six. All affine transports, true-axis and same-ray conditions are unchanged. The 168 Delta roots in y0.txt have no survivor. Together the three disjoint ranges prove the claim.

## Reproduction and limits

In a fresh extraction with Python 3 and assertions enabled:

    sha256sum -c SHA256SUMS
    python3 -B -S six.py | diff -u six.log -

The new finite test is self-contained and uses only the Python standard library. Its dependencies for the full local implication are the stated chart, first-cover and matching results; this archive does not recompute them. The number of nodes in six.py is 22,486. No size-118 global restriction has been assumed for 117.

Reproduction archive: `x6117.tar.gz`, SHA-256 `0c0ab330f8cd765d1802205c4eba33f54c6381727daf1e347683e29e4db50f20`.

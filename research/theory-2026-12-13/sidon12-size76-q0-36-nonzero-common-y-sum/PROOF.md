# Every positive frequency line has nonzero common sum even after projection by W

## 1. Scope and prior facts

Assume a 76-point Sidon set in binary twelve-space of affine hyperplane width at most 45 with nonzero sum g, polar rank ten for the second weight bit on g-orthogonal characters, and that bit zero on its radical. Assume the radical character splits the points 36+40 with projected rank two on the 36-side. We use the notation of [F](https://github.com/mxym/math/blob/c887c4fd6198179625196a6ed18959d11a25ca22/research/theory-2026-12-13/sidon12-size76-q0-36-forced-frequency-line/PROOF.md). In X, the binary ten-space obtained by projecting this side along g, its image C is an ordinary 36-set. Its binary second-moment matrix M has image the two-space W. Projection to Y=X/W is still injective on C. Every nonzero direction in X occurs at most twice among unordered pairs in C, since it has just two original lifts. Exactly nine four-subsets of C sum to zero (X-planes). Nonprincipal Walsh magnitudes of C are at most twelve, and only zero or eight outside the annihilator of W.

Take any [positive frequency line](https://github.com/mxym/math/blob/706dfbf4118f12d9ad99e069c76f8d16154ae089/research/theory-2026-12-13/sidon12-size76-q0-36-positive-frequency-line/PROOF.md). Its two independent characters induce four cells of sizes 18,6,6,6 with labels in a binary two-space. Let E be their joint kernel in X (dimension eight, containing W). By the [nonzero common sum argument](https://github.com/mxym/math/blob/5bdedf803cbefb28c60d6a1abfa4641276354590/research/theory-2026-12-13/sidon12-size76-q0-36-nonzero-positive-cell-sum/PROOF.md), the four sums agree at a nonzero T in E. We prove

    T ∉ W.

Thus the common sum in Y is nonzero too. This is only a local restriction, not an exclusion of the 36-side or the entire projected rank.

For contradiction suppose T belongs to W. Choose coordinates identifying E with D⊕⟨T⟩ where D=E/⟨T⟩ is binary seven-space. Use integer coordinates with T=128. After a common translation of C we can label its large cell zero. The other three labels can be assigned to the small cells in any order by a linear change of the two labels. Write P and B₁,B₂,B₃ for their E coordinates. Each projects injectively to D because of injectivity on Y. The label sum of the four labels is zero. The four identical point sums T therefore make the off-diagonal blocks of M between E and the labels vanish, while even sizes make the label-label block vanish. In E coordinates M is simply the sum of the four matrices. Each cell has sum zero in D.

Read [ODD.md](ODD.md) for the two character slices. In particular, on the affine slice θ(T)=1 the four cell spectra are divisible by four. All three small magnitude-four supports have size 48 and must avoid every site of magnitude eight on P. Their symmetric difference is exactly the magnitude-four support on P. We use a common seven-bit frequency coordinate z throughout these four spectra.

## 2. Projected 18-set catalogue and affine certificates

On the slice θ(T)=0 the projected 18-set in D has only nonprincipal magnitudes 2,6,10 and spans D affinely. The enumeration first covers such projected sets up to affine equivalence. It does not assume a code of minimum distance six.

Here is the complete recursion of `catalogue.cpp`. In dimension d generate a covering list for n-point affinely spanning sets with all nonprincipal magnitudes at most u, requiring zero point sum only at the top (d,n,u)=(7,18,10). The full space has one representative; ignore impossible sizes n<d+1 and n>2^d. For a proper spanning set let t be its exact maximum nonprincipal magnitude. It has the parity of n, satisfies 0<t≤min(u,n−2), and

    n²+(2^d−1)t² ≥ 2^d n

by Parseval. At the top require t=6 or 10 (t=2 fails this inequality). Split at a maximizing character, taking halves of sizes h=(n+t)/2 and l=n−h, with the larger half labeled zero. For each nonzero frequency on the residual space, the absolute values of the two half spectra add to at most t: the two parent values are their sum and difference. In particular the larger half has nonprincipal magnitudes at most t<h, so it affinely spans the residual space.

Use the recursively obtained list for (d−1,h,t) for this larger half. An affine change on it extends to the whole set, after which one may translate the smaller half independently by a shear in the splitting bit. Thus enumerate every smaller half containing zero, in increasing order of its remaining coordinates. At the top the two coordinate sums must agree and the smaller size must be even. The last smaller coordinate is then determined by the preceding ones and the larger half. Check the two-spectrum bound for every nonzero residual frequency.

Any deletion for equivalence is backed by an invertible affine map. Fingerprints and point tags merely accelerate a search for such a map; finding all maps is unnecessary. Every recursive level has its own records in `maps.bin` when candidates occur. Each binary group starts with three bytes d,n,u and a four-byte little-endian count. Each record gives a two-byte little-endian representative index, then d+1 bytes for the images of zero and the d ascending standard basis vectors. The map goes **from the indexed representative to the current candidate**. The next unused index introduces that candidate itself as a new representative. These records include retained cases, not only deletions.

The independent script `check_maps.py` generates all candidate splits in that order directly from the sizes, using bit masks for the spectral tests instead of the C++ isomorphism search. It checks every map on the full d-space for invertibility, then equality of its image set with the candidate, and the final sequence of representatives. In total there are 1,106,780 trial splits across all levels and 169,016 maps. At the top alone there are 1,047,614 trial splits, **158,716** passing the spectral bound, and 2,737 retained representatives. This is a covering list; no inequivalence assertion is needed.

Affine changes at this stage do not fix an arbitrary W. A transformation x↦Ax+c in D lifts to (x,e)↦(Ax+c,e) in E. Its common translation does not change M because C is even with sum zero; the linear part transports W. In particular the nonzero mark w spanning W/⟨T⟩ in D goes to Aw. The affine normalizations used by the recursion are therefore legitimate before searching over possible marks.

## 3. Lifting the large cell

Let w denote that unknown nonzero mark. It is not a pair sum of the projected large cell. Also every frequency attaining magnitude ten there annihilates w: otherwise all four extensions to X would be nonprincipal on W and have magnitude at most eight, as would their signed average giving the cell spectrum. Requiring some possible w leaves 185 of the 2,737 representatives. This test does not choose a particular w; §5 enforces the actual common mark.

Given a representative, fix the first eight affinely independent points by greedy elimination on its vectors (1,x), which span dimension eight. The lift bits of those points may all be set to zero by adding an affine function of x to the T-coordinate throughout E. This is a common affine shear, with a unique interpolating function on the eight points; its linear part fixes T and induces the identity on D. Its action on the small blocks is permitted because all their supports are still to be enumerated in the resulting coordinates. The sum of the lift bits on P is one. Thus exactly 512 odd masks on the ten remaining points are tried per representative.

In `lift.cpp` the 94,720 lifts are tested for the following necessary conditions:

* 9,422 have all magnitudes at most eight on the odd slice.
* 9,343 of these have at most nine internal planes. For each direction with m unordered pairs, add binom(m,2); divide by three, since the two pairs are disjoint and every plane has three pairings.
* 5,817 also have at most two pairs in every X direction.

These are the rows of `lifts.dat`, giving the zero-based index in `reps.dat`, the ten-bit mask, number of internal planes, number of magnitude-eight sites and the earlier count of possible marks.

## 4. The three small cells from one frequency coordinate system

The projected directions of each B_i span a four-space U in D. Choose each of the 11,811 such spaces by the unique reduced row echelon basis with low pivots: choose four pivot columns and fill every nonpivot position to the right of its row's pivot independently. For this ordered basis the sixteen vectors of U are indexed by four-bit coefficient masks j, and `lab[z]` is the list of the four dot products with z. This maps the odd-frequency slice onto the dual of U with fibers of size eight. Use the same ambient z for P and every small cell.

By ODD the small support is pulled back from a six-cap on these sixteen indices. Its sum is zero because the six-cap displayed there has zero sum and this is preserved under affine coordinate changes. Thus the table is safely generated by checking all six-subsets of the sixteen points with zero sum (448). For each possible sixteen-bit forbidden mask keep every such support disjoint from that mask, using submasks of its complement. Here the actual forbidden mask for each U consists of the images `lab[z]` of **all** magnitude-eight sites of P.

### Recovering directions and points

Every nonzero u in U occurs once as an unordered pair sum of the six projected points. Write the corresponding direction in E as u+δ_u T. For the six-cap indicator b on the four-bit frequency space, squaring the small spectrum gives

    16 b(y) = 6 + 2 ∑_{u≠0} (−1)^(δ_u + y·u).

Hence for u nonzero the unnormalized transform of b is 2(−1)^δ_u. This recovers all fifteen actual directions with their T bits. The program checks both possible signs. Conversely a 48-site support in the seven-bit frequency coordinates identifies U and these directions uniquely: its period space is exactly the annihilator of U, since a six-cap cannot be invariant under a nonzero translation (that would give three pairs of the same direction). Distinct emitted records are also checked to have distinct supports after sorting.

The directions determine the original six points up to translation. Regard them as the edges of the complete graph on the six points. Two different directions sum to a direction if and only if their edges meet. Indeed two disjoint edges would give the sum of four distinct points. Equality with another pair sum is impossible: two shared endpoints would leave two distinct points summing to zero, one shared endpoint would leave four summing to zero, and no shared endpoint would give the full six-point sum zero rather than T. The four-point possibility is excluded by the projected cap.

A family of five pairwise intersecting edges must be a star: two edges sharing a vertex force any edge missing it to join their two other endpoints, leaving only the triangle. Thus every star together with zero is a translate of the six-set, and no different translation class is lost. Concretely `recover` takes two adjacent edges, adds their three other common star edges (not the triangle-closing edge, whose direction is their sum), and appends zero. The reconstructed set is checked against all fifteen directions and its sum T.

### Joint tests

All X-planes have one of three label types. Four labels in a binary two-space sum to zero only with all four equal, two equal pairs, or all four distinct. The first two counts are independent of each cell's translation.

* All equal: only the large cell can have planes, counted in §3.
* Two pairs: for each direction, take the product of the pair multiplicities on the two chosen blocks and sum over unordered block pairs. A plane of this type is counted once, since the partition by cell is fixed. Throughout, the total within-cell pair multiplicity of each direction cannot exceed two.
* Four distinct: this count depends on the translations and is addressed in §5.

In `match.cpp` there are 1,058,908 individual small supports passing avoidance, summed over the 5,817 large lifts. Keeping just the single-cell capacity and plane constraints against P leaves 562,588. No two small cells can have the same support, since their identical directions would already give fifteen two-pair planes. Sort the surviving supports as 128-bit masks. Try each ordered pair with first larger than second; the third mask is forced by the XOR equation in ODD, and is looked up strictly below the second. This covers each unordered triple once; assigning them to the three nonzero labels in that order is legitimate by §1. There are 3,380,044 resulting triples. After joint direction capacity and the first two plane counts, **2,314** remain. The unused plane budgets for values 0 through 4 occur respectively 1,737, 387, 141, 43 and 6 times.

## 5. Actual mark and mixed planes

Take the four representatives P,A,B,C′ in E from the previous steps, with the last three recovered by the star rule (the prime avoids confusion with the whole 36-set C). Their true positions may differ by four translations. Let r be the XOR of those translations. For one even cell of sum T, translation by s changes its second-moment matrix by Tsᵀ+sTᵀ. Thus writing T∧s for this alternating matrix, the actual total matrix is

    M = M₀ + T∧r,

where M₀ is computed from the four representatives in E. Since M must have rank two and image W containing T, it must be T∧v for some v outside ⟨T⟩: on a fixed two-dimensional image there is just one invertible alternating two by two form. Thus M₀ must be T∧t for some t in D, uniquely recovered as the last row of M₀ in the chosen coordinates, with top bit zero.

There is no assumption here that the four positions were initially known. For every r in E test the resulting mark w=t+(r modulo T). It must be nonzero and avoid every projected pair sum in D **within every block**, or the projection by W would repeat a point. For the mixed planes choose one point from each of P,A,B,C′. These four points in their respective true positions sum to zero if and only if their representative coordinates sum to r. Every such plane has exactly one choice of that form. This test therefore uses precisely the same translation parameter as the Gram test. Equivalently, a common translation and a shear linear in the two labels absorb the shifts on the first three blocks, leaving the fourth shifted by r; this affine change is the identity on E directions.

All 2,314 representatives pass the form of M₀. Of their 256 shifts each, 62,134 combinations of representative and shift pass the mark test. The mixed-plane count agrees with the unused plane budget in **none** of those combinations. Hence T cannot be in W.

The rows of `tail.txt` give the projected representative index, lift mask, unused budget, then all 36 coordinates in E in cell order 18,6,6,6 before the final shift. The independent `check_tail.py` puts the two labels back, computes the full ten-bit matrix from actual columns for each shift, reconstructs its image directly, tests the mark and counts the mixed planes via two pair convolutions. It checks the unused plane budget by counting all planes before translation and subtracting the unshifted mixed count. These checks are independent of the analytic formula for M₀ and the fourfold loop of the native test.

## 6. Replay

Use a writable working directory, GCC with C++17 and unsigned 128-bit integers, and Python ≥3.10; keep assertions enabled. The following command checks the packaged hashes, rebuilds all three native stages in an empty directory, runs both independent checks, and compares all generated data and logs byte for byte:

```sh
sh replay.sh
```

For a shorter, certificate-only check, run `python3 -BS check_maps.py` and `python3 -BS check_tail.py` in the supplied directory. Those alone verify the recursive coverage maps and terminal contradictions, not the intermediate search. The original full run completed with all five exit statuses zero in order catalogue, lift, match, maps, tail. Approximate serial time excluding compilation was 13 seconds.

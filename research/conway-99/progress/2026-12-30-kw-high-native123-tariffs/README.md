# Where a native 123 can meet the 018 span on kw

Zhang, Yongxian

In the rank-38 support with genuine markers precisely 018, 024, 026 and 230, let D be the full centered dimension of the original-native Hoffman 22-sets, J their population, N and T the unoriented genuine 018 and 026 populations, and S the number of genuine original-native positive-mass (1,23) fields. Call such a field Y **high** if it has nonzero ordinary product with even one genuine 018 axis. A literal station is not a genuine Y. If at least one high Y exists, then:

|Actual native span|J|N|T at least|S at most|
|---|---|---|---:|---:|
|D≥15 (all kw)|19–31|1840–2282|60156|13|
|D≥16|21–29|1846–2120|63098|11|
|D=17|23–25|1883–1946|67200|9|

Thus on either endpoint J=18 or J=32 **every** genuine native 123 is, after centering, in the native Hoffman span. Indeed the [unconditional dimension tariffs](../2026-12-30-kw-eighteen-dimension-tariffs/README.md) give D=15 at these endpoints. All true 018s are orthogonal to that span by absence of 226, and must span its full 29-dimensional complement inside the real centered 44-space: if they fit in 28 dimensions the same 28/J and 28/minusJ original prices require 20≤J≤31. More generally outside each row's range all genuine native 123s are orthogonal to the actual 018 span, without assuming that the latter always fills the whole complement. Nothing here excludes either endpoint or the whole support.

**Groups and their projection.** Put W=span of the true 018s. Center Y and the signed station fields dᵥ=(3I−A)eᵥ and scale the ordinary centered form by 9/7, so each has norm squared 28. The high-pair and two-by-two product arguments of [the packed seventeen-layer proof](../2026-12-30-kw-all-native123-span/README.md) apply without its assumption J=17: solely rank 38, the kw missing types, the usual charge shift, and the six-site native positive-edge bound are used. In the positive-mass convention Y has 17 plus and six minus sites. Each nonzero-product 018 can be signed to have Y·f=7. Its unique partner g satisfies f+g=Y+dᵥ for a negative site v of Y. The groups correspond to t distinct negative sites, with kᵢ=1..6 splits (2kᵢ oriented high axes) at each. The bound six comes from nonisotropic mutually orthogonal finite residues within the group. The absolute product of distinct 018s is at most seven. Within a split the product is −4, and between different splits of the same group it is 7. At most one pair of negative sites is adjacent. At nonadjacent sites the four products between two splits are −j,j,j,7−j, and at adjacent sites j,j,−j,−j, in some order, 0≤j≤7. These statements do not require W to be the full complement of the named cocliques.

In fact project onto the **orthogonal complement of W** inside the centered real −4 space, whether or not this equals the native span. Each centered dᵥ has the same projection as minus the centered Y since f+g belongs to W. Its squared norm E is at most 1+27/t, by the squared norm of the sum of the t stations. Their centered products with Y are −10, so on W Cauchy also gives E≤19. The normalized high axes have common height sqrt(p) along the projection of Y in W; lows have zero height. Exactly as in the cited proof,
~~~
  1/8 ≤ p = (7/2)/(28−E) ≤ (7/2)/(28−min(19,1+27/t)).
~~~
When D≥15,16,17 respectively, the unprojected W fits in 29,28,27 dimensions. Removing this actual high direction leaves dimension at most d=28,27,26 respectively; one can pad either space. The earlier unconditional tariffs give the corresponding N ceilings M=2411,2238,2076, and N≥1840 throughout.

**Homogeneous kernel pair.** Write R2(d),R4(d) for the formal all-ones finite-factor scalar original kernel sums evaluated at unprojected 018 products. Although dimension d is not assumed for W, projecting in W gives valid PSDs there. The program certifies R2(d)+b R4(d)+C≥0 for the six (d,b) actually required. It uses the degree-two and degree-four homogeneous kernels
~~~
K2(x,v)=(d x²−v)/(d−1),
K4(x,v)=((d+2)(d+4)x⁴−6(d+2)x²v+3v²)/((d−1)(d+1)).
~~~
Here x is the ordinary product of unit-normalized axes and v the product of the respective squared lengths. Let s=1−p, u=1−6(d+2)pb/[d(d+1)]. The projected degree-four sum uses weights one; the projected degree-two sum uses weight one on lows and u on highs. Both are nonnegative, also if u is negative. The difference for a mixed ordered pair, Dm=K2(x,1)−uK2(x,s)+b(K4(x,1)−K4(x,s)), is independent of x by cancellation of the quadratic term. For an ordered high pair of unnormalized product j the difference B(j) is K2(j/18,1)−u²K2(j/18−p,s²)+b(K4(j/18,1)−K4(j/18−p,s²)). Low–low contributes zero.

The improvement over charging every high group at maximum size separately uses the exact multiplicities. Put m=2Σkᵢ. The mixed term is bounded below by 2m(M−m)min(0,Dm); the diagonal and its unique partner contribute exactly m[B(18)+B(−4)]; the same-group nonpartners contribute Σ4kᵢ(kᵢ−1)B(7). There are Q=2Σᵢ<ⱼ kᵢkⱼ ordered cross-group blocks. At most one physical site-pair is adjacent; its ordered block count is e=0 or 2kᵢkⱼ. If R and A are the minimum of B(−j)+2B(j)+B(7−j) and of 2B(j)+2B(−j) respectively over j=0..7, the cross-block total is at least (Q−e)R+eA. This affine expression is bounded using e=0 and e=2 times the largest pair product, safely allowing both extremes. No symmetry of the graph is assumed when the kᵢ are sorted.

For each group count the whole closed p-interval is split into twelve closed pieces. Every entry has degree at most four. The exact five Bernstein coefficients recovered on each piece bound the full interval; the minimum of all allowed integer multiplicity combinations then gives the additive constants:
~~~
d=28:  b=7  C=1874,   b=8  C=1875
d=27:  b=7  C=1814,   b=8  C=1818
d=26:  b=7  C=1759,   b=9  C=1773.
~~~
18 rational prices reconstruct every coordinate of the original graph accounting (2672 signed terms). They use these projected rows, ordinary kernels at dimension at least d+1, the elementary integer second-moment tangents for N, the unconditional bounds above (in particular (N−1840)(M−N)≥0), and the previously checked E123≤S inventory. Two additional finite Gram kernels (types 2 and 4) are independently reconstructed by squaring their nine integer relation values against the full 16,856-point finite relation census; neither an approximate eigensystem nor a presumed sign of a spectral factor is used. No counts are rounded separately inside a price.

**Replay:** in the published tree run `python3 -IBu verify.py`. Alternatively pass the kw-native-edge-j17 verifier, followed by the usual eight arguments to that verifier. Only the standard library is needed by the new package. The exact rational certificates are split into three Base64 chunks of one deterministic gzip stream.


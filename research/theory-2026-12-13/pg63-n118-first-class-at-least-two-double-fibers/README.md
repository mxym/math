# Excluding one double fiber in the first marked rank-three model

Author: Zhang, Yongxian.

## Scope

Keep exactly the assumptions and the first marked presentation of mxym/math 8ce9f4a89384a5cdba085ae7f554b3449b58caab (simple55.tar.gz, SHA256 36e7728035954b176f30bece15d687baeda7e5750bfb2a633a45be75abc8443a). Namely:

* X is a 118-cap in PG(6,3). All four-spaces have at most 19 cap points and every 19-pencil has hyperplane widths 46,43,43,43.
* The section H at infinity has 46 points, in the physical coordinates of the first row of PAIR.txt following the key (0,21201328,55), or one of its eight marked presentations. Its two distinguished points are a=010120 and b=122000. The finite labels x have sum a and sum of outer products zero in the same coordinates.
* At a cut of size 18 in H whose normal s has s·a nonzero, all three other hyperplanes have widths at most 43.

Write R for the four by six projection with rows 000001, 000110, 012122, 101002. Its kernel is spanned by a,b. **At least two coarse labels R x are repeated.** The first package excluded injectivity. Here we rule out precisely one repeated label. We do not treat the other marked groups or infer any overall upper bound.

All labels in a fiber are of the form ξ(y)+ia+jb. A repeated i or repeated j in two distinct lifts violates the cap condition via b or a. Three lifts in one fiber would have both i and j ranging over all trits. Their vector sum would be zero, which gives a forbidden affine line. Thus multiplicity is at most two, and the direction of a double is a+b or a−b.

## Ten missing points

Suppose exactly one coarse label is doubled. Translate the coarse coordinates by its negative **only for the following count**. The multiset then consists of all of F₃⁴, minus ten distinct nonzero points E, plus one more origin. Its first and second moments remain zero: before translation they are R a=0 and R(Σxxᵀ)Rᵀ=0, and the total is 72. Hence Σ_{v in E} v=0 and Σ_{v in E} vvᵀ=0. A noncentral layer containing no member of E has exactly one lift over each of its 27 coarse sites. Calling this a simple full layer never assumes that the rest of the projection is injective.

Let j count opposite pairs in E. Its linear rank k is three or four, since a two-space contains only eight nonzero vectors. Evaluations on the ten columns of E give a self-orthogonal ternary linear code of dimension k. The all-one vector is orthogonal to this code. For projective nonzero words the only weights are 3,6,9. Let their numbers be n₃,n₆,n₉. There are (3ᵏ−1)/2 words, the sum of weights is 10·3^(k−1), and the sum of binomial(weight,2) is

    (45−j)·2·3^(k−2) + j·3^(k−1),

since all dependent column pairs are opposite, and independent pairs have both evaluations nonzero in 2·3^(k−2) projective words.

**Rank three.** The two sums are 90 and 270+3j. They imply j=3+3n₃, so j≤5 gives j=3, n₃=0, n₆=9, n₉=4. This is arithmetically possible: verify.py checks ±e₁,±e₂,±e₃ together with 1110,1220,2120,2210 as an E with these moments. This is not a cap construction. The projective direction annihilating E gives **two** simple full layers. At least one has nonzero residue in the original coordinates.

**Rank four.** The two sums are 270 and 810+9j, giving

    (n₃,n₆,n₉)=(j,30−2j,10+j).

A weight-three word has its three nonzero entries equal because it is orthogonal to the all-one vector. Such supports are disjoint for distinct projective words by orthogonality. They avoid every opposite pair, since a nonzero evaluation on one member would give the opposite evaluation on the other. Thus 3j+2j≤10 and j≤2.

For each of the 40 directions count the ten points of E in the three layers as (t₀,t₁,t₂). Because the weights are divisible by three and the coordinate sums vanish, t₁ and t₂ are multiples of three. Weight nine cannot have (1,0,9) or (1,9,0): if all nonzero evaluations of the normal f are equal, Σ f(v)v=0 would give zero sum for those nine points and hence force the tenth to be the zero vector. Thus weight nine contributes (1,3,6) up to interchanging the last two entries. Weight three contributes (7,0,3) up to that interchange. Weight six contributes (4,3,3) or (4,0,6), up to the same interchange. Let x be the number of weight-six directions of the latter type.

The sum over all directions of binomial(t₁,2)+binomial(t₂,2) is 9(45−j). Indeed any two independent columns evaluate equally and nontrivially in nine projective directions, and opposite pairs never do. The displayed distributions give 3n₃+6n₆+9x+18n₉=360+9j+9x. Therefore x=5−2j, and **5−j≥3 distinct directions** have a noncentral empty layer of E, each giving a simple full layer in the projection.

## Coordinate phases and the finite tests

Return to the original coordinates. For a direction u, the true normal is h=Rᵀu. The coarse translation used in the count changes residues by a common shift, so it need not take noncentral layers to nonzero layers of the original coordinates. In particular an original zero layer here can be simple and full precisely because the doubled label is in another layer. The tests use only layers known to contain **27 distinct coarse labels and 27 points**. No test applies the one-lift-per-site assumption to the layer containing the double.

A 19-cut of H cannot give such a layer by the 24,24,24 exterior counts. We need only two other facts from the small physical geometry:

1. No 16-cut can have a simple full layer.
2. Neither 10-cut can have two simple full layers.

In rank four, the first assertion suffices, because only two 10-cut directions exist. In rank three, both assertions together give the contradiction.

### The 16-cuts

Use the single-slice computations of simple55 under precisely their local conditions. These do not require injectivity outside the tested slice. Indeed, for an original nonzero simple full layer the containing hyperplane G has size 43. At a four-space of size 19 in G the balanced pencil and ambient Gram imply its two normals annihilate a,b as in the first proof. This gives at most eight points at infinity and at most nine exterior points by the injective projection **within G only**. Hence its four-space upper bound is 18; at original zero residue the weaker bound 19 is used. For the three associated 18-cut strips s+kh with s(a) nonzero the first proof uses only the original first and second moments, the imposed width bounds, and that 45 finite points are outside the layer, counted with multiplicity. The uniform nine test at nonzero residue and uniform upper limit ten at zero residue therefore remain valid. The first package evaluated all 30 directions with both tags: every nonzero case failed, and only 0120,1102 survived the zero-residue relaxation. We use its exact verification receipts, not a new sweep of the other 58 negative scopes.

leaves.py changes only the early return of the original search to continue after printing each leaf. It retains the original relaxed-test inputs. The original zero layer is moved by a common translation to residue one solely for the local search, and the same translation acts on the other two layers. A common translation in ker R sets the first lift to index zero. For each actual first-layer assignment and each of the remaining 54 coarse labels y, check all nine lifts z. If every z has [z−x] in H for some selected first-layer point x, the coarse label y must be absent. In particular it cannot be doubled. The two empty counts are computed for the **same** assignment and then summed.

| u | physical h | complete nodes | first-layer assignments | first minimizing pair of empty counts | minimum sum |
|---|---|---:|---:|---:|---:|
|0120|021021|83,892|3,402|9,7|16|
|1102|202112|81,705|2,592|7,9|16|

This exceeds the ten available missing sites. LEAVES.txt records the full sum histograms, first assignment and empty-site controls, and a digest of every assignment with its two complete empty-site lists. The two other layers are never pruned during the native enumeration.

### The 10-cuts

Two simple full layers can be simultaneously moved by **one** affine translation so their residues are 1 and 2. There is one unrestricted common translation along ker R and no separate normalization of the second layer. We use neither moment constraints nor width tests after this translation. We only forbid differences in the projective directions of H and zero sums of three distinct affine points. Three trits from {1,2} can sum to zero only if all three are the same, so such a triple lies in one layer; forbidden differences are tested also across the layers.

pair.cpp uses the explicit 54-site product of nine-element domains, branches on a smallest remaining domain, forbids lifts incompatible with each new assignment and the unique third lift when two sites of a triple are fixed. physical.cpp is an independent direct test: it takes just the literal normal, R and the 46 actual points, constructs the 486 physical sites by testing all 729 vectors, and computes forbidden differences and affine third points directly on six-trit labels. It uses descending physical point order, its own tie break and a different fixed first lift. Both abort nonzero on budget exhaustion.

| u | h | 54-site nodes | independent 486-point nodes |
|---|---|---:|---:|
|1012|211121|199,888|206,623|
|1222|220100|203,576|200,462|

Both implementations reject both directions. PAIR.txt includes the literal physical inputs, hashes and exits. This settles the rank-three alternative as well.

## Independent verification

The original `d1first.tar.gz` has SHA-256 `cd9097344c97091c18a399f9db52cd51ca7da56badc15ae2b668f4902d647644`. The arithmetic checks, both implementations for the two 10-cut directions, and both complete leaf enumerations for the 16-cuts were independently rerun. The inherited source files matched the earlier audited package exactly. See `independent-replay.log`.

## Replay

With Python 3.10+ (assertions enabled) and GNU C++17:

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py

The small arithmetic, both H10 implementations, and both H16 complete-leaf checks are rerun. The bundled common.py, search.cpp, sweep.py and groups.json are unchanged from the first package. If desired, python3 -B -S -u sweep.py repeats the previous 30-direction local search including the early positive stops. No large rank census is repeated.

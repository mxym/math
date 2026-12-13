# Excluding the positive exterior twelve-cut model

Author: Zhang, Yongxian.

## Theorem

Suppose X is a 118-cap in PG(6,3) satisfying all of the following.

* Every hyperplane has width ≤46 and every projective four-space has width ≤19.
* Every four-space of width 19 has pencil widths 46,43,43,43.
* Every solid in every hyperplane of width ≥45 contains at most eight points of X.

Then its Gram over F₃ cannot be zzᵀ with z an exterior projective point. The new part here rules out a 46-section of type W12. The conclusion is conditional: it does not exclude arbitrary 118-caps.

Throughout, choose any nonzero representative of a projective point; its outer square is independent of the choice. The following references are to commits of mxym/math.

### Dependencies and reduction

There must be a 46-section H. Indeed the two results 977bec411913bbafca5c80ba271e1417ec586772 and 92162703444d8415f28a9fb41fb99e075b82ef40 imply that every 118-cap has a four-space of width at least 19 (if all widths were ≤18, the first result forces a solid with ≥9 points and the second rules that case out). Now apply the hypotheses on pencils.

For any hyperplane with normal n its width is 118−(n·z)² modulo three. Thus all width-46 and width-43 sections contain z; so do all 19-cuts by pencil balance. We use the following previous conditional results, whose geometric hypotheses are exactly available here.

* The low-rank census 58d4729b75a1dc59b6e25ee5e62e624f46211404 with the coordinate reconstruction 8fd4c7254c46258e6d9f2fa546dfc3513da6414e and the reduction and W8 exclusion 1110cc46aab76fc57c44ecae3732da4168e77900. The W20 common point is actual and hence cannot be z.
* The separation and off-z 18-cut result c1b44174c94e130d121ec2acee868768315dcc2f, and W10 exclusion ca8365d2fc78c90edd7882534fdae474d23fa191. **Every** width-46 section must therefore be W12. The six such rows have the same marked geometry: markers.json gives six nonsingular matrices, each checked on the entire 46-point set and on its unique common point z. We use chart (0,327159106), z=121020.
* Every width-45 section has no 19-cut by pencil balance. It lies in a Hill parent by local Hill containment (add49445486c2b428dcb3683525174fd72d747e7, hill44). Within a Hill parent the complete inventory of 45-subsets with four-space bound 18 comprises 56+10,080 choices, all with Gram zero or ttᵀ for a point t (1d44672d654a9d98e9f58776f1d36d38206d8190). In particular **no cut in such a section has size one modulo three**. We also use the relative 20-cut map enumeration of 2db5593d4e13f0815ca68272076e45c6ec20d687, not its 45+45 numerical bound.

The argument has two parts. First we certify additional bounds on 66 physical cuts of H. Then we use one common translation and moments modulo nine to reduce to 81 ordered residue tables. Synchronized cuts and two Fourier equalities exclude every table.

## 1. Three types of fixed cuts

Use H as infinity. Let S be its 46 points. Write h(p) for the size of its cut with normal p and b(p)=1 if p·z=0, otherwise 0. Representatives p have first nonzero trit 1; indices are zero-based lexicographic. The other 72 points have representatives (x,1); write nᵢ(p) for the number with p·x=i. The three corresponding ambient widths are wᵢ(p)=h(p)+nᵢ(p), congruent to b(p) modulo three and at most 45+b(p).

For the 66 directions with h−b=18, the counts are (24,24,24) by the 12 true 19-pencils and the 54 off-z 18-cuts of c1b44174. **The other fifteen 18-cuts are not used as uniform directions.** Here are the new exclusions. The right column of widths refers to a second hyperplane meeting H on the indicated cut.

| h | b | Left flags | Right width excluded | Bank pairs | Remaining required | Largest upper bound |
|---:|---:|---:|---:|---:|---:|---:|
| 17 | 0 | all 50 | 45 | 774 | 44 | 40 |
| 18 | 1 | all 15 | 46 | 162 | 44 | 40 |
| 16 | 1 | just index 108, normal 012112 | 46 | 4 | 42 | 35 |

In the first two rows h−b=17. All three companion widths are now ≤42+b. Hence nᵢ≤25, nᵢ≡1 mod 3 and Σnᵢ=72. The sorted counts are (22,25,25) in each of these 65 directions. In the last row there is no assertion about other size-16 cuts.

### Coverage of the geometry

flags12.py rebuilds S, which is a subset of the fixed Hill cap. In each of the 66 cuts the Hill parent restricts to a 20-set D, since the parent spectrum is 11/20. Write K for the actual h points. In the common five-dimensional vector space forbid the K points, the other points of all their secants, and every point on any solid already containing eight of K. Check all 121 projective directions: the available points are exactly D∖K. Any second parent restricts to a 20-cap with solid maximum eight, hence must restrict to **this same D**. The missing points are not actual points of X.

In each parent, take coordinates on the cut by dropping the first nonzero coordinate of its normal. On the rest of the parent, first scale each point to normal evaluation one and then drop the coordinate, leaving 36 affine labels. The four full-parent generators from verify.py, checked by point action, put the 308 parent 20-cuts in charts 0,2,8, with explicit inverse words. Normalize charts 0 and 2 to chart 0, and chart 8 to chart 8. As verified in 2db5593d, the two target direction sets are inequivalent. The script regenerates all required maps M of the 20 directions up to overall sign: 160 for 0→0, 160 for 2→0, 720 for 8→8. The enumeration builds an independent basis, tries every compatible image up to a common sign, tests newly spanned directions, and checks the whole 20-set. Every map is checked to take the full 36 labels to u+εA for A the target labels and ε=±1.

Fix any one such normalization on the left. It extends to the ambient space by completing a basis. On the right the relative identification on the common cut is **not** fixed independently. For a right map matching all actual K points, the normalized affine labels become ε(Mx−u): the translation and sign are absorbed in the right transverse vector f, keeping the left vector e unchanged. Indeed if the initial right transverse vector is f₀, replace it by ε(f₀+u) and rescale each representative by ε. The other overall sign of M is likewise absorbed. This justifies the following right inventories.

* For width 45, expand the deletion masks in verify.log by the full-parent generators. Check all 10,136 distinct masks against cardinality and the 18-bound. By the cited inventory count this is exhaustive. After any relative map the normalized right subset belongs to this same inventory in the target Hill parent. Keep every entry with exactly the required K. No z incidence on the right is needed here.
* For width 46, put the right marked section in the same W12 model by the verified matrices. Take every right cut through the true mark of size 18 or 16, as required. A size-16 source with more spare points than the four needed cannot be identified with index 108, since this spare-point test depends on K alone. Use **every** relative map above and retain every resulting affine bank with the indicated K in the target chart. After selecting the through-z source cuts it is safe to forget the mark in this join: not requiring its precise position to match can only add cases. This relaxation does not change the physical mark used later in the moment argument.

Only identical normalized right point sets for a given target and actual K are merged. In particular the right cut need not have the same normal index as the left.

### Residual capacity and independent check

The fixed affine banks on e,f are A,B. On e+f and e−f the two candidate sets are the complements of A+B and A−B in F₃⁵. These exclusions are the remaining points of the cross-bank secants. Within either ray, differences along actual K points conflict. For opposite rays, labels c,d conflict if −c−d is in A or d−c in B. Every such pair is collinear with a fixed point. Partition these colored candidates into cliques of conflicts; at most one point from each clique is available. The remaining number required is 118−h−|A|−|B|.

cliques.json stores [normal index, target chart, K, A, B, two residual sizes, clique list], with lexicographic vertices on e+f followed by e−f. direct.py independently rebuilds the seven-coordinate fixed points and both pools by actual projective secants, checks the entire partition and all 28,182 within-clique pairs by physical collinearity. As local positive controls it verifies 75-, 75- and 77-point caps by adjoining one residual point to each of three fixed configurations. These are not 118-caps. The table reports all 940 joins, not a sampling.

## 2. Ordered residues from one origin

Let centered lifts be 0,1,−1. For any integer u, the polynomials u³ and 2u²−u⁴ give respectively the centered residue of u and the indicator of 3∤u modulo nine, by substitution. Define

    O(p) = (n₁−n₂)/3 mod 3,
    E(p) = (117+b−h−n₀)/3 mod 3.

For O sum the cubic identity on the 72 exterior labels. The sum is zero modulo three because the mixed column of the ambient Gram gives Σx=0. For E use the even identity on the exterior labels and on S, subtracting its value on z. The sum is congruent modulo nine to

    (72−n₀)+(46−h)−(1−b) = 117+b−h−n₀,

and vanishes modulo three by the ambient Gram. These identities use ordinary dot products of centered representatives. Reduce powers of p by pⱼ³=pⱼ on that grid. Since the polynomials vanish modulo three, every reduced coefficient is divisible by three by interpolation on the full ternary grid. Dividing coefficients by three **before** reducing modulo three yields polynomials for O of degrees 1,3 and E of degrees 2,4, with individual exponents ≤2. There are 56 and 111 coefficients respectively.

For h−b=18 the values are O=0 and E=1. For h−b=17 the counts are a permutation of (22,25,25). The unique low phase is −O and E=2−O². A single translation of the affine coordinates sets this low phase to zero at the six independent normals

    000011  000101  001000  001122  010002  100112.

Indeed the six dot products of the translation vector can be chosen arbitrarily; the map (x,t)↦(x+tv,t) fixes H pointwise, including z. We reapply the identities in this translated frame. We do not rephase any other direction or impose that the origin be unoccupied.

The 66 uniform constraints on O have rank 49. Adding the six origin constraints increases it to 55, giving three solutions. For each of these, the 131 prescribed E values give a consistent system of rank 108, leaving 27 solutions. This is 81 distinct ordered tables. Each determines all the residues modulo nine:

    n₀ ≡ 117+b−h−3E,
    n₁ ≡ 5(72−n₀+3O),
    n₂ ≡ 72−n₀−n₁.

Here 5 inverts 2 modulo nine. In each direction list all nonnegative triples in these classes summing to 72 with widths ≤45+b, imposing the previous two count restrictions. The extra cut 108 is held back for a separate test.

## 3. Synchronized full phases

Call a phase full if its width is 45+b. Fix a proposed full phase i on p. For each projective line through p in the dual of H choose one other direction q. At any phase j on q the phases of p+q,p−q are i+j,i−j, multiplied by the appropriate sign on normalization. The four ambient widths sum to 118+3k for the size k of their common four-space. The residue of k modulo three follows from the four widths modulo nine. It is independent of which remaining triples are used to read the residues. In particular the code may read the first surviving triple of each other direction.

* If b(p)=0, the full member has width 45. No k may be one modulo three, by the 45-section theorem.
* If b(p)=1, the full member H′ has width 46. It must be W12 with the **same** mark z. Its common cut with H has size h(p). On the line just chosen, let s=(Σh−46)/3, the number of points of S in the common solid. Record the triple
  (s, b(q), sorted residues of the three values k at j=0,1,2).
  Compare the multiset over all 121 lines with the corresponding multisets in the physical W12 model. Try every cut of size h(p) through z there (size 19 is already uniform and cannot be full).

For the second comparison, restriction onto H∩H′ identifies the common solid normals on H modulo p with those on H′ modulo its cut normal. In H′ each such solid lies on the common cut and three other cuts, exactly those given by the three j values. The common solid size is the same on both sides. Since z is in the common cut, b(q) tests whether this solid contains z. Thus each tuple must match and so must the multiset; no preassigned point map across these lines is required. The four widths used in a single cell are never independently rephased.

Drop only triples placing a full phase where the corresponding test failed. A direction with no triple rules out the table. The width-45 test excludes 66 tables; the width-46 test excludes two more. Of the remaining thirteen, eight require a width 46 at normal 108 for every surviving triple there, contrary to §1.

## 4. Energy of the last five

Put e(p)=Σᵢ(nᵢ−24)²/6. For the indicator of the 72 affine labels in F₃⁶ the squared modulus of the unnormalized Fourier coefficient at either p or −p is 9e(p): expand |n₀+ωn₁+ω²n₂|² with ω a primitive cube root. Parseval gives

    Σₚ e(p) = (729·72−72²)/18 = 2628,

where p runs over projective directions. For **each actual point** a of S, projection of the 72 labels modulo a is injective: coincident labels would give a forbidden secant in direction a. The quotient has dimension five and its frequencies are the p annihilating a. The same calculation gives

    Σ_{p·a=0} e(p) = (243·72−72²)/18 = 684.

Sum over the 46 actual points, then subtract nine times the first identity. This forces

    Σₚ (h(p)−9)e(p) = 46·684−9·2628 = 7812.

For h≥9 take the largest energy of any remaining triple, for h<9 the smallest. This independent relaxation gives an upper bound of 3366 for three tables and 4239 for two. All five are impossible. This completes the conditional exclusion.

## Replay

Use Python 3.10+ with assertions. The earlier rank census and 45-subset generation are cited inputs. The 940 joins and the entire ordered-residue argument are regenerated.

    sha256sum -c SHA256SUMS
    python3 -B -S flags12.py > f && cmp f flags12.log
    python3 -B -S direct.py > d && cmp d direct.log
    python3 -B -S moments.py > m && cmp m moments.log
    sha256sum -c SHA256SUMS

profiles.json contains [free coefficients, O string, E string, exclusion test, index or energy upper bound] for every one of the 81 tables. All vector and normal indices use the original marked chart, not the temporary charts of the bank computations.

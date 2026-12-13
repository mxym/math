# Local projections at an empty first-half position

Assume the [nonconstant two-partition hypotheses](https://github.com/mxym/math/blob/b12894a26d1865d08642d50b3069dd43a650f4c3/research/theory-2026-12-13/sidon12-size76-40-nonconstant-two-partitions/README.md): a 76-point binary Sidon set in dimension twelve, width at most 45, nonzero sum, second-weight-bit polar rank ten, q(a)=0 at the nonzero radical element, split 36+40, projected 40-side rank two, λ=1/8, Z empty and L(t)=c+⟨t,T⟩ nonconstant. Consider a cell with **Aᵢ=0**, i.e. the signed parity vanishes on the entire L=0 half. We classify a local relaxation for sizes 4, 8 and 12. This does not treat size 16, nor does it assert that any local example admits all chart conditions or a global lift.

**At size twelve there are only three local models.** The projected multiplicity cost ρ is 0, 1 or 2. Every coincident pair has opposite ξ signs. There are 8−2ρ signed high positions, with the additional location constraints in §4.

## 1. Local data

Use only the following necessary conditions for a single list Y of n K-values (K is the binary six-space) and a sign row f on its **indices**, where bit one means negative:

* Y has sum zero. At most three unordered pairs project to equal entries. For n=12 the affine span is all of K by the nonprincipal trivial-sheet bound eight, as in the [earlier twelve-index dictionary](https://github.com/mxym/math/blob/0ed664ccede41018954b6ec4d4437de892f35443/research/theory-2026-12-13/sidon12-size76-40-constant-one-six-positions/README.md), §2; its code duality argument does not require a constant L.
* The signs have even negative count. For the evaluation row e(t)=(⟨t,y⟩:y∈Y), the signed coefficient v(t)=n−2 wt(f+e(t)) has magnitude 0, 4 or 8. The support of g=v/4 mod 2 is contained in S₁={L=1}. We do not yet impose that the high set H={t:|v(t)|=8} lies in the positive quadric.
* Let ρ be the coincident pair count, m that count weighted by sign products, h=|H|. Then Parseval gives

      wt(g)+4h = 4n+8m.

The polar of g is M=∑ yyᵗ. The quadratic g is divisible by L with affine quotient (use L as one of the bits), giving rank M≤2. At rank two, N=im M is a plane containing T, and the support of g is a single affine four-flat obtained by prescribing the frequency on N. It has size sixteen. At rank zero g is zero or L.

## 2. The twelve-index dependency columns

Write G for the matrix with columns (1,y). At n=12 it has rank seven and GGᵗ has rank equal to that of M. Sylvester's inequality gives rank M≥14−12=2. Hence the code C=ker G has dimension five and is self-orthogonal: its hull has dimension 7−2=5, by taking the radical of the row space. The all-ones row belongs to C by the zero sum.

Choose a generator of C beginning with ones, so its columns are (1,xⱼ) for a multiset V in a binary four-space. V spans affinely. Affine equivalence of V and affine equivalence of Y are the same classification, since code permutations preserve the all-ones row and the orthogonal code (see the cited dictionary). The weight-two words of C count the coincident pairs of Y. The two lists need not have the same multiplicities.

Self-orthogonality implies that the indicator of the **odd multiplicity support of V** is orthogonal over the binary field to all monomials of degrees at most two. This space of monomials has dimension eleven. Its five-dimensional orthogonal complement consists of the affine functions: each product has degree at most three and therefore even total. Thus the odd support is empty or an affine hyperplane; it cannot be all sixteen points.

For an even sign row write its syndrome α=∑_{j:fⱼ=1} xⱼ. The kernel on even rows is C⊥, exactly the affine evaluation words on Y. The bound excluding magnitude twelve is equivalent to α≠0. For such a syndrome,

    h = number of unordered pairs of indices j,k with xⱼ+xₖ=α.

Indeed each such weight-two row differs from f by an affine evaluation. Its linear part is unique since Y affinely spans. Conversely a magnitude eight gives exactly one weight-two row up to the constant flip, choosing the lighter of the row and its complement. Distinct pairs do not give the same linear part, since two weight-two words cannot be complements here.

We also have

    h = 8+2m

from weight sixteen and Parseval. The next argument uses only this equality, the nonzero syndrome, and the two stated restrictions on V.

## 3. The three types

### Empty odd support

There are five or six distinct values in V. Five give an affine basis with multiplicities 4,2,2,2,2. Each doubled value gives a weight-two word, too many. Six give all doubles. Among the six distinct values there is a unique nonzero augmented dependency, necessarily of weight six or four.

For weight six the fifteen distinct-value pair sums are all different and the binary evaluation code on the six values has no word of weight one. Thus ρ=0 and h should be eight, whereas every nonzero syndrome gives four pairs.

For weight four there is a plane plus two outside values a,b independent modulo its direction (with origin on the plane). The only weight-two words of C are the two doubled positions at a,b. Indeed the possible bit patterns on the six values have even weight on the plane and arbitrary last two bits by the dependency. Denote the parities of the signs on the two outside pairs by u,v. They are also the two quotient coordinates of α, since f is even. Thus m=(−1)^u+(−1)^v. A nonzero plane direction has eight pairs in V, every represented direction outside has four (each distinct-value pair counted four times). The required h=8+2m is twelve when u=v=0 and eight when u≠v; neither is possible in the corresponding coset. The remaining case u=v=1 forces α=a+b, since this is the only represented sum in that coset. This gives **ρ=2, h=4**, both pairs negative.

### Odd support a hyperplane

There is one copy of every point of an affine hyperplane, plus two added pairs at possibly identical positions. At least one added pair must be outside. A weight-two word must vanish on the original hyperplane, since a nonzero restriction would have at least four ones. This determines the multiplicities below.

* With one pair outside at a and one inside at b, there is one weight-two word, at a. If α is parallel to the hyperplane, f has even weight on that pair and h should be ten. But there are only four pairs on the original eight and two additional pairs from b in that direction. An outside α instead needs six pairs; the two copies at a give only two pairs unless α=a+b, which gives six. Thus **ρ=1, h=6**, with a negative pair.
* With both pairs outside, ρ=0 and h should be eight. An outside α has just four pairs, one per added copy. For a parallel direction there are four pairs on the hyperplane and four more only if the two added positions a,b are distinct and α=a+b. Thus **ρ=0, h=8**.

Each of these three descriptions is one affine type of V: the plane with two independent outside values is fixed up to affine change, and the affine maps preserving a hyperplane act transitively on one inside and one outside point, or on two distinct outside points as appropriate. For the latter assertions choose a linear basis in its direction then choose the image of one outside point; a prescribed nonzero difference of two outside points can be included in the basis. The unique admissible syndrome α transforms as a vector since f is even.

## 4. Actual models, fixed L and sign multiplicities

Here are physical representatives in integer bit coordinates, given in index order, with the four-bit dependency columns in the same order. The all-ones row is implicit. These matrices can be verified by direct multiplication and rank, or by controls.py.

| ρ | twelve entries Y | columns V | one sign mask f |
|---|---|---|---:|
|0|0 8 4 13 2 10 6 15 32 33 48 49|15 9 10 12 7 1 2 4 8 8 0 0|17|
|1|1 2 3 4 5 6 7 8 16 24 32 32|14 13 11 7 1 2 4 8 8 8 0 0|1031|
|2|0 1 2 3 4 5 8 9 16 16 32 32|7 7 1 1 2 2 4 4 8 8 0 0|1280|

The syndrome is 8 in all three coordinate models. Within each model every sign row with that syndrome is f+e(u), up to overall flip, for one of 64 frequencies u. This translates the functions of frequency without changing their weights. In particular the displayed examples verify that the selected syndromes do attain the required parity weight locally. The four possible support flats are the four translates of N⊥. **For a prescribed g** (not just L), its translations that preserve it are precisely the sixteen members of N⊥. Thus all sixteen phase rows modulo overall sign must be considered before any further tests. These are indexed sign rows, not classes under permutations of repeated positions.

For each nonzero x∈N let bₓ be the constant value of ⟨t,x⟩ on the support of g. The three possible containing hyperplanes are ⟨t,x⟩=bₓ. The table gives the corresponding counts of H inside them, in the listed order. For the three representatives these follow by evaluating the displayed f; an affine change of Y and a frequency translation preserve the counts with the hyperplanes transported.

| ρ | nonzero x in N | H for the displayed f | counts |
|---|---|---|---|
|0|1,18,19|0,13,29,36,40,44,45,61|4,2,2|
|1|8,16,24|12,20,28,44,52,60|2,2,2|
|2|1,14,15|0,16,32,48|4,0,0|

In a joint problem the actual x must equal the shared T and bₓ=1+c in the common coordinates. The counts are not independent choices at different cells. All further requirements (in particular the marked quadric and actual W) remain in force.

## 5. The smaller empty positions

The same elementary tests give an auxiliary short list.

**Size four.** Zero sum gives either an affine plane or two doubles at distinct values. The plane has rank two; the sign row is affine on it by evenness, so g has weight sixteen and H is empty. For two doubles the pair products agree, giving g=0 if both products are negative and g=L if both are positive. In the latter case T is the difference of the two projected values.

**Size eight.** An injective projection has affine dimension d≥3; the augmented rank bound 2(d+1)−8≤rank M gives d≤4.

* For d=3 it is an affine three-flat and M=0. An affine sign gives h=8, g=0. A nonaffine sign gives h=0, g=L since magnitude eight requires all terms to agree and Parseval gives weight 32.
* For d=4 the rank is two. Its dimension-three dependency code contains the all-ones word; all six other nonzero words have weight four since there is no coincidence. In a generator beginning with ones, each of the four remaining two-bit column values occurs twice (the three nonprincipal character sums vanish). Selecting any two values gives a dependency. Hence the physical points are four parallel pairs; their starts modulo the common direction form an affine basis by dimension. Here h=4 by Parseval, so the sign is affine.
* For a noninjective list, removing a double leaves six distinct points of sum zero unless there are two disjoint coincidences. Six distinct such points have exactly the all-ones dependency (a proper even dependency would force a coincidence) and moment rank four, impossible. This argument includes a single tripleton. Three disjoint coincidences would force a fourth by zero sum. Thus exactly two doubles occur, with the other four forming an affine plane. We have rank two and h=4+2m. Nonzero h requires affine signs, hence m=2, h=8 and d=3. Otherwise h=0 and both pairs are negative; d can be three or four.

For rank-two eight-cells with h>0 the high set is a single coset of the annihilator of the affine direction, by equality of the eight summands. It therefore lies over one fixed restriction to N (the image of M lies in that direction), different from the restriction selecting g=1. Of the three possible containing hyperplanes of g exactly one contains H; the other two miss H. Again the actual hyperplane must be the common S₁.

## 6. Reproduction

Run python3 -BS controls.py with assertions enabled and compare controls.log. It recomputes all dependency words and syndromes for the twelve-entry rows, and independently checks all even sign masks modulo overall sign by literal character evaluation. For shorter cells it checks representative lists with both possible dimensions in the two-double eight-cell case. The controls assert no compatibility across cells.

# Two doubled sites force a mixed 27-point layer

Author: Zhang, Yongxian.

## A quotient lemma

Take a multiset of size 72 in V=F₃⁴, with each multiplicity at most two. Assume its first moment and its matrix of second moments are both zero in F₃. Suppose exactly two sites are doubled. For a projective nonzero linear form h, call the direction balanced when each residue contains 24 entries, counted with multiplicity.

**At least three unbalanced projective directions distinguish the doubled sites.** In each such direction some residue contains 27 entries. That residue has either 27 distinct sites, or exactly 26 occupied sites with one double and one missing site.

Translate the midpoint of the doubled sites to zero and call the translated sites ±δ. The moments are unchanged since the total is a multiple of three and the original first moment is zero. Translation merely relabels the three residues of a direction, and whether the doubled sites are distinguished is unchanged.

There are 11 unoccupied sites E. Define the integer function

    σ = 1_E − 1_{δ} − 1_{−δ}.

This is the uniform multiplicity one on V minus our multiplicity function. Its sum is 9, and its first and second moments vanish modulo three, since they do so for the full space as well. For any h, write t_j for the sum of σ on h=j. Each t_j is divisible by three: compute it modulo three by summing σ(v) times 1−(h(v)−j)² over v. The bound t_j≥−2 therefore implies t_j≥0. Since Σ t_j=9, the possible triples up to permutation are (3,3,3), (6,3,0) and (9,0,0). The actual counts are 27−t_j, so an unbalanced direction has a residue of count 27.

Choose a complement U to ⟨δ⟩, and let ω be a primitive complex cube root of unity. Set

    F(y) = Σ_{t in F₃} σ(y+tδ) ω^t,    y in U.

Its support has size at most 12: the 11 missing sites account for at most 11 fibers over U, and the doubled sites belong to the same fiber. Moreover F(0)=1_E(0)−ω−ω²=1_E(0)+1 ≠ 0.

The projective directions distinguishing the two sites have the unique normalization h(δ)=1. Write h(y+tδ)=g(y)+t with g∈U*. The Fourier coefficient Σ_y F(y)ω^{g(y)} equals Σ_j t_j ω^j, nonzero precisely when the direction is unbalanced. If there were at most two nonzero coefficients, Fourier inversion on U would express the nonzero F as a sum of at most two scalar multiples of distinct characters. One character never vanishes; two can cancel only where their quotient takes a prescribed value. A nontrivial character on U has fibers of size nine, so this would give support at least 27−9=18, a contradiction.

Finally, in a direction with h(δ)=1, each layer contains at most one of the doubles. If t_j=0, its numbers of missing and doubled sites are equal. This proves both alternatives for the layer. No assumption about the linear span or relative positions of E was needed.

## Application to the first marked section only

Use the setting of mxym/math 91ee3a26fee9ece670d3849306d8f116a54c12aa and 8ce9f4a89384a5cdba085ae7f554b3449b58caab. In detail, let X be a putative 118-cap in PG(6,3), all four-spaces of size at most 19, and all 19-pencils of widths 46,43,43,43. At infinity let H be the canonical width-46 presentation (0,21201328,55), or one of its eight indexed presentations transported by the specified maps. In canonical coordinates the finite labels x have sum a=010120 and zero sum of outer products, and b=122000 is also a cap point at infinity. At each 18-cut in H with normal s satisfying s(a)≠0 require the other three widths to be at most 43.

Take R with rows 000001,000110,012122,101002. Its kernel is the vector span of a,b. For the multiset of R x the two moments vanish by R a=0 and the assumed second moment. Each fiber contains at most two points: among lifted pairs (i,j) in any fiber, repeated i or repeated j would give a difference in a forbidden direction b or a. Three pairs would each use all three trits in both coordinates, making the sum of the three affine lifts zero. If there are two, their difference is along a+b or a−b.

**Suppose this projection has exactly two doubles.** Of the forty projective directions h on V, the physical normals Rᵀh cut H in 19,16,10 points with multiplicities 8,30,2. The eight 19-cut directions are balanced by the pencil assumption. Hence among the three or more unbalanced directions distinguishing the doubled sites, at least one cuts H in sixteen points. In this direction a layer with 27 entries must occur.

It remains to justify that this layer cannot consist of 27 different sites. The earlier single-layer tests apply here even though outside that slice the projection is not injective:

* Use the **original physical residue**, not the translated residue in the quotient argument. For a nonzero residue the width-43 hyperplane containing the layer has all its four-spaces of size at most 18, by the earlier Gram argument. In that argument any 19-cut there would contain the line ⟨a,b⟩; the estimate eight points at infinity plus at most nine in the slice needs only injectivity within the tested layer. For residue zero the bound used was just 19.
* The specialized strip test uses the three known exterior histograms and the other 45 finite points counted with multiplicity. It did not require distinct projection outside the tested slice. Thus the 30 nonzero-residue exclusions and 28 zero-residue exclusions from the first computation still apply.
* The two remaining zero-residue tests (0120 and 1102) were completed in the one-double proof. For each admissible physical first layer, the 54 coarse sites outside it included at least 16 where **every** possible lift conflicts with the layer. These sites cannot support even one point, so this bound still contradicts the current total of 11 missing sites.

Consequently a 16-cut direction distinguishing the doubled sites must have a layer of 27 actual points on **26 distinct sites: one double, one missing site and 25 singletons**. The doubled point in this layer and the doubled point outside it are different coarse sites. The layer need not have nonzero residue in the original coordinates. No exclusion of these mixed layers or of the two-double case is claimed, and the numerical application is not transferred to other marked sections.

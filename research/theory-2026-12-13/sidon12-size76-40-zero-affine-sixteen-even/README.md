# The sixteen-cell cannot have a nonzero parity function in the zero-affine branch

Consider a binary Sidon set of size 76 in dimension twelve, of affine hyperplane width at most 45, with sum g nonzero. Assume polar rank ten on g⊥, second weight bit q(a)=0 at the nonzero radical element, split 36+40, and rank two for the projected second moment of the 40-list on X=ker(a)/⟨g⟩. Use the [positive chart](https://github.com/mxym/math/blob/46f7eb2c50f0007057efe773e271195080c002cf/research/theory-2026-12-13/sidon12-size76-40-positive-high-parity/README.md) with

    λ=1/8,    Z empty,    L identically zero,    cell sizes (16,8,8,8).

For the 16-cell P, its signed cell transform divided by four is **identically even**. Equivalently b_P=0 in the notation below, and in particular the 16-cell second moment on K is zero. This excludes the nonzero case b_P=16 only, not this entire profile or any other affine L.

## 1. Data used

By the [repeat lemma](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md), write X=Y⊕W, Y=K⊕B with dimensions 6,2,2 for K,B,W respectively. The marked character ξ has negative points u,v of W and w=u+v. The four actual cells indexed by B have direction space E=K⊕W and sum zero individually on X. All lists count indices, including repetitions. Let ρ count unordered index pairs on the 40-side projecting to equal Y coordinates, so ρ=1 or 3. On Y the entire 40-list pair histogram has parity the indicator of K (the label-zero subspace). Each nonzero direction there has capacity eight, since it can lift to four directions of X, each of capacity two.

For a cell I in E and t in K*, define

    v_I^η(t)=∑_{(y,z)∈I} η(z)(−1)^(t·y),       η=ξ or the trivial character 0,
    g_I^η=v_I^η/4 mod 2,      b_I=wt(g_I^ξ),     M_I=∑ yyᵗ,     A_I=im(M_I).

By §§1–2 and 4 of the [eight-cell lemma](https://github.com/mxym/math/blob/d96b812f278f9d9feeac5a1e02f2e348c494460b/research/theory-2026-12-13/sidon12-size76-40-positive-zero-L-no-12-12-8-8/README.md), which use no companion of size twelve for the individual eight-cell statements, both functions have polar matrix M_I and every eight-cell satisfies b_I≥16. The positive-chart parity result gives exactly one g_I^ξ equal to one at each t. Thus b_P≤16. A nonzero quadratic Boolean function in six variables has weight at least sixteen. Suppose b_P≠0; all four weights now equal sixteen. Equality in the quadratic sign bound forces each A_I to have dimension two and each one-set to be an affine coset of its annihilator.

The four planes A_I intersect pairwise nontrivially, since otherwise the equations of two affine one-sets could be solved simultaneously. Their total span has dimension at most three. Indeed take two distinct planes with common line r (otherwise done). Any plane not containing r is spanned by its two different intersections with these planes, hence lies in their three-space. In its presence no plane through r outside that three-space can meet it. If all planes contain r, distinct planes must prescribe opposite values on r for their affine one-sets to be disjoint. There can then be at most two distinct planes.

On the trivial sheet the four full extensions at each nonzero t have magnitudes at most eight and are divisible by eight, by the positive-chart hypotheses. Four-character orthogonality gives ∑_I v_I^0(t)²≤64, so a magnitude eight forces all other cells zero there. Also ∑_I g_I^0(t)=0 over the binary field, at zero as well since 40 is divisible by eight. These tests are invariant under independent K translations of the cell lists.

## 2. Shapes of the three projected eight-cells

Use the individual equality alternatives of §4 in the eight-cell lemma. Denote by D the direction span of the projected cell in K and write A=A_I. The following lists describe the projections up to translation, not the lifts. In particular, one does not choose different coordinates on K for the different cells.

**G.** There is no Y coincidence. In E there are two complementary affine planes whose direction planes V,V′ are disjoint and whose offset q lies outside V+V′. Indeed the cell has affine dimension five and consists of two planes. The kernel of projection on this span is ⟨w⟩. It lies in V+V′, since every vector of q+V+V′ is a pair direction. Its components in V and V′ are both nonzero, again by injectivity. Thus the projected two planes share a direction k≠0 and give four whole pairs at displacement k, spanning D of dimension four.

Modulo ⟨k⟩ the four distinct points affinely span a three-space. Their sum is nonzero there; write s for a lift. Summing yyᵗ in the four pairs gives ksᵗ+skᵗ, so A=⟨k,s⟩. For fixed A,D,k choose any s in A outside ⟨k⟩ and x,y giving a basis of D/A. A representative is

    {0,k} + {0,x,y,x+y+s}.

To see uniqueness up to translation, project the four points in D/⟨k⟩ further along the line of s. No two can differ by its nonzero element, since the other two would sum to zero. Thus they form a transversal of four pairs. Its sum condition selects exactly eight of the sixteen transversals (odd number of upper choices relative to a linear splitting). No nonzero translation stabilizes the four points, since two parallel pairs would sum to zero. All eight possibilities are therefore translations of the representative. Every within-cell pair count is even: the four k pairs are joined by cross pairs between two whole k-fibers, giving multiplicities two per displacement from each such combination.

**B.** There are two coincident pairs on Y, necessarily disjoint. Their four remaining singletons have sum zero and thus form an affine plane; translate it to a linear plane. The doubles have vanishing binary second moment so this plane is precisely A. Write the list

    A, x,x, x+k,x+k,

where k≠0 and both x and x+k are outside A. If k∈A then D has dimension three (B3). Otherwise D has dimension four (B4). In either case x is any point of D outside ⟨A,k⟩; choices differ by an element of A, possibly followed by interchanging the doubles. Translation by an element of A preserves the plane. Again all pair counts are even: each nonzero plane direction is used twice, pairs involving doubles at different positions contribute evenly, and the doubles give two pairs at zero.

At most one B cell can occur, because ρ≤3. We now know the projected P list has odd pair count in **every** direction of K, including zero: only within-cell pairs contribute at label difference zero.

## 3. A small normal form for P

Let O be the set of odd-multiplicity points of P on K. For every nonzero y the parity of the unordered pair count is unchanged on passing to O. There must therefore be at least 63 pairs in O. The only possibilities for repetitions in P are one doubleton, one tripleton or three doubletons; the last would give |O|=10 and only 45 pairs. Hence

    P = O plus two extra copies of p,       |O|=14.

If p∈O then P uses three coincidences and no B cell is possible. The set O has sum zero and second moment M_P.

Here is a direct classification of such O. Let ℓ(y) be its unordered pair count, m(y)=(ℓ(y)−1)/2 for y≠0, m(0)=0. Then m is nonnegative integral of mass (91−63)/2=14. Write hats for unnormalized transforms on K. Expanding the square gives

    Ô² = 12 + 4 m̂ + 128 δ₀.

Off zero, |Ô|≤√68 and Ô is two modulo four by the zero sum. Thus |Ô|=2 or 6, and m̂=−2 or 6. Since ∑m̂=0 and m̂(0)=14, there are fourteen sixes and forty-nine minus twos. Parseval gives ∑m²=14, so m is an indicator. Squaring m̂ and inverting gives

    m*m = 12δ₀ + 4m + 2,

where the final term denotes the constant function. In the Cayley graph with this neighbor set, the fourteen neighbors of zero induce a six-regular graph. Two distinct nonadjacent neighbors x,y have exactly two common neighbors, namely 0 and x+y, both outside the induced graph. Thus each induced component is a clique and there are two cliques of size seven. Adjoining 0 to either gives a subspace: for different nonzero x,y in the clique, x+y is a neighbor of 0 adjacent to x. Hence K=U⊕V for two three-spaces and the neighbor set is the union of their punctured axes.

It follows from the transform of m that |Ô|=6 at every nonzero frequency killing either axis. Project O onto U. The eight fiber sizes have sum 14 and square sum (196+7·36)/8=56. Each has form (14+6s)/8 with s a sum of seven signs, so lies in {1,4,7}. These two moments force seven ones and one seven. The same holds on the other axis. Translate P so that the heavy row and column meet at zero. If the center were absent, O would be the punctured axes and have zero second moment (all degree-one and degree-two sums on a three-space vanish modulo two). Otherwise the only shape is the punctured axes toggled on a rectangle {0,e,f,e+f} with nonzero e∈U,f∈V. Indeed the heavy row and column each miss one off-center position and the remaining point is forced at their complementary corner. This shape has A_P=⟨e,f⟩, as the rectangle contributes efᵗ+feᵗ.

Choose bit coordinates U low, V high, e=1, f=8. Then

    O = {0,9,2,3,4,5,6,7,16,24,32,40,48,56}.

The choices of p are represented by 0,1,2,9,10,18. Each coordinate on its axis is zero, the marked nonzero vector or another vector; linear changes fixing each mark are transitive on the last class and the axes may be interchanged. This single coordinate change transports all cells.

## 4. Exhaustion in the common six-space

Run `python3 -BS verify.py` with assertions and compare with verify.log. No other inputs or packages are required.

* For each P, generate all possible annihilators H=D⊥ of dimension two or three as actual subspaces in K*. The routine `spaces` starts with the zero space and extends by every outside vector, keeping the sorted nonzero set; it finds 651 planes and 1,395 three-spaces. The nonzero elements of H are exactly the positions of magnitude eight for this eight-cell (all terms equal). They must be zeros for P. Enumerate all planes A≤D meeting A_P nontrivially and every k allowed by §2. In particular B4 uses x outside ⟨A,k⟩, not merely outside A. Compute the trivial spectra directly on the lists by a six-stage Hadamard transform. Discard any row bright at a nonprincipal eight of P.
* Three rows must obey the pairwise plane intersections, total span bound and nonzero magnitude-eight conflicts of §1. The span bound is applied by requiring at least eight points in the common annihilator. Look up the third row by the exact XOR identity of the four magnitude-four masks. At least two rows are G; the G row indices can be required to increase, since no repeated row can occur (its high set is nonempty) and the three remaining cell labels can be permuted arbitrarily by the linear group of B once P is labeled zero. All three permutations of the label-difference tests are imposed.
* For two lists A,B write c(A,B) for the 64-bit mask of parities of the histogram of all index choices A×B by their sum. Let X₁,X₂,X₃ denote the three row representatives. The true y coordinates can differ from these by translations r₁,r₂,r₃; P has already been fixed. The first two nonzero labels of B are independent. The shear adding a linear map B→K to the K coordinate can cancel r₁,r₂ while fixing P, leaving r=r₁+r₂+r₃ on the third cell. Equivalently in every complementary pair of histograms the relative displacement is this same r. For each {i,j,k}={1,2,3} the parity off K requires

      translate_r c(P,Xᵢ) = c(Xⱼ,Xₖ).

  The code forms each parity mask by toggling one bit for every actual index pair. It tabulates **all 64** translates, retaining every matching displacement in a second bit mask, then intersects the three displacement masks. There is no orbit reduction in this test.
* For each surviving triple count all within-cell pairs directly. These counts do not depend on r. A nonzero K direction with total above eight is forbidden.

The single columns count G/B3/B4 after individual spectrum tests. Joint columns count GGG/GGB3/GGB4 **before** cross parity. Only the final test uses the capacity eight.

| p | single | joint | triples with some even displacement | displacements | after capacity |
|---:|---:|---:|---:|---:|---:|
| 0 | 78/0/0 | 146/0/0 | 2 | 128 | 0 |
| 1 | 660/0/0 | 4904/0/0 | 0 | 0 | 0 |
| 2 | 24/0/0 | 0/0/0 | 0 | 0 | 0 |
| 9 | 234/0/0 | 12/0/0 | 0 | 0 | 0 |
| 10 | 186/0/120 | 192/0/0 | 0 | 0 | 0 |
| 18 | 132/4/56 | 1072/32/64 | 0 | 0 | 0 |

Both passing triples before capacity are printed with all their input lists. Each has all 64 possible displacements, but direction 9 within K has multiplicities 3,4,4,4, totaling fifteen. Thus neither is possible. This contradiction proves b_P=0 under the stated hypotheses.

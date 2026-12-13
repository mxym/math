# Three possible twelve-cell projections opposite a bright four-cell

Use the [positive-chart setup](https://github.com/mxym/math/blob/46f7eb2c50f0007057efe773e271195080c002cf/research/theory-2026-12-13/sidon12-size76-40-positive-high-parity/README.md): a size-76 binary Sidon set in dimension twelve, width at most 45, nonzero total sum g, second weight bit of polar rank ten on g⊥, q(a)=0 at the nonzero radical point, split 36+40, projected 40-side rank two, **λ=1/8, Z empty, sizes (12,12,12,4)**. Here assume additionally **L identically zero**.

The four-cell is bright by the [dark-case exclusion](https://github.com/mxym/math/blob/77121394b9510ede0d94ec2000a12f993926416a/research/theory-2026-12-13/sidon12-size76-40-dark-four-cell-excluded/README.md). Let D denote its direction plane, W={0,u,v,w=u+v} the common kernel of projection from the eight-space E to K, and ξ the character negative on u and v. We show D∩W=0. In

    J = E/(D+W),    dim J=4,

every twelve-cell must have eight single entries forming an affine three-flat, and **one** of the following patterns off that flat:

| type | remaining entries at J positions | W difference in E/D for doubletons | h |
|---|---|---|---:|
| Q | one quadruple | — | 2 |
| N | two doubletons | same difference, u or v | 2 |
| P | two doubletons | w in both | 4 |

Here h counts signed-chart frequencies of magnitude eight on J* for the given cell, as specified below. The three high sets are pairwise disjoint. These are necessary patterns, not a claim that any lifts to the original set exist.

## 1. Polar rank and the physical coincidence signs

As in the dark-case analysis, the four entries are distinct in E: a repeated point and sum zero would require a second equal-value pair, which is forbidden. Thus they form an affine plane. Translate all cells by one common vector to make this plane D. This preserves the signed parities and magnitudes. Each of its nonzero directions is used twice, so is unavailable to other cells by [pair capacity](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md).

On K* the signed parity functions gᵢ^ξ are the individual cell Walsh sums, weighted by ξ on W, divided by four and reduced modulo two. The parity theorem and L=0 say that exactly one is one at each point. The three twelve-cells have full projected affine span in K: otherwise a nonprincipal trivial-sheet frequency would evaluate to magnitude twelve, above the bound eight obtained by averaging the four full label extensions. For a given twelve-cell write B for the augmented 7-by-12 matrix with columns (1,y), y∈K the projected entries. It has rank seven. By even size and zero sum the first row and column of BBᵗ vanish; its other block M=∑ yyᵗ is the polar matrix of the signed parity. Indeed the even evaluation weight b gives parity 1+binom(b,2) and the fixed ξ offset does not change the polar part. Hence

    rank M ≥ 2·7−12=2.

Each signed parity is quadratic, and none is zero (the four-cell is bright by assumption or by the cited result). The minimum nonzero weight on six variables is sixteen, with equality forcing rank two and constancy on each radical coset by the quadratic Walsh formula. The partition thus gives these equalities in every cell. The four-cell is bright precisely at the t for which the character (t,ξ) annihilates D. Once nonempty, this locus has size 2^(6−dim π(D)) with π:E→K. Its weight sixteen forces A=π(D) to have dimension two. In particular D∩W=0.

Here is a useful consequence **in K**, allowing repeated values. For each twelve-cell, C=ker B has dimension five. Since rank BBᵗ=2, the row space of B meets C in dimension 7−2=5, so C lies in this row space. If two projected entries coincide, the indicator of the pair belongs to C and hence is the evaluation of an affine function b₀+t on the projected entries. Because B times the indicator is zero, Mt=0. Changing by t leaves the signed parity unchanged by the radical property; the constant b₀ also does not alter it since it merely negates a Walsh sum. Flipping two equal signs would change that sum by ±4 and reverse its parity after division by four. Thus every equal-K pair must have opposite ξ signs. In particular there are **no repeats in E** within a twelve-cell.

## 2. The four transforms on J

Use one splitting E=D⊕W⊕J (identifying J with a linear complement). The four-cell projects to four copies of zero in F=E/D=W⊕J. Any twelve-cell projects to twelve distinct points P in F: repetitions in E were just excluded and nonzero D directions are saturated. For each character η of W put

    mη(z)=∑_{(b,z)∈P} η(b),             Fη(t)=∑_{z∈J} mη(z) χ_t(z).

Use 0 for the trivial character and η₁,η₂ for the two other positive-sheet characters, with η₁η₂=ξ. On each of the three positive sheets, except at the principal (0,0), Fη takes values 0,±4. Indeed the four-cell contributes 4, so orthogonality across the four label extensions of this E frequency gives 16 plus the sum of three twelve-cell squares at most 64. The cell coefficients are divisible by four by the zero actual sums, giving the bound. At the principal point F₀=12.

On the ξ sheet the four-cell contributes 4. Since the four-cell is bright there and L=0, the three other sums divided by four are even. Each magnitude is at most twelve by inversion from the full bound twelve; hence Fξ takes values 0,±8. Two cells cannot have magnitude eight together: three nonzero cell terms of magnitudes 8,8,4 can be aligned up to an overall sign by a label character, producing magnitude twenty, and three eights already exceed the squared-energy budget of 144. Thus the three sets of high t are pairwise disjoint, with h=|{t:|Fξ(t)|=8}| for the current cell.

The function Fη(t)/4 modulo two is quadratic jointly on F*, by even evaluations as in §1. Its restriction at η=ξ is identically zero. The pure quadratic part in t therefore vanishes, so every other sheet is affine in t. The three linear parts on the positive sheets add to zero: summing all four restrictions of a quadratic over the four choices of η leaves only a constant. Parseval on J now gives

    ∥m₀∥² ∈ {16,24},    ∥mη₁∥²,∥mη₂∥² ∈ {0,8,16},    ∥mξ∥²=4h,
    ∑η ∥mη∥²=48.                                                   (1)

Indeed the first norm is the weight of an affine function equal to one at t=0, plus (12²−4²)/16=8. The last equality uses distinctness of P and orthogonality over W.

## 3. No triples and the ordinary projection shapes

Use P̂ on F* for the same four transforms. Cubing the allowed values yields

    P̂³ = 16P̂ + 1536δ₀ + 48P̂·1_{η=ξ}.

At a point x=(b,z)∈P, inversion on the 64-element group counts 16+24+12ξ(b)mξ(z) ordered triples summing to x. Those with repeated indices number 1+3·11=34. Each other triple is one of six permutations giving an affine plane through x. Thus the number of planes in P through x equals

    1 + 2 ξ(b) mξ(z).                                             (2)

At a triply occupied z, three different W values occur, two of one sign and one of the other, giving −1 in (2) for the minority sign. Thus triples are impossible.

For ∥m₀∥²=16 the ordinary projected pair count is (16−12)/2=2, so there are two doubletons and eight singles. The affine support of F₀ is a linear hyperplane through zero, hence m₀ has a nonzero period z₀. Its two doubletons differ by z₀. Reading one copy of each value on J/⟨z₀⟩ gives total six, one doubleton and four singles, with nonprincipal Walsh magnitudes two (the coefficients before reduction are twice these). For ∥m₀∥²=24 there are six projected pairs, giving either one quadruple with eight singles or six doubletons.

In the first reduced case and the quadruple case the singles form an affine hyperplane avoiding the heavy point. To see this, translate that single list for this description to put its heavy point at zero. The multiplicity function is cδ₀+1_S on a group of size 4c, with c=2 or 4, |S|=2c and all nonprincipal magnitudes c. Its autocorrelation at each nonzero y is ((3c)²−c²)/(4c)=2c. For y∈S the two terms involving the heavy point use the full 2c, hence S and S+y are disjoint. Every difference of two elements of S stabilizes S (each summand exchanges S and its complement). The stabilizer thus has size at least half the group, so S is its other coset. In the reduced case lift this affine hyperplane back to J. No independent cell translation is used to compare phases.

For the pattern with two doubletons each nontrivial mη has squared norm 8+4qη, where qη counts doubletons whose difference is positive under η. By (1), for η₁ and η₂ the number qη is zero or two. Thus the differences agree under both independent characters, so are equal in W. This gives the N and P alternatives with h=2 and 4 respectively. In the quadruple case the four W values cancel under each nontrivial character, so h=2.

## 4. Eliminating six doubletons

In this pattern dividing m₀ by two gives an ordinary six-cap on J: the nonprincipal Walsh magnitudes are two, hence each nonzero direction occurs in one unordered pair by squaring and inverting. Here h counts exactly the doubletons of ξ-positive difference since ∥mξ∥²=4h. The function mξ/2 is a signing of those h positions and has transform in {0,±4}. Hence h is even.

* If h=0, (1) requires the two nontrivial positive norms to be 8 and 16. But the trivial affine parity is constant one (norm 24), so the two other positive linear parts must coincide. One cannot be constant and the other nonconstant.
* If h=2 no two signed units have this transform, by the magnitude bound two on their sum and invertibility.
* If h=4 the four positions in the cap are affinely independent, since there is no plane. Their signs can all be aligned by a character up to global sign. Flipping exactly one of them by an affine functional is also possible, giving a forbidden magnitude two.
* If h=6, each doubleton has the positive nonzero W difference w in F. The two points cannot agree on K by §1. Thus in E their difference is w+d with 0≠d∈D. These three possibilities have capacity two each, so each is used twice.

For the last case read the K projections as (a,z) in A⊕J. Their second-moment matrix has zero J-by-J block because each z is duplicated. Its A-by-J block is

    ∑_{r∈A nonzero} r zᵣᵗ,

where zᵣ is the sum of the two positions whose A difference is r. The three zᵣ are distinct and nonzero by the six-cap property, and add to zero since the six points of a six-cap sum to zero (sum all fifteen nonzero differences). For A basis r,s the block is therefore r zₛᵗ+s zᵣᵗ and has rank two. With its transpose and the zero J block this forces total rank at least four: the J-columns already span a two-space in the A rows and the A-columns have two independent projections onto the J rows. This contradicts rank two in §1, completing the elimination.

## 5. Literal controls

Run `python3 -BS controls.py` with assertions and compare controls.log. The first examples use integers in F with low four bits for J and high two bits for W; ξ is parity of the high two bits. The program checks the allowed spectra, affine parities, every ordered triple sum and every plane count for Q,N,P and a six-doubleton quotient that passes the spectral conditions but fails the physical argument. It also tests 240 signed four-subsets of the displayed cap and all 90·64 assignments of its six positions to three A differences twice each with the two possible vertical cosets per position. These are individual quotient controls, not simultaneous lifts.

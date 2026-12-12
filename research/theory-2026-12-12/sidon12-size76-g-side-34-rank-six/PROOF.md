# The projected 34-point g-sum side has polar rank at least six

**Statement.** Suppose P is a 76-point Sidon set in binary twelve-space, no affine hyperplane contains more than 45 of its points, and g=∑P≠0. On H=g⊥ take q(a) equal to half the number of ones of a on P, modulo two. For a in the polar radical with q(a)=1, consider the side E whose point sum is g. If |E|=34, its projected polar rank is at least **six**.

Precisely, translate E to ker a and write its points as (y,λ), with y in X=ker a/⟨g⟩ and λ the bit along g. The rank here is that of A=∑yyᵀ over the binary field, with multiplicity retained. Together with [the g-side bounds](https://github.com/mxym/math/blob/25ebe20c8d29a50b0f1143b1bacb491e7a9fb39a/research/theory-2026-12-12/sidon12-size76-g-side-projected-ranks/README.md), denoted G below, this gives lower bounds **6,8,8** at respective sizes 34,38,42. The theorem neither rules out those sizes nor imposes these bounds on the opposite side. It is not an exclusion of size 76.

## 1. Reduction and a cubic identity

We use G §§1–4, including the exclusion of ranks zero and two at N=34. Suppose the rank is four. For convenience recall the notation; products of point-space functions with an asterisk are ordinary unnormalized XOR convolutions.

* The Walsh sums U,K on X* are those of the projected list, unsigned and signed by (−1)^λ. Each nonprincipal U has magnitude ≤10, and each K has magnitude ≤12. The normalized inverse transforms J,J′ of α=(−1)^((U−2)/4), β=(−1)^(K/4) have supports W=im A and v+W after translation. Their nonzero values are ±1/4 with the same nonsingular polar form on W.
* Put c(y) equal to the projected multiplicity, m(y) equal to the projected unordered distinct-pair count, e=m(0)≤1. A part is a coset of W. There are 64 parts, and n=∑_{y∈W}c(y). For a part u write P_u for the sum of m on that part. At all 63 nonprincipal characters of X/W the values of U are 10,−6,2 with counts h,l,63−h−l, respectively. Also j=4∑cJ and b=4J′(0).
* For projected sums in v+W call a pair bad if its lift sign is 4J′ at the sum. If D pairs there are bad, G (2)–(3) give the exact cost

      T=16−P_v+2D=−12−5b−2e+2j ≤ F=−12−5b−2e+2n.

  Equivalently every absent or doubled sum there costs one, every bad singleton costs two, and every good singleton costs zero.

There are at most seven entries per part. Indeed eight would lie in a true affine five-space and the augmented columns (1,x) of the eight points would have a dependence code of dimension at least two. Any two-dimensional subcode has three nonzero words of weight at least six (even weight and no dependence of weight two or four), but total weight at most 16.

Let τ(y) be the number of unordered triples of distinct entries of E with projected sum y. Then

    τ = 5 − 8c + 14J + 2(m*J).                                 (1)

In fact off zero αU∈{2,−6,10}, so U³=6αU²+52U−120α, with extra term 30·1024 at zero. Invert with U²=34+2 m̂ and inverse of U³ equal to 100c+6τ. This identity ignores lift signs.

## 2. The two supports

Run the exact quotient census G §4 at N=34,r=4 with n≤7 (small.py). The 73 rows consist of 58 with b=0 and 15 with b=−1; none have b=1. These are coarse parameter rows only.

**Displaced support (b=0).** Every row has n=6 or 7, F≤2 and at least one point in v+W. Since j≡n modulo two, T≥0 forces j=n, so all main-part entries have 4J=+1. For x∈v+W with c(x)>0, use ∑J=1 and ∑_{v+W}|m−1|≤T to obtain

    0 ≤ τ(x) ≤ 5−8 +2 +T/2 ≤ 0.

Thus equality holds everywhere: T=2, n=7, e=0, τ(x)=0 and no bad singleton is possible. No doubled direction can occur in a pair between x and a main-part entry: the other pair would give a projected triple at x, since e=0 precludes coincident projections. Consequently all seven such pairs are good. The function −4J′(x+y) on W has the same polar form as 4J(y), so on the seven entries their lift sign must be a fixed affine sign. Among their 21 pairs some two share a projected sum in the 15 nonzero directions. Their true sums are then equal, impossible.

**Coincident support (b=−1).** We may choose four-bit coordinates on W so that

    4J(x)=j₀(x)=(−1)^(x₀x₂+x₁x₃),       4J′(x)=−j₀(x).          (2)

To see this, put the nonsingular alternating form into two standard pairs by a basis change. The sign 4J has sum 4, so after completing the square by a translation on W it is the indicated positive-type form. Translating y leaves β unchanged. Next, a linear shear of λ multiplies J′ by a character; use it to arrange the second equation since the polar forms coincide and b=−1. Both changes preserve Sidon and the spectral constraints. Extend by a complement Y of W to X. Then α at frequency (k,s) in W*×Y* equals j₀(k) by the four-bit Walsh sum; β=−α.

For each b=−1 row a repeated projection within W would force at least n−2 bad pairs of nonzero sum, exceeding the allowed count whenever e=1. For every n-subset of the 16 positions try all lift bits modulo common flip. Test the exact cost T, integrality of D, the bound D−e on bad edges in the part and distinctness of true internal pair sums. The surviving rows, with anchor counts before isometry, are

    n    h   l   P₀   e   internal bad   anchors
    5   28   8   17   0         2           90
    6   30   2   17   0         3           15
    6   32   4   19   0         3           15

In each row one can use the first n entries of

    (x,λ)=(0,0),(1,0),(2,0),(4,0),(8,0),(15,1)

where bit 0 has weight one. Indeed, for every linear invertible L on W and translation t satisfying j₀(Lx+t)=j₀(x), apply

    x ↦ Lx+t,     (−1)^λ ↦ (−1)^λ j₀(x)j₀(Lx).

The multiplier is a character since L preserves the polar form. It carries the good sign j₀(x+y) of a pair to j₀(Lx+Ly). The unsigned inverse sign transports by the affine map, and the signed one by L with that multiplier, so (2) is preserved on both sides. The check enumerates all 720 such maps, normalizes the common flip and tests literal membership of every surviving anchor in the appropriate orbit, not just equality of counts.

## 3. The last direction at P₀=19

The six anchor projections represent all 15 nonzero directions once; precisely 5,10,15 are bad. With four additional pairs in W from the other parts, T=5 forces D=4. The four added pairs must use distinct directions and have the opposite lift sign to the anchor pair there. They must cover all three bad directions and one of the other twelve.

Write k(x)=∑(−1)^λ over entries projected to x and τ′ for the signed triple count, with sign the product of the three lift signs. On every frequency (i,s) with j₀(i)=−1, β=+1 implies K∈{0,±8}. Thus K³=64K there. Its inverse before restriction is 100k+6τ′, so

    ∑_{x∈W} (−1)^(i·x) (τ′(x)+6k(x)) = 0                       (3)

for all six such i by averaging over s.

At an occupied x in W all triples must have lift sign opposite that of the entry, or Sidon fails. At every other x, fix the signs of triples internal to the anchor and of those with one anchor entry and one of the four specified exterior pairs. By (1) the remaining triple count is known; try every signed sum from its negative to its positive in steps of two. This overcounts but loses nothing. For each last direction there are 40,000 vectors tested, 480,000 in total. None satisfy all six equations (3); this is the last loop of small.py.

## 4. Quotient lists at P₀=17

Let n_u be the number of entries in part u∈Y. For n=5, the anchor occupies ten directions, with bad directions 5,10; all seven added pairs must be good because D=2. Thus their directions are 5,10 and the five missing ones 7,11,13,14,15. For n=6, D=3, so both added pairs are good and their directions are two distinct elements of {5,10,15}. In either case every pair within a noncentral part is good. No such part can have four entries: the pair signs j₀(x+y) would multiply to +1 around each triangle, making the span of the differences totally isotropic in dimension four, hence of dimension at most two. Four distinct projections there would repeat a direction, impossible with both signs good. Thus n_u≤3 for u≠0.

On Y* define a Boolean function f=(U(0,s)−2)/8 modulo two. It has zero constant term since U(0,0)=34. Its degree is at most three: in the multilinear expansion of each character each degree-d coefficient is divisible by 2^d, and all coefficients of U(0,s)−2 are divisible by eight by integer finite differences. The support consists exactly of the h+l frequencies with U=10 or −6. Write L for the l frequencies with U=−6. The two rows require (weight f,l)=(36,8) or (32,2).

**Cover of the cubics.** covers.cpp works down through degree blocks 3,2,1 (20,15,6 binary coefficients). At each fixed higher part it takes every unvisited block vector as a root and breadth-first visits its orbit using linear changes of six variables fixing the higher part. The action on a degree block is affine, since higher terms can feed lower terms. A lower-degree polynomial cannot feed higher terms. The action is calculated by moving truth tables and converting to algebraic normal form, with bit positions indexed by monomial masks. At every visited vector the program separately checks a concrete linear map from its root by recomputing the full truth-table change and comparing all terms of degree at least the current block.

The initial maps are cyclic elementary shears. At an edge carrying an already reached vector x to y, with transport maps A_x,A_y from the same root, the loop A_y⁻¹ g A_x fixes the root block as well. A deterministic seeded selection retains up to 30 such generators for the next block; each retained generator is explicitly checked. Nothing requires a full stabilizer: fewer generators mean more roots, and **no** unvisited block is omitted. Recursion therefore covers every possible f up to linear equivalence on Y*, which merely relabels the primal quotient by the inverse transpose. The checked transports number 1,048,576 / 196,608 / 5,952, with 6 / 93 / 941 roots respectively. Of the final roots 89 have weight 36 and 134 weight 32.

**Restoring the negative positions.** Given f, put F_u=∑_{s:f(s)=1}(−1)^(s·u) and L_u=∑_{s∈L}(−1)^(s·u). At u≠0 inverse transformation gives

    8 n_u = 4 + F_u − 2 L_u.                                  (4)

Indeed (U−2)/8 over the integers is f−2·1_L+4·1_{s=0}. Each coordinate of the XOR of L is forced: at the corresponding unit u the residue of 4+F_u−2l modulo eight is zero or four according to that coordinate. labels.cpp tries all sorted (l−1)-subsets and the forced final member if present and larger. It tests (4), 0≤n_u≤3, total size and ∑_{u≠0} binom(n_u,2)=17−binom(n,2). No stabilizer quotient on L is used. The exact counts are

    n   roots   subsets with required XOR   retained labelled lists
    5     89             41,941,180                  2,148
    6    134                    610                     70

Each retained line of labels.log records n, the support and negative-set masks, then n_u for u=1,…,63. Repeated lists do not need deduplication.

## 5. One or two compatible columns

List the 34−n exterior entries in that order with their quotient labels u_i repeated exactly n_{u_i} times. At character a on W a proposed column is w_i=a·x_i with x_i the W-coordinate. Necessarily

    ∑ w_i u_i = 0,                                              (5)
    U(a,s) = c_a + ∑ (−1)^(w_i+s·u_i),                          (6)

where c_a is the anchor character sum. Equation (5) is the mixed block of A, since im A=W and the anchor labels are zero.

We may shear x_i by a linear function of u_i to make the first six independent quotient labels' W-coordinates zero. This fixes the anchor, preserves (5) by the zero quotient block, and merely permutes frequencies s in (6) for each a. The operation is simultaneous for all columns. lift.cpp takes those same six entries out of every column and computes a full basis of (5) in the remaining entries by binary elimination. Rank six of both eliminations is checked for every list. Each dependent column of the elimination contributes a kernel vector with its own new pivot; Gray order visits every sum of these basis vectors.

* For n=5 take a=15. The seven same-label pairs outside have the directions specified above, exactly four with odd dot product against 15. Require four different-bit pairs and test (6) at all 64 s with c_a=−3 and allowed values −6,2,10. No column passes.
* For n=6 take a=5,10. Both vanish on all three possible exterior directions. Require zero different-bit pairs for each column and test (6) with c_a=2 and allowed values −10,−2,6. For each list take **every ordered pair** of passing columns, including equal ones. Their XOR is the column of character 15, so test (6) with c_a=−2 and values −6,2,10. No pair survives.

The counts include repetitions of the labels and do not quotient individual columns by additional symmetries:

    n  lists    kernel vectors    pair test    first test    ordered pairs   final
    5  2148      281,542,656     80,872,448         0             —            0
    6    70        4,587,520      1,146,880        28            64            0

This proves the claim.

## Reproduction

Python 3.10+ and GNU C++17, assertions enabled. In an unpacked directory:

    sha256sum -c SHA256SUMS
    mkdir replay && cd replay
    python3 -BS ../small.py > small.log || exit 1
    for p in covers labels lift; do
      g++ -O3 -std=c++17 -march=native ../$p.cpp -o $p || exit 1
      ./$p > $p.log || exit 1
    done
    for p in small covers labels lift; do cmp $p.log ../$p.log || exit 1; done

The saved exit files record zero for all four runs. The covers → labels → lift chain uses the preceding actual log at each stage. The small branches can be replayed separately.

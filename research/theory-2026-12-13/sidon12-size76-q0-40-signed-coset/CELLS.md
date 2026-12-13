# Four rigid cells in the zero-bias signed-coset branch

Use [SIGNED.md](SIGNED.md) with **λ=0 only**. Thus D=0, and the 40-list in X projects injectively to a 40-set S in Y=X/W of dimension eight. Use a linear splitting X=Y⊕W and denote the actual label of x∈S by w_x∈W. Let R be the two-dimensional polar radical in Y* of the sign on the negative affine chart; write K=R⊥ in Y. The four fibers of the quotient by K have the following necessary properties:

* their sizes, in some order, are (12,12,8,8), (16,8,8,8), or (12,12,12,4);
* in each fiber the sum of the **actual points (x,w_x) in X** is zero.

The statement is independent of the chosen linear splitting. It does not assert a zero sum before projecting out g.

## 1. Binary divided square

All exterior products in this note are over the binary field. They commute and repeated basis factors vanish. For a trivector H=∑_I h_I b_I, in a chosen basis and with I ranging over three-subsets, define

    H^[2] = ∑_{unordered {I,J}, I∩J=∅} h_I h_J b_{I∪J}.

It satisfies

    (H+G)^[2] = H^[2]+G^[2]+H∧G,
    ι_v(H^[2]) = (ι_v H)∧H                                   (4)

for every covector v. Indeed take v to be a coordinate covector. A disjoint pair containing that coordinate contributes exactly once to the right side. Pairs meeting at exactly that coordinate contribute twice and cancel; pairs with any other overlap contribute zero. This proves (4) without sign choices, since −1=1 in the field. All contractions determine a positive-degree multivector, so (4) also proves basis independence. In particular a trivector with a common vector factor has divided square zero, by taking that vector as a basis vector.

## 2. The third moment and the radical

The moments of S of degrees zero, one and two vanish in the binary field: the set has even size and sum zero, and the projected matrix is zero since its image W was quotiented out. Consequently the distinct-coordinate third moments define an intrinsic trivector T with coefficients

    T_{ijk} = ∑_{x∈S} x_i x_j x_k.

Indeed the trilinear evaluation form vanishes on repeated arguments by the second moments. By (1) of SIGNED.md the parity of the pair count L(y) in Y is the indicator of a single affine six-flat with direction K, missing zero: the support of J. Summing over the radical enforces the two affine equations of this support, and 24J there equals ±3. The affine offset will not be assumed zero.

In any basis the coefficient of b_I in T^[2], |I|=6, equals the coefficient of the complementary pair of coordinates in the quadratic polynomial L modulo two. To see this, sum L(y)∏_{i∈I}y_i modulo two over Y. On the polynomial side only the complementary quadratic term contributes. On the point side expand over unordered pairs x,x′ of S. Assigning all six factors to a single endpoint contributes the sixth moment once since |S|−1 is odd. Each of the 31 nontrivial unordered bipartitions of I contributes the product of the two corresponding moments plus the sixth moment from removing the diagonal. All sixth moments cancel; only the products of two third moments remain.

Use a basis of K followed by e,f lifting a basis of Y/K. Then the quadratic part of L is the product of the e,f coordinates, irrespective of the offset. Thus T^[2]=vol_K, the nonzero six-vector of K. Decompose

    T = C + e∧A + f∧B + e∧f∧x,

with C∈Λ³K, A,B∈Λ²K and x∈K. The components of T^[2] with neither, just e, just f, or both e and f give respectively

    C^[2]=vol_K,    C∧A=0,    C∧B=0,    C∧x=A∧B.              (5)

Here every summand containing e or f has its own divided square zero. For any v∈K* contract C∧A=0 and multiply by B. The C∧B term vanishes, leaving

    0 = (ι_v C)∧A∧B = (ι_v C)∧C∧x = (ι_v vol_K)∧x
      = v(x) vol_K.

Hence x=0 and A∧B=0, without requiring a normal form for C. The vector x records the K-coordinate sum on the 11-cell, by the third-moment definition. The 11-cell has even size by the second moment on the label pair; both label halves have even size and zero K-coordinate sums by the first and second moments. Using also the total sum, all four cells have even size and zero point sum in Y.

## 3. Three integer spectral functions in the same coordinates

For each of the three characters η of W other than ξ, let

    F_η(z) = ∑_{x∈S} η(w_x) (−1)^(z·x),     z∈Y*.

Off the original principal frequency these values are 0,±8 by β=+1 and the magnitude bound; the principal value on the trivial sheet is 40. Set G=F_η/8 modulo two as a Boolean function. Its integer multilinear expansion before reduction is obtained by expanding the character products ∏(1−2x_i z_i) and dividing coefficients by eight. Specifically, writing ε_x=η(w_x), the constant, linear, quadratic and cubic coefficients for distinct indices are respectively

    (∑ ε_x)/8,    −(∑ ε_x x_i)/4,    (∑ ε_x x_i x_j)/2,    −∑ ε_x x_i x_j x_k.

The constant includes 40/8=5 on the trivial sheet. The linear coefficients are integral because F_η(0)−F_η(e_i*) is a multiple of eight and equals twice the corresponding signed sum. The quadratic coefficients are integral because the unsigned second moments on Y vanish modulo two, unchanged by a sign. Terms of degree at least four have even coefficients. Equivalently all coefficients are integral by finite differences of an integer-valued function on the cube. Its reduction has degree at most three, with cubic part T independent of η, since a sign is one modulo two.

For each sheet define L_η by weighting the unordered pairs of S by the product of their η labels. We have F_η²=64G+1536·1_{η trivial}δ₀, with G read as 0 or 1. By inversion, 40δ₀+2L_η=Ĝ/4+6·1_{η trivial}, so the unnormalized Walsh transform of the sign (−1)^G is

    256δ₀−2Ĝ = −64δ₀−16L_η+48·1_{η trivial}.                (6)

In particular **every entry is divisible by sixteen**, even on the two nontrivial positive sheets. This uses the actual three sign choices on the same support, not independent projections.

## 4. The mixed term must vanish

Write the dual coordinates as (z,t,s) with z on K* and t,s dual to e,f. By x=0,

    G = c(z)+t a(z)+s b(z)+p ts

where c has degree at most three with cubic part C, a,b have degree at most two with quadratic parts A,B, and p is a scalar in the binary field. Top homogeneous parts of Boolean polynomials are identified with exterior elements: in a product the degree-sum terms use disjoint variables, since repeated variables lower the degree on reduction.

Suppose p=1. Summing the sign over t,s at zero frequency in these two coordinates gives 2(−1)^(c+ab). Thus by (6) the six-variable Walsh transform of c+ab is divisible by eight everywhere. But ab has degree at most three by A∧B=0, and its cubic part D₃ satisfies

    D₃ = A∧h + B∧k     for some h,k∈K.                       (7)

Here are all details of (7). The affine terms of a,b give terms of the required form. For their pure quadratic parts we may choose any basis, since ab has degree at most three and basis changes of the quadratics may add only affine terms. Put A into a sum of independent basic pairs by alternating elimination.

* If A=0 there is nothing further.
* In rank two A is a single pair. Every term of B meets that pair because A∧B=0. Any surviving cubic monomial of the product contains both members of that pair.
* In rank four A is nondegenerate on its four-dimensional support H. Decomposing K as H plus a complement, A∧B=0 forces B∈Λ²H: the terms with one complementary factor vanish by injectivity of multiplication by A from H to Λ³H, and the terms with two vanish separately. This multiplication is an isomorphism, as seen on the four basis vectors for A=12+34. Thus every cubic part in those four variables is A∧h.
* In rank six A=12+34+56. Each coefficient of B joining two different basic pairs vanishes by looking at its product with the untouched third pair. The other three coefficients agree by looking at unions of two basic pairs. Hence B is zero or A. The Boolean square of a quadratic polynomial is itself, giving no pure cubic contribution.

By (7), (5) and A∧B=0 we get D₃^[2]=0 and C∧D₃=0, so (C+D₃)^[2]=vol_K. For a Boolean polynomial of degree at most three on six variables the sign sum is congruent modulo eight to four times the divided-square coefficient of the cubic part. Indeed expand the product of (1−2m) over its active monomials m. The constant 64 and each single-monomial sum vanish modulo eight. Products of two monomials contribute only when their union covers all six variables, i.e. for disjoint cubics, each contributing four. Terms of order at least three vanish. Linear additions do not change this calculation. Hence the sign sum of c+ab is four modulo eight, a contradiction.

## 5. Recover the physical labels

We have p=0 for all three η. This coefficient is the reduction modulo two of one half the signed sum of the points in the 11-cell, as the ts coefficient in F_η is four times that signed count. Consequently the 11-cell has signed count divisible by four. Both label halves do as well by the linear coefficients in F_η/8, and the total is divisible by eight. Subtracting gives divisibility by four on every cell.

The trivial η gives ordinary sizes divisible by four. Subtract the signed counts for each of the other two η; this gives an even number of negative labels in each cell for both independent characters of W. All four W-coordinate sums therefore vanish. Together with §2 this proves the zero sums in X. Finally the three nonzero frequencies of R on the trivial sheet have values in {0,±8}. Two-bit inversion gives each size as ten plus twice a signed sum of three entries in {0,±1}. Divisibility by four forces either one or three nonzero entries; the size patterns are exactly the three possibilities stated above.

## 6. Short checks

Run `python3 -BS check_cells.py` with assertions enabled. Besides the 27 size possibilities before the last test, the script checks the contraction expansion on all basic triples and their pairwise sums, the single- and double-monomial contributions modulo eight, and (7) on the four displayed normal forms of A against all 32,768 choices of B. These are cross-checks; the proof itself is independent of computation.

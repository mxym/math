# Three arithmetic screens on the 52 endpoints of a perfect Fano matching

Zhang, Yongxian

Suppose a station-rank-38 Conway graph has 26 genuine Fano axes and thirteen pairs of absolute product four. Let B be the integral intersection matrix of the 52 Hoffman endpoints (the two ends of each axis together). Let G be the 51 by 51 Gram of the differences from endpoint zero:

    G_ij = B_ij − B_i0 − B_0j + B_00,     1≤i,j≤51.

These tests apply to a **candidate endpoint table**, without reconstructing a graph on 99 vertices. They use neither the exclusion of low-blue four-pencils nor a hypothesis on how the eight uncovered vertices meet the other vertices.

* Over the rationals B and G have ranks at most 37 and 36. Every nonzero principal determinant of order 37 in B is **19 times an integer square**. Every nonzero principal determinant of order 36 in G is **13 times an integer square**.
* Modulo 13 the rank of G is at most 35. At 35 its nondegenerate quotient has nonsquare ordinary determinant. Modulo 19 the rank of B is at most 36, with nonsquare ordinary determinant at 36.
* Let r be the rank of G modulo 7. Eliminate any nonsingular principal r-block modulo 49, divide the remaining Schur complement by 7 and take its rank s modulo 7. Then r≤6 and r+s≤36. At equality r must be even and the product of the two ordinary pivot determinants, the second after dividing, must be a nonsquare modulo 7.

No saturation of the real or modular rank bounds is assumed. These are necessary conditions; they do not decide whether this matching is possible.

## The common affine space

Use the [eight punctures](../2027-01-01-f26-perfect-endpoints/) and the [26-axis deficit identity](../2027-01-01-fano-four-at-a-point-26-total/). Write Z for the eight uncovered sites inducing four disjoint edges. Every endpoint avoids Z. The indicator of each endpoint C obeys AC=4(1−C), where A is adjacency and 1 the all-ones vector. Let E be the 44-dimensional rational eigenspace of eigenvalue −4 and let W consist of its vectors vanishing on Z. All endpoint differences lie in W.

For a vertex x outside Z write d(x) for its number of neighbours in Z. Its support multiplicity is four, and its blind multiplicity is 2+2d(x), by the deficit identity. Every support contributes one endpoint incidence, every blind set two. Thus the mean c of all 52 endpoint indicators is zero on Z and equals (2+d(x))/13 elsewhere. The vector c is orthogonal to W, since it is a linear combination of 1, the indicator of Z, and A times that indicator. Every endpoint is in c+W. Summing degrees from Z gives Σd=104; summing exterior common neighbours of pairs in Z gives Σ binom(d,2)=2·28−4=52. Therefore

    c·c = (4·91+4·104+208)/169 = 76/13,
    B 1 = 304·1.

In particular a single endpoint adds at most one dimension to the space of differences.

## Rational square classes

The [primitive negative lattice](../2026-12-20-fano-rank7-linkage.md) in E has determinant 9·7^38, a square. Its orthogonal projector is Π=(27I+J−9A)/63. The eight projected coordinate vectors on Z have Gram H/63 where

    H=27I−9A_Z+J,      eigenvalues 36 (four), 18 (three), 26 (one).

Hence their span has dimension eight and ordinary determinant of square class 13, since 36⁴·18³·26 = 13·(36²·18·6)². Its orthogonal complement W has dimension 36 and class 13. Adding the orthogonal vector c gives dimension 37 and class 13·(76/13), i.e. 19. Any family reaching the corresponding dimension gives a rational basis of the relevant space. Its determinant changes by a rational square under basis change. For a squarefree positive integer d, a rational square times d that is an integer is d times an **integer** square, by clearing the coprime denominator. This proves the first tests.

## The quotient signs at 13 and 19

At these primes the primitive lattice reduces to a nonsingular form of square determinant, and the projection has unit denominator. The eight projected coordinates stay independent: any linear combination supported on Z before projection that is annihilated by Π must have coefficients in the kernel of H. At 19 this kernel is trivial. At 13 the only possibility is the all-ones direction, but for a vertex outside Z, 63Π applied to the indicator of Z has entry 8−9d(x). If this vanished everywhere outside Z modulo 13, all degrees would be equal modulo 13, hence equal since 0≤d(x)≤8. This contradicts their sum of 104 on 91 sites. Thus the orthogonal complement of the eight vectors has dimension 36 at both primes.

At 13 the eight-dimensional span has a one-dimensional radical. The determinant of H restricted to seven coordinates is congruent to 36⁴·18³/8 modulo 13, by the constant kernel (or the explicit minor). After removing this nonsingular seven-space, split off a hyperbolic plane through the remaining isotropic line. The quotient of the orthogonal complement by its radical has dimension 35 and determinant class

    −(36⁴·18³)/(8·63⁷)       modulo 13,

a nonsquare. We used that the reciprocal of a unit has the same square class, and that a hyperbolic plane has ordinary determinant class −1. At 19, W has determinant class 13, again nonsquare. The mean c, with denominator prime to 19, is orthogonal to W and isotropic modulo 19. The mod-19 Gram of the endpoints is therefore already the Gram of C−c in W. In either case a Gram matrix attaining the given rank must span the indicated nonsingular space after quotient; its quotient determinant has that space's square class.

## The second seven-layer

The negative lattice is elementary at 7 with 38 nonunit positions, so its reduction has rank 44−38=6. The differences are integral members of that lattice, giving r≤6. Write G in block form with an invertible principal block D of order r modulo 7. All entries of its residual Schur complement S are divisible by 7 over the integers localized at 7. This calculation only needs G modulo 49 to obtain S/7 modulo 7. A nonsingular principal block of S/7 of size s gives, together with D, a principal determinant of G with valuation exactly s. Its unit part reduces to the product of the two pivot determinants. The rational rank bound implies r+s≤36. At equality the determinant has class 13, so s is even and the unit is nonsquare modulo 7. This includes singular initial charts; no inverse of the whole signed Fano Gram is needed.

## Use

Run `python3 -IB verify.py` for the constants, square classes and arithmetic checks. To screen a candidate supply a path to a JSON array of 52 rows of 52 integers, successive pairs indexed as (0,1),(2,3), etc.:

    python3 -IB verify.py table.json

The checker also tests the diagonal 22, mate intersection 15, symmetry, range, row sums and rational positive semidefiniteness. A pass is not a physical realization. Only standard Python 3.10+ is required.

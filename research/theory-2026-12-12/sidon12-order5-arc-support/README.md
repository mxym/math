# Exact maximum for fixed-point-free order-five binary Sidon sets with arc support

**Theorem.** Let a linear map of order five on F₂¹² fix no nonzero vector. An invariant binary Sidon set whose projective support in PG(2,16) has no three collinear points has size at most **66**, and 66 is attained. The fixed point 0 may or may not be included. This does not cover supports with a collinear triple, other order-five linear maps with a larger fixed space, or unconstrained binary Sidon sets.

## From five-orbits to the projective plane

The only minimal-polynomial factor of the order-five map is the irreducible polynomial X⁴+X³+X²+X+1 over F₂. Hence F₂¹² is a three-dimensional module over F₁₆, and the action is scalar multiplication by a primitive fifth root λ. Every nonzero orbit has five points and lies above a point of PG(2,16). Above a projective point there are three possible five-orbits, corresponding to the cosets of the size-five subgroup inside F₁₆*. At most one can be selected: ten actual points in a single four-dimensional binary space would yield 45 different nonzero pair sums where only 15 are available. Therefore if the support has k projective points, the set size is **5k or 5k+1**, according to whether it omits or contains 0.

By Segre’s extension theorem, every arc in PG(2,q) with q even and k>q−√q+1 extends to a hyperoval. For q=16 the threshold is k≥14. O’Keefe and Penttila classified the hyperovals of PG(2,16) into the regular and Lunelli–Sce projective types. Thus our exclusion of ≥14 points of support actually requires just these two hyperoval lifts. Semilinear coordinate changes (and ordinary projectivities) lift to invertible binary-linear maps that carry all possible five-orbits.

**Fixed literature inputs.** B. Segre, *Introduction to Galois geometries*, edited by J.W.P. Hirschfeld, Memorie Accad. Naz. Lincei (VIII) 5 (1967), 133–236; an independent proof in J.A. Thas, [*Elementary proofs of two fundamental theorems of B. Segre without using the Hasse–Weil theorem*](https://doi.org/10.1016/0097-3165(83)90072-9), JCTA 34 (1983), 381–384. Boros–Szőnyi’s [*On the sharpness of a theorem of B. Segre*](https://doi.org/10.1007/BF02579386), Combinatorica 6 (1986), gives the exact even-field threshold in its abstract and cites the two proofs. For the two types, see C.M. O’Keefe and T. Penttila, [*Hyperovals in PG(2,16)*](https://doi.org/10.1016/S0195-6698(13)80007-8), European J. Combin. 12 (1991), 51–59. The explicit Lunelli–Sce o-polynomial is recorded in C.M. O’Keefe and T. Penttila, [*Polynomials for hyperovals of Desarguesian planes*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BC224B5D695EBDBE35D8C135AE91AB35/S1446788700034601a.pdf), and used here with η⁴=η+1.

## Exact lift maxima for each hyperoval

The verifier builds both literal hyperovals (regular polynomial t²; irregular t¹²+t¹⁰+η¹¹t⁸+t⁶+η²t⁴+η⁹t²) in an explicit field chart and checks all actual collinear triples. For every chosen coordinate vector it considers all three scalar cosets, hence exactly 54 candidate orbits. For a single orbit, its ten internal pair sums form precisely two distinct size-five orbits. For two different orbits, fix one point x in the first and run through all five y in the second. The five orbit labels of x+y, with repetitions retained, account for all 25 unordered cross sums: simultaneous multiplication by λ accounts for each of their five actual points. Therefore if any sum orbit label repeats among the internal or cross lists, an actual pair sum repeats, and conversely. Distinct orbits have no zero cross sum. Greedy-looking early filters in the exact subset recursion only reject occupied labels and impossible cardinality. They do not replace this condition by testing only a projective point of a sum. Any accepted output is also checked directly by examining all unquotiented pair sums. It may have 0 adjoined exactly when none of those sums is itself a selected point.

| chart | accepted orbits | first excluded orbit count | exact maximum with optional 0 |
|---|---:|---:|---:|
| regular | 9 with 0 addable | 10, every selection | 46 |
| Lunelli–Sce | 10 with 0 addable | 11, every selection | 51 |

It follows that no arc-supported set can use 14 or more five-orbits. This uses the first absent counts 10 and 11, not just separate searches for 14.

## The known norm-circle 66-set has arc support

Let F=F₄₀₉₆ and take N={x∈F*: x⁶⁵=1}. It has 65 points, and its projection to PG(2,16) has 13 rays because the restriction of the norm to F₁₆* is x↦x⁵ with kernel of size five. These rays form an arc. Indeed three collinear distinct norm rays would, after dividing all representatives by the first norm element, give 1,r,c+dr with r∈N\F₁₆ and c,d∈F₁₆*. From Norm(c+dr)=1, the element z=c⁶⁴dr has trace z+z⁶⁴=1+c⁵+d⁵∈F₄ and norm z⁶⁵=(c⁶⁴d)⁵∈F₄. So it is a root of the corresponding quadratic over F₄, hence lies in F₁₆; this would imply r∈F₁₆, a contradiction.

The Sidon property of the norm circle is classical: for distinct points x,y their sum s has xy=s/s⁶⁴, which determines their unordered pair. Adding 0 introduces no zero sum of three norm points: such a sum divided by its third point gives a+b=1 and then ab=1 from the same identity, so a would have order three in a group of order 65. Thus the known set N∪{0} gives size 66 in the required class. Independently the verifier constructs its 66 literal points, tests all 2,145 actual unordered pair sums, and checks all triples on its 13 literal projective rays. The norm 13-arc is not contained in either hyperoval (otherwise the exact lift limits would forbid its thirteen orbits). No claim is made that its size or any of the two hyperoval classifications is new.

## Reproduce

```sh
g++ -std=c++17 -O3 verify.cpp -o verify
./verify 0  # regular
./verify 1  # Lunelli–Sce
```

Do not disable assertions. Both runs must return exit zero and reach the stated first excluded orbit count. The raw logs contain literal positive sets, the 13 norm rays, and the actual negative search counts.

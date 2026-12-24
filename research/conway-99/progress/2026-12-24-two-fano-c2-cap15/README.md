# No 16-host endpoint for two cubic components

Zhang, Yongxian

In the two eligible Fano case, if the cubic blank-set graph has component shore sizes \(5+10\), then **\(M\le15\)** for the total number of eligible Hoffman 22-hosts. This does not assume rank 42 or any restricted marker support and does not exclude the two-component branch.

Use the [two-component 667-board certificate and notation](https://github.com/mxym/math/commit/a0cc0458047db0bbdc0be1f0b8a0a3cbd1e12188) and [unconditional exclusion of the affine five-cycle](https://github.com/mxym/math/commit/9855c0444ce094394d7b90552277476fba0181f8). We already have \(M\le12+j\le16\), where \(j\) counts occupied corners. If \(M=16\) then \(j=4\). Among the twelve nonendpoint hosts eight belong to the four isolated, occupied-corner \(A_2\)'s. The four further hosts are corner-free and comprise finite components drawn from \(A_1,A_2,A_3\). Their sizes partition four as \(3+1,2+2,2+1+1,1+1+1+1\), covering all cases. For each partition write \(C\) for its rank-four block Cartan matrix. The twelve actual host roots are independent and the space after the cubic and Fano fields has dimension 13. Their residual complement has dimension one.

Take one of the five-site sign-exclusive groups. As in the previous proof the five sites see a perfect matching of the ten sites of the named cubic shore, and a site \(s\) matched to pair \(a,b\) has prehost squared norm \(261/100-T_{ab}\) in the scaled station Gram. Let \(k_s\) count the corner supports containing it; these counts run through \(0,0,1,1,2\), and the four occupied corner components together contribute \(8/25+4k_s/15\). Let \(u_s\in\{0,1\}^4\) record its memberships in the four **named** further hosts. Each further host has exactly one point in the chosen sign shore, avoids all corners, and misses the cubic blank sets. Hence each of its four named bit positions occurs **exactly once** across the five exclusive sites. At least one \(u_s\) is empty. The squared projection onto the four further roots is exactly
\[
 (u_s-\mathbf1/5)^t C^{-1}(u_s-\mathbf1/5).
\]
The leftover square is therefore
\[
 Z_s=229/100-4k_s/15-(u_s-\mathbf1/5)^t C^{-1}(u_s-\mathbf1/5)-T_{ab}.
\]
All five squares must be nonnegative; all positive squares must occupy a common rational squareclass since their Gram is rational of rank at most one. Zeros are allowed, including five simultaneous zeros.

The accompanying standard-library checker regenerates the 667 connected cubic big boards and all 945 perfect matchings by the previously documented generator. It builds the exact rational values for all permissible pairs, \(k=0,1,2\), and 16 masks on the four further hosts. For a fixed board a common positive denominator clears all the \(Z\)'s; among positive numerators a local squareclass fingerprint only accelerates grouping, while exact products are verified by integer square roots. Zero possibilities are added to each group and an additional all-zero group is checked. For each matching the final five-place recursion requires disjoint masks covering all four named positions and uses \(k\)-multiplicities \(2,2,1\). All four partitions give **667 boards with zero admissible matchings**; thus the hypothetical endpoint is impossible.

Reproduce with `python -I c2-cap15.py` (Python 3.10+, no additional packages). For comparison, the one-component bound remains \(M\le16\), while [the three-component six-pole theorem](https://github.com/mxym/math/commit/647f6b20f2fc31ff2b67733dde8717c26a86f7f2) gives \(M\le12\).

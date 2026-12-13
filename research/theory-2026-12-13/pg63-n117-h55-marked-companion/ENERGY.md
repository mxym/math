# The three marked alternatives for a 55-section

Author: Zhang, Yongxian.

Use the setting of README.md. Suppose none of the three marked alternatives holds.

* On any intact Delta cut, all companions of width ≥43 have the internal solid bound eight. By 28e22de70e9bb92ab03fc17add673f3727ab1f66 all companions there have width ≤42.
* On intact Gamma cuts, c0cd121562993fec2ea7bce7b4b3a3df420fe18d puts the upper limit at 43, not 42, if there is no marked companion of width ≥44.
* On the 19-cuts obtained from a parent 20-cut, the new local result puts the limit at 42 if there is no marked companion of width ≥43.

Choose H at infinity. The n=62 other points form a set X of distinct vectors in F₃⁶. Translate all by the same vector to ensure their sum is zero (62 is a unit modulo three). For each projective normal a of H write n_i for the counts at a·x=i. All three buckets correspond to differences in width between the actual four-space and its three companions. Write

    E(a)=|∑_{x∈X} ω^(a·x)|²=(3∑ n_i²−n²)/2

with ω a primitive cube root. Let E20 and E11 be the sums over the **parent's** sections of the respective widths, using one normal per sign pair. Let D be the 112 signed vectors of the parent 56-cap. Its Fourier sums are 3j−56 on sections of size j. Parseval and Fourier inversion for the number of ordered differences of X lying in D give

    E20+E11=n(729−n)/2=20,677,
    112n²+8E20−46E11 ≥ 0,
    E20 ≥ (23·20,677−56·62²)/27=9,641.

The inequality is deliberate: the direction missing from H could occur in differences.

For every possible missing point, of the 308 parent 20-cuts there are 162 intact Delta, 36 intact Gamma, and 110 punctures. The caps on n_i are therefore 22 on the 162 and 23 on the remaining 146. Let Q(a)=∑(a·x)² over F₃. The common translation ensures n₁≡n₂, and n₁+n₂≡Q(a) modulo three. Enumerate i,j=0,…,c, k=62−i−j, retaining 0≤k≤c, j≡k, j+k≡q. The maximal E values are:

| c | q=0 | q=1 | q=2 |
|---|---:|---:|---:|
|22|1|4|16|
|23|19|49|16|

Thus E20 ≤162·16+146·49=9,746. Each zero of Q among the 308 normals costs at least 15 of the slack, allowing at most seven.

Finally diagonalize Q over F₃. For rank r=0,…,6 and b=0,…,r take b positive and r−b negative squares; the remaining coordinates do not occur. The direct 364-normal count for these 28 possibilities in geometry.py gives at least 94 projective zeros except for rank two with equal coefficients. At most 56 of the 94 can lie outside the 308 normals. In the exception the zeros are exactly the projective solid of the radical, containing 40 points. The 56 complementary normals form a cap, checked by every pair of points. They have at most 14 points in any solid: through one such point in the solid each of the thirteen lines contains at most one further point. Hence even in the exception at least 40−14=26 zeros lie among the 308 normals.

This contradicts the allowance of seven. The three alternatives in README.md follow. **This is not a proof of nonexistence of a 55-member**, nor a new bound on the maximum cap.

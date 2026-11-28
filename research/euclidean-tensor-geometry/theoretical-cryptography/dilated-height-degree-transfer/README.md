# Exact degree transfer for dilated polynomial constraints

An extra polynomial factor can leave the least achievable coefficient
height unchanged while delaying that height to much higher degree.
For \(Q(X)C(X^m)\), when bounded-height multiplication by \(Q\)
forces ternary quotient coefficients and the dilation separates
coefficient blocks, the least attainable degree is exactly
\[
 d_h(Q)+m\,d_1(C).
\]
The same proof gives a two-sided bound for larger quotient alphabets
and describes all shortest witnesses in the equality regime.
A short example shows why overlap can improve the separated
construction when the alphabets do not match.

This is an integer-polynomial degree result, not an algorithm for
computing the classical minimum-degree function \(d_1(C)\) for
arbitrary \(C\). [Proof](PROOF.md), [prior work](UPSTREAM.md) and
[exact finite checks](RESULTS.txt) are supplied.

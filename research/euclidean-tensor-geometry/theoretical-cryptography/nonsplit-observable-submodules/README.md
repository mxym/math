# Observable submodules for nonsplit complex tree evaluations

An intermediate matrix product may have exponentially many conjugates
even when a later singular factor makes every final observation identical.
Tracking an actual intermediate representative is then the wrong state.

This result computes the inside span and the outside observable row space
as modules over each finite boundary algebra. It stores a quotient
signature instead of a raw intermediate. Exact synthetic lifts compose,
and Galois descent gives the signature's joint algebraic bit bound. The
fully deterministic compiler is polynomial in the input table sizes and
in r^h, with r the actual final support and h the maximum observable
dimension. It handles noncommuting singular factors and arbitrary complex
characters without assuming any one explicit common number field. Its
DAG counts, detects singleton fibres, and retrieves a run of any rank.

The formal marking argument proves that the exact rational module bases
have small coefficients. The algorithm itself does not sample marks.

[Proof](PROOF.md) | [Prior work](UPSTREAM.md) | [Exact finite checks](RESULTS.txt)

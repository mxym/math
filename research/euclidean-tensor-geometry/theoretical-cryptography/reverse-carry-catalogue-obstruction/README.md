# Reverse carry rank and a small-radix catalogue obstruction

The raw product of an integer N's prime digit polynomials has
an exact outgoing carry word. Its highest outgoing carry is zero,
and nonnegative raw coefficients bound each short reverse window.
If that word has a bounded number of low-order recurrence blocks
with bounded initial anchors, the first two orders' worth of
values identify each block. No carry values, breakpoints or
factor information are supplied. The resulting class is
recognizable and factorizable in the stated deterministic
bit-time bound, including a slowly growing single-block rank.

A separate counting theorem explains why this does not approach
general factoring by enlarging a uniform list of corrections.
Even using all polynomially bounded radices, polynomial-size
catalogues depending only on the input scale, radix and a short
synopsis cover only an exponentially small fraction
(exp(−Ω(h/log h))) of balanced h-bit-scale prime pairs.
The argument counts choices of digit pairs conditional on each
prescribed carry, not heuristics for carries or prime digits.

This is not a general factoring algorithm or a lower bound on
integer factoring. A list produced using the entire N can lie
outside the catalogue model. The two Python files check exact
recurrence and digit-count identities on finite controls; there
is no implementation of a general factorization procedure.

    python3 check_reverse_windows.py
    python3 check_catalogue_contraction.py

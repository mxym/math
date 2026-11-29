# Backward Frobenius cores

For an invertible Frobenius-semilinear matrix over any field of
characteristic \(p\), the actual vectors with arbitrarily deep
preimages form a finite-dimensional module over the perfect core.
It gives the maximal constant subobject and the geometric fixed
space. A sharp placewise pole bound converts the infinite
intersection to finite linear algebra over
\(\mathbf F_q(t_1,\ldots,t_s)\) in deterministic polynomial bit
time for fixed \(s\) and dense rational input. Sparse exponent
handling accounts for binary \(p\). The arithmetic Frobenius
conjugacy class is obtained without a splitting field calculation.

For algebraic Hahn rays, the same mechanism descends the minimal
companion to the perfect coefficient core, gives eventual
periodicity when that core is finite, and describes the normal
closure including coefficient arithmetic. The weighted extension
is structural and makes no implicit-representation complexity
claim. Arbitrary transfinite support is outside the ray result.

Replay with Python 3.10 or later:

    sha256sum -c SHA256SUMS
    python3 verify_rational_cores.py
    python3 verify_arithmetic_and_companions.py

The first script computes exact finite intersections over rational
function examples, including a bivariate example and a binary
31-bit prime. The second directly solves the finite-field fixed
equations and enumerates short companion cycles as independent
checks. Small host fields can fail to contain all fixed vectors;
these cases are counted separately and not used for arithmetic
matrix comparisons.

# Observable volume-preserving recursion in multi-affine tree programs

A computable quotient removes exactly the state directions that
no evaluated context can observe at the designated root. On the
quotient, tensor moments test all context matrices at once.
The result distinguishes three questions:

1. Invertible structural contexts give computable ordinary Zariski
   and finite-union hulls. Checking this unrestricted promise is
   at least as hard as the classical Skolem zero problem.
2. The stronger observable volume condition is decidable.
   Conditional on this condition, boundedness is itself equivalent
   to exact common centers and positive definite invariant forms.
3. In the bounded case one can compute the exact Euclidean closure
   and all strict semialgebraic existence tests, including cofinally.
   This can hold when unobserved intermediate states grow without bound.

The model includes typed non-associative multi-affine evaluations,
not only matrix histories indexed by words. There is no bound on
runtime asserted and no result on unrestricted nonlinear recursive
programs.

    python3 check_tensor_observation.py
    python3 check_compact_certificates.py

The finite exact scripts check the algebraic reductions and sample
certificates. They are not implementations of arbitrary group
closure or real quantifier elimination. See PROOF.md for the full
constructive proof, UPSTREAM.md for source comparisons, and
RESULTS.txt for pinned standard output.

# Exact inversion of sparse rational matrix functions

For explicit rational \(A\) and a sparse rational function with binary exponents, the proof gives a deterministic bit-polynomial algorithm to decide whether \(R(B)=A\) has a rational matrix solution, count and index its rational conjugacy classes relative to \(A\), and construct any indexed representative as an arithmetic circuit. It also decides whether the actual solution set is finite and counts it exactly when finite.

The monomial case \(B^m=A\) permits ordinary polynomial-size rational output even when \(m\) is in binary. A two-by-two example proves that arbitrary sparse polynomials cannot have this expanded-output guarantee.

- [Proof and the exact scope](PROOF.md)
- [Prior work and source distinctions](UPSTREAM.md)
- [Exact replay output](RESULTS.txt)

Replay in Python 3.9 or newer (standard library only):

    sha256sum -c SHA256SUMS
    python3 verify_rational_witnesses.py
    python3 verify_profile_counts.py

These replays check components and exact finite examples, rather than reimplementing Lenstra sparse factorization.

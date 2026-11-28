# Exact finite checks

Run with Python 3 and the standard library:

    python3 check_exact_critical_flats.py
    python3 check_conditional_square_laws.py
    sha256sum -c SHA256SUMS

The first program exhausts the generated flat lattice of each small weighted construction in ambient dimension at most three, including all oblique lines and planes. The conditional entropy comparison uses exact integer products of the fibre counts:

    weighted posets / all generated flats / exactly critical flats: 16 1380 67

The independent second program computes complete upper-set quotient distributions for larger samples, checks the two-label independence identities and the absence of missing conditional cells, and verifies the positive-characteristic boundary for small prime fields:

    weighted law panels / conditional independence squares / joint records: 30 2420 59002
    finite-field square panels / all critical lines: 6 47

These checks do not replace the characteristic-zero covariance argument or the no-extra-flats proof for arbitrary weights.

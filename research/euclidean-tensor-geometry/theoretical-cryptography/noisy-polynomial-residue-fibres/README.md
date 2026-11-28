# Exact integer polynomial fibers from one noisy real observation

Given a dense coefficient box, a public monic irreducible polynomial of fixed degree, a designated real root, and a rational interval for the unknown polynomial's value, the theorem returns the exact residue classes represented in the interval and counts every polynomial in each class.

Conjugate size envelopes control the required observation width. An exact residue is then counted by a finite-length convolution localization bound, rational recentering and finite-memory transfer. No root gap from the unit circle is required, and the public polynomial may vary at fixed degree. Running time is polynomial in the explicit input size, the numeric observation-width/separation ratio and the numeric coefficient-box-width/kernel-height ratio. The proof treats uncertainty about the exact value separately from aliasing at exactly the same value.

See PROOF and UPSTREAM for limits and attribution. This is a representation theorem, not a factoring or general inverse-problem algorithm.

# A finite test for integral lifting through a cyclic observation

For a primitive polynomial \(Q\), consider the observed remainder of a vector of bounded coefficients. Is every lattice point of the real box image attained by an integer vector, for **every** length and every choice of integer coordinate bounds?

After removing \(X\)-powers, a single remainder matrix with \(d(d+1)/2+1\) columns answers the question, where \(d\) is the remaining degree. The exact criterion is leading coefficient \(\pm1\) and total unimodularity of this matrix. On acceptance, all subsequent columns repeat up to sign and exact linear programming gives an integer witness. On rejection, a zero-one width mask and an explicit missing lattice point certify failure.

The argument is a finite-prefix application of Heller's size bound, not a new characterization of total unimodularity. The accepted \(K_{a,b}\) family has quadratic signed periods. A separate example shows that bounded entries and a short period alone do not suffice. The fixed full-alphabet problem and uniqueness of the lift are different questions.

See [proof](PROOF.md), [prior work](UPSTREAM.md), and [finite checks](RESULTS.md).

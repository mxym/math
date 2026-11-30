# A real fidelity-certificate limit for pure buffer splitting
**Scope.** This tests a genuinely real state compression, independently of stabilizer nullity or amplitude residues. After the first two true banks, choose two of the initial product triples and allow an *arbitrary* unitary and partition on the rest, treated as a buffer. Can the prefix be replaced by two separated pure states to the trace distance needed for a generic 0.05 readout certificate? Both original gate tables give a negative answer for the specified cut. The exact witness uses no frozen full state or numerical readout.

## The approximation class and its error test
Let \(A\) be the first-bank triple containing the actual readout wire \(t\). In the first reflected bank take the smaller of the two other wires in \(t\)'s triple, and let \(C\) be its first-bank triple. Pair-linearity ensures \(A,C\) are disjoint. Put every other wire in \(B\). The sought approximation is a pure state which becomes
\[
                       |\phi\rangle_{A B_1}\otimes|\chi\rangle_{B_2 C}
\]
after a unitary on \(B\) and some factor split \(B=B_1B_2\). There is no locality restriction on the buffer unitary. Such an approximation must have a product \(AC\) marginal before as well as after that buffer unitary. Thus an obstruction to approximating the true marginal by any product is already an obstruction for the full pure split. Mixed quantum Markov states with classical correlations are not the same representation class tested here.

Choose Hermitian norm-one observables \(P\) and \(Q\) on \(A,C\). Write their true expectations \(\mu=\langle P\rangle\), \(\nu=\langle Q\rangle\), and \(\xi=\langle PQ\rangle\). If the true marginal is within trace distance \(T\) of a product state, their two means may each change by at most \(2T\); the joint mean may change by at most \(2T\), and on the product it equals the product of the new means. Hence a necessary condition is
\[
               |\xi-\mu\nu|\le 2T(1+|\mu|+|\nu|)+4T^2 .
\]
This is a certificate on the real density matrix, not on a truncated coordinate set. Trace distance contracts under partial trace. A trace-distance-based uniform bias certificate for an arbitrary true unitary suffix would use \(T\le0.025\) to ensure bias error at most 0.05. An observed failure of that certificate is not itself a lower bound on the error of the single actual final measurement.

## Compute the witnesses without the full prefix
In the alternating frame the first two banks are a diagonal cubic phase on independent triples followed by reflected triples. Change to a uniform X chart only for the purpose of calculating the few correlations. On each first-bank triple the transformed raw amplitudes are
\[
             v(000)=6,\qquad v(z)=-2(-1)^{|z|}\quad(z\ne0),
\]
with normalization \(1/8\), from the three-bit Walsh transform of a single \(-1\) amid seven \(+1\)'s. The next bank is diagonal in this chart. For a real Pauli \(X^aZ^b\), \(a\cdot b=0\bmod2\), the chart interchanges \(a,b\) without a sign. Only reflected triples hit by the \(b\) shift can matter: all others cancel from its phase derivative. Use the union \(S\) of those triples and the observable's own supports. Every summand is a signed factor \((-1)^{a\cdot x+D(x)+D(x+b)}\) times the corresponding off-diagonal entry of the product input reduced to \(S\). That entry factors into local three-wire sums of products of two \(v\)'s over the omitted positions, divided by \(64\) per input cube. Thus only \(2^{|S|}\) labels and constant local partial sums are needed. Here \(|S|\le10\) even at the joint witness.

| Schedule | \(A\), \(C\) | Exact local \(P,Q\) | \((\mu,\nu,\xi)\) | Trace distance to every product \(AC\) |
| --- | --- | --- | --- | ---: |
| 15/16 | \((2,7,11)\), \((8,6,1)\) | \(Z_{11}\), \(X_1X_6X_8Z_6Z_8\) | \(0,-25/64,-23/256\) | \(>0.030\) |
| 18/10 | \((10,17,9)\), \((3,5,6)\) | \(X_9X_{10}X_{17}Z_9Z_{17}\), \(Z_5\) | \(-13/32,0,-21/256\) | \(>0.028\) |

Products with two \(XZ\) factors have even real Pauli sign convention and are Hermitian norm-one in the displayed order. The inequalities follow by substituting the indicated rational lower cutoffs into the necessary bound; no assumed standard error or approximate entropy is used. Originally \(A,C\) are independent after the first diagonal bank, so this is an actual first-bond growth effect, not a prior restriction imposed on the input.

This closes the specified pure buffer split with a uniform trace-distance error guarantee. It does not exclude contractions using a correlated buffer state, other partition choices, or a measured-observable-specific approximation that tolerates different full marginals. No P versus BQP or general tensor-rank claim is implied.

## Verification
The displayed fractions are reproduced both by the small X-chart product contraction and by an independent exact Pauli adjoint with tensor-product first-state expectations in the Z chart. Twenty-four independently relabelled nine-wire controls yield 123 matching exact correlations against full integer Walsh evolution. Only two genuine banks and at most ten active wire coordinates enter any signed sum for the original real witnesses; no \(2^n\)-entry frozen amplitude or true final output is used.

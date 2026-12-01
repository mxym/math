# Input-dependent residuals: exact search equivalences and a validation barrier

For the [reweighted Pauli trajectory records](FactorReweightedTrajectoryCertificates.md), uniform operator-norm checks are stronger than a single specified input needs. This note analyzes two genuinely input-dependent alternatives on general **explicit** native gate tables. Their unrestricted record search is equivalent to the corresponding physical readout problem, in the senses below. On the other hand, validating an *arbitrarily supplied* local record is PromiseBQP-complete even if the original circuit's true readout stays one known Pauli at every cut and the record is uniformly close in operator norm. This is not a lower bound on finding *some* good record, or hardness of the all-cut polynomial-\(\ell_1\) promise itself.

## 1. Physical residual quantities

The circuit starts on the all-zero computational input. List \(G_j\) in backward order; \(O_0=Z_t\) and \(O_j=G_j^\dagger O_{j-1}G_j\). Let \(\psi_j\) be the actual forward pure state at that cut, so \(\psi_{j-1}=G_j\psi_j\) and \(\psi_T=|0\rangle\). Set \(\beta=\langle\psi_0|Z_t|\psi_0\rangle\), with physical acceptance \((1-\beta)/2\). For a listed sparse Hermitian Pauli record \(Q_0=Z_t,Q_1,\ldots,Q_T\), use
\[
       R_j=Q_j-G_j^\dagger Q_{j-1}G_j,\qquad
       v_j=\langle\psi_j|R_j|\psi_j\rangle.
\]
There are two convenient sufficient input-only budgets,
\[
             A(Q)=\sum_j |v_j|,\qquad
             B(Q)=\sum_j \|R_j|\psi_j\rangle\| .
\]
In fact Hermiticity and the actual forward relation give
\[
          \sum_j v_j
          =\langle0|Q_T|0\rangle-\beta,\qquad
          |\langle0|Q_T|0\rangle-\beta|\le A(Q)\le B(Q).           \tag{1}
\]
No statement about the coefficients of \(O_j\) is needed for (1). Neither \(A\) nor \(B\) is a necessary measure of the physical error: unlike the signed aggregate, either can charge exact cancellations.

## 2. Unrestricted construction already includes the readout

For the expectation budget \(A\), the following two finite-output tasks are deterministically polynomial-time interreducible, with only a constant factor in the accuracy parameter:

* return a rational estimate of \(\beta\) with prescribed additive error;
* from the gates return a sparse record with \(A(Q)\) at most the prescribed additive error.

One direction evaluates the terminal list on basis input and applies (1). For the other, given a sufficiently accurate scalar \(\widehat\beta\), simply set every \(Q_j\), \(j\ge1\), to \(\widehat\beta I\), clipping the scalar to \([-1,1]\). All \(R_j\) except \(R_1\) vanish and \(A(Q)=|\widehat\beta-\beta|\). If the record must be an equal-weight mixture of signed atoms \(\pm L/s\) and zero for a known \(L\ge1\), round the scalar to a multiple of \(L/s\) in \([-L,L]\) and use repeated identities. With polynomial \(s=O(L/\epsilon)\) this pays an additional prescribed fraction of \(\epsilon\). The reduction uses no original coefficients, but it also shows why the existence of short input-only records does not furnish a new algorithm: they can merely encode the answer without approximating any actual observable in operator norm.

For the stronger action budget \(B\), consider the standard fixed-gap **decision** problem under a known polynomial full-trajectory norm bound. The following version is equivalent in the sense of uniform polynomial-time reductions: amplify the original decision by a fixed number of independent copies as below, then return any record of fixed action tolerance \(0<\epsilon<1/3\) for the amplified gate table. The decoder again uses (1). In the other direction, from the correct decision sign \(s\in\{+1,-1\}\), set every \(Q_j=sI\), \(j\ge1\), on the amplified circuit. If its probability of the wrong sign is \(e\), then the only term in \(B(Q)\) is exactly
\[
 \|(sI-G_1^\dagger Z_t G_1)\psi_1\|
          =\sqrt{2-2s\beta_{\rm amp}}=2\sqrt e.
\]
This is at most \(\epsilon\) after sufficiently many **constant** repetitions. To see that the amplifier stays within the same kind of promise, take an odd fixed number \(r\) of independent copies followed by a coherent reversible classical majority on their flags and fixed scratch. Ordinary independent repetition makes \(e\le\epsilon^2/4\). Every majority primitive acts on only a number \(d\) of qubits depending on \(r\), so its own observable norm is at most \(2^d\). After the complete majority gate is crossed backwards, the observable is diagonal on the flags and scratch because the compiled majority is an exact basis permutation. Each Pauli term is a product of \(Z\)'s on selected flags and scratch. Through the independent copies each flag \(Z\) follows that copy's original true trajectory, so tensor multiplication bounds the actual norm at every remaining primitive by \(2^d L^r\). The initial output remains one physical computational bit, with no postselection. This polynomial bound is known from the source promise and fixed replication count.

This equivalence is for **constant** action error and bounded-error decisions. It does not say that amplification to arbitrarily small error using an unbounded number of copies keeps a fixed polynomial exponent, or that one can use the same construction if \(Q_j\) must also approximate \(O_j\) uniformly.

## 3. Given-record validation is PromiseBQP-complete even in a trivial Pauli trajectory

With explicit bounded-local gates and explicit sparse \(Q_j\)'s of polynomially bounded coefficient norm, the promise decision between low and high \(A(Q)\), at a known inverse-polynomial gap, is in PromiseBQP. Expand \(R_j\) by local transfers and estimate its actual expectation from repetitions of the listed forward prefix and Pauli measurements. An additive inverse-polynomial error per term and per cut suffices, since absolute value is 1-Lipschitz. This procedure does not test the supplied all-cut norm promise. The test for \(B(Q)\) is equally in PromiseBQP: expand \(R_j^2\) as a polynomial-length Pauli list and estimate its nonnegative expectation to the squared desired per-cut accuracy, using \(|\sqrt x-\sqrt y|\le\sqrt{|x-y|}\) after clipping the estimate to be nonnegative.

Here is a hardness reduction with much stronger restrictions on the input records. Place an arbitrary standard BQP source \(U\) with output flag \(a\) on spectator data, and let its actual acceptance be \(p\). The observed physical output of the new circuit is on a separate untouched zero qubit \(t\). Add \(2r\) harmless Clifford gates on an additional spectator **after** \(U\), with \(r\) at least the source gate count plus one. Then every actual \(O_j\) is exactly the same \(Z_t\) and the true coefficient norm is 1 at every primitive. At the \(2r\) backward cuts corresponding to these gates, the forward data state has already completed \(U\) and \(t\) is still zero. Fix a positive rational constant \(\Lambda\), for example \(1/20\), and \(\lambda=\Lambda/(2r)\). Put
\[
                  E_a=\frac{I-Z_a}{2}.
\]
At each odd-indexed padded cut take \(Q_j=Z_t-\lambda Z_t E_a\), and take \(Q_j=Z_t\) at all other cuts. This is a two-term Pauli list: \((1-\lambda/2)Z_t+(\lambda/2)Z_t Z_a\), which has coefficient norm exactly 1. Both record endpoints are the correct exact Pauli. At the pads the residuals alternate \(-\lambda Z_tE_a,+\lambda Z_tE_a\), and elsewhere they are zero. Thus all residuals commute with each other, and
\[
                    A(Q)=\Lambda p,\qquad B(Q)=\Lambda\sqrt p.
\]
Every record operator is within \(\lambda=O(1/T)\) in operator norm of the true observable (with \(T\) now the full gate count), and each residual norm is at most \(\lambda\); their total uniform norm budget is just \(\Lambda\).

Consequently testing \(A(Q)\le\Lambda/3\) versus \(A(Q)\ge2\Lambda/3\) has the full ordinary BQP decision gap embedded, with an explicit gate-list reduction and no witness state or oracle supplied. For \(B(Q)\), the rational thresholds \(3\Lambda/5,4\Lambda/5\) suffice using \(\sqrt{1/3}<3/5\) and \(\sqrt{2/3}>4/5\). Even selecting the better of two supplied records can have this same difficulty: replace \(E_a\) by \(I-E_a\) in the second record, interchanging \(p\) and \(1-p\). The prescribed good and bad counts then have the same promised constant gap.

This hardness is **not** inherited by the original physical output, which is identically unaccepted. The signed aggregate in (1) is exactly zero for both proposals, and the exact original Pauli record is easy to construct on these instances. It says that treating arbitrarily given local input-dependent error tests as a free validation oracle is not justified. It leaves open a constructive strategy that picks a different record and proves error by grouping or exploiting signed cancellation, without solving the individual physical prefix tests.

The companion exact regression checks the forward/backward indexing, both residual budgets and menu choices on rational local gate lists, and the state-action and majority-amplification inequalities.

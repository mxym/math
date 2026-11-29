# The exact-counting threshold is width three for read-twice permutation programs

An oblivious permutation branching program has a listed variable schedule. At each step it applies one of two specified permutations to its finite state according to the selected input bit. Its exact counting problem is the number of bit strings accepted, not the decision problem on a supplied bit string.

**Theorem.** Counting the accepting assignments of a width-three read-twice permutation branching program is \(\#\mathrm P\)-complete under polynomial-time metric reductions (one exact count and a polynomial-time readout). The program may start and accept at the same single state and use only cycle instructions and fresh bits selecting a fixed reflection or the identity. Width two is in FP even without a read bound. Thus the threshold for exact counting in this model is three, unless \(\mathrm{FP}=\#\mathrm P\).

This is a purely classical and unrelativized precision boundary, also representable by the one-qubit conditional transfers of the [two-contact bus result](FactorSingleBusExactCount.md). It is not a claim about deciding a constant-gap promise or separating P and BQP.

## 1. Width two and the width-three transfer

For width two, each conditional permutation either flips or preserves the state. The net flip is the XOR of one affine bit function per step, including repeated occurrences of any bit. The result is an affine parity. It is either constant or balanced, so the exact count for any final accept set is elementary.

For width three take state labels \(0,1,2\), the cycle \(P=(0\,1\,2)\), and the reflection \(S=(1\,2)\). Let \(e_0=(1,0,0)^{\mathsf T}\), \(u=(1,1,1)^{\mathsf T}/3\), and \(v=e_0-u\). The average of \(I,S\) fixes \(u\), and on the zero-sum plane it is the orthogonal projection onto the line of \(v\). Put \(\omega=e^{2\pi i/3}\). For any integer \(a\),
\[
    \tfrac12(I+S)P^a v = f(a) v,\qquad
    f(a)=\tfrac12(\omega^a+\omega^{-a}).
\]
For \(a=0\bmod3\) this is immediate. Otherwise the rotated \(v\)'s overlap with \(v\) is \(-1/2\) of its squared norm, so the projected factor is \(-1/2\), as claimed.

Use blocks of cycle instructions and end each with a fresh independent bit selecting \(I\) or \(S\). Conditional on all other bits, averaging these once-read bits leaves an evolving distribution \(u+\kappa v\) where \(\kappa\) is multiplied by \(f(a)\) in a block whose total cycle exponent is \(a\). Start in state \(0\); its initial scalar is one. If \(K\) is the expected product of the block factors over the other uniform input bits, the final probability of state \(0\) is \((1+2K)/3\).

## 2. An Ising coefficient in one read-twice count

Use the quadratic nonnegative Boolean energy from the [exact bus counting reduction](FactorTwoVisitBusPrecision.md): for every AND gate \(z=xy\), add \(xy-2xz-2yz+3z\), for NOT add \((x+z-1)^2\), and for accepting output add \(1-o\). Each constraint has zero penalty exactly when satisfied and each accepting input has unique internal values. Call their sum \(E\). Introduce a reference sign; every wire bit becomes \((1-s_0s_i)/2\), so for integers \(C,J_{ij}\),
\[
       4E=C+\sum_{i<j}J_{ij}s_i s_j .
\]
Let \(B=\sum_{i<j}|J_{ij}|\), \(H_0=(B-C)/2\), and \(H=H_0+2E\). Equivalently \(H\) counts \(B\) unit penalties, each penalizing equality for positive \(J_{ij}\) or inequality for negative \(J_{ij}\). It lies in \([0,B]\), and every wire assignment has two sign lifts. Denote the number of signs (including the reference) by \(t\). The target is half the \(H_0\) coefficient of \(F(z)=\sum_s z^{H(s)}\), with zero answer if \(H_0\notin[0,B]\).

Make a multigraph of the unit penalties, and replicate every edge \(m=4(t+1)\) times. Give each replicated edge its own data bit \(x_e\). Choose its two incidence signs \((\sigma_{i,e},\sigma_{j,e})=(1,1)\) for an equality penalty or \((1,-1)\) for an inequality penalty (either endpoint order is allowed). For each vertex \(i\), set the signed degree \(d_i=\sum_{e\ni i}\sigma_{i,e}\). It is divisible by four. Give that vertex one program block with total exponent
\[
               c_i+\sum_{e\ni i}\sigma_{i,e}x_e,\qquad
                               c_i\equiv d_i/4\pmod3 .
\]
The exponent is realized by one conditional cycle instruction per incidence, incorporating the constant \(c_i\) in the first if needed, then one fresh reflection selector. For an isolated vertex use \(c_i=0\) and no data instruction. Every data bit is read at the two ends of its edge, and every reflection bit is read once. The polynomial-size schedule is oblivious.

Expand the average product of \(f\)'s into a sum over one auxiliary sign \(\tau_i=\pm1\) per vertex. The average over a shared data bit \(x_e\) on an edge \(ij\) gives the factor
\[
 \tfrac12(1+\omega^{\sigma_{i,e}\tau_i+\sigma_{j,e}\tau_j})
 =e^{-i\pi(\sigma_{i,e}\tau_i+\sigma_{j,e}\tau_j)/6}\,
       2^{-\mathbf 1[\sigma_{i,e}\tau_i=\sigma_{j,e}\tau_j]} .
\]
Check the three possible exponents \(0,2,-2\). The phase product at vertex \(i\) from all these factors is \(e^{-i\pi d_i\tau_i/6}\), exactly canceled by \(\omega^{c_i\tau_i}\). Thus the expected scalar is the real nonnegative value
\[
                                K=2^{-t} F(2^{-m}).                   \tag{1}
\]
The two reads impose the edge interactions; the signed-degree offset is what removes the otherwise nontrivial phase.

## 3. A single exact count and scope

Let \(N\) be the number of input bits of the branching program. From its accepting count \(A\) compute the exact probability \(p=A/2^N\), then \(K=(3p-1)/2\). Set \(R=2^m\), which exceeds \(2^t\). By (1) the integer \(R^B 2^t K\) packs the counts at successive \(H\)'s as its base-\(R\) digits (highest power for \(H=0\)). Extract the \(R^{B-H_0}\) digit, and divide by two because of the reference spin. All output and intermediate integers have polynomial bit size. This is a single-call reduction from counting accepting inputs of a Boolean circuit. Membership in \(\#\mathrm P\) is by guessing a bit string and following the explicit program.

One can lift the very same construction into a qubit bus whose \(X,Y\) Bloch plane realizes this two-dimensional representation of the cycle and reflection. Use a \(120^\circ\) turn about \(Z\) for \(P\), and \(X\)-axis \(180^\circ\) for \(S\). A \(|+\rangle\) start and final \(X\) readout give expectation \(K\), rather than classical state-0 probability \((1+2K)/3\). This lift preserves the two contacts and is fully unitary before the final measurement, but its bounded-error additive estimate remains classically randomized by sampling the fixed leaf labels.

[On the Power of Regular and Permutation Branching Programs](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2023.44) studies simulation by read-twice permutation programs and program width. [Width-two quantum branching programs](https://arxiv.org/abs/quant-ph/0201139) refer to quantum state dimension, not the two classical permutation states in this theorem. The count here uses fixed width exactly three, arbitrary known read-twice order, and an exact answer, rather than a pseudorandomness or bounded-error claim.

[Exact regression](verify_factor_width_three_read_twice_count.py) checks the cyclotomic identity and complete width-three program counts on small instances, as well as the single-query base-digit readback.

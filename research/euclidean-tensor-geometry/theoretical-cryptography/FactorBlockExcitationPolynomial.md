# Exact block-excitation probabilities from two CCZ banks

A candidate approximation uses the **actual known first-bank product** as a reference vacuum, not the all-plus product on individual wires. Keep selected excitation sectors and represent arbitrary quantum configurations inside those sectors. Before attempting a full physical-readout simulation, test whether one-quarter of the full configuration capacity could meet a uniform .05 bias certificate at the first affected cut. The sector mass can be computed with no amplitude array or actual suffix answer.

Let the initial input be all plus. The first complete Z-basis CCZ matching $A$ prepares $\lvert\phi\rangle=\bigotimes_{i=1}^m\lvert\phi_i\rangle$, each block a three-wire CCZ applied to all plus. In the alternating Fourier frame the next bank $B$ is the product of X-basis CCZ reflections. Consider the commuting block projectors $P_i=\lvert\phi_i\rangle\langle\phi_i\rvert$ and $Q_i=I-P_i$. An excitation means the $Q_i$ outcome, not simply a nonzero X-basis computational label. Their distribution is a hypothetical physical measurement on the exact intermediate state, not the final one-bit readout.

## Exact algebraic preflight

In a local X chart, the first-bank block has amplitude $3/4$ at $000$ and $-(-1)^{|x|}/4$ elsewhere. Thus its squared-modulus distribution $\mu_i$ has mass $9/16$ at zero and $1/16$ on each other label. Write $u_{i,J}$ for the indicator that the coordinates in source block $i$ touched by a set $J$ of reflected gates are all ones. Expanding the product of X-basis CCZ phases gives the exact post-second-bank state as a signed sum of $2^m$ products:
\[
  \lvert\psi\rangle=\sum_{J\subseteq B} (-2)^{|J|}\bigotimes_i (u_{i,J}\lvert\phi_i\rangle).
\]
The overlap of two such product branches with $P_i$ inserted is $v_{i,J}v_{i,L}$, for $v_{i,J}=\mathbb E_{\mu_i}u_{i,J}$. Without insertion the overlap is $v_{i,J\cup L}$. Values of $16v_{i,J}$ for zero, one, two, or three touched coordinates are $16,4,2,1$. Therefore the exact probability polynomial of the number of excited blocks, which is $\langle\psi|\prod_i(P_i+zQ_i)|\psi\rangle$, equals
\[
 \sum_{J,L\subseteq B}(-2)^{|J|+|L|}
  \prod_{i=1}^m \left[
    v_{i,J}v_{i,L}
     + z\big(v_{i,J\cup L}-v_{i,J}v_{i,L}\big)\right].
\]
This is a signed calculation of actual Born probabilities. Computing all coefficients needs $O(m^2 4^m)$ exact integer operations with $O(m)$-bit operands up to constant multiples and small index bookkeeping. There is a common denominator $256^m$. The $4^m$ pairs are smaller than the $8^m$ physical configuration list, but **only this two-bank diagnostic** is being computed, not a simulator for the full schedule.

## Quantitative stop on both frozen schedules

A named excitation subset $S$ spans a sector of dimension $7^{|S|}$. The all-excited sector therefore has capacity $7^m$. Any union of whole sectors whose total dimension is at most $2^{n-2}$ must discard it on either instance:

| Width / depth | Dimension of all-excited sector / full dimension | Exact probability in the all-excited sector |
|---|---:|---:|
| 15 / 16 | 16,807 / 32,768 | $12083175/1073741824\approx .0112533$ |
| 18 / 10 | 117,649 / 262,144 | $333821457/68719476736\approx .00485774$ |

For a normalized pure-state approximation confined to a retained sector sum with actual removed squared norm $q$, the best overlap is $\sqrt{1-q}$ and the best trace distance is $\sqrt q$. With a future norm-one readout, the usual suffix-independent bias certificate is at most $2\sqrt q$ for the normalized projection; to meet .05 this way requires $q\le 1/1600$. Even the single mandatory omitted sector exceeds that budget. This stops all selectors of whole sectors within the specified capacity, not merely a fixed threshold on the number of excitations.

It does **not** bound the actual error against the given final observable: the discarded sector can have cancellations or reduced influence on that observable. It also does not exclude changing the reference state, representing the all-excited component itself compactly, or a different certification mechanism. The diagnostic fails the preselected gate, so no full frozen state, target readout, or end-to-end timing was run.

Run **python3 verify_factor_block_excitation_polynomial.py**. It independently verifies every count probability on 48 small exact controls by constructing the state and applying orthogonal reset blocks (forbidden in the script on frozen widths), and then computes the two actual gate-table histograms solely from the signed polynomial.

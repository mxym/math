# Testing the two-error CRT signal with polynomial-time lattice reduction

**Status, 2026-11-30.** The [CRT entropy-window theorem](ring-lwe-crt-support-entropy-window.md) proves a strong *statistical* decision signal after two-row secret elimination. This note tests a direct algorithmic realization: LLL or bounded-block BKZ on the resulting short-preimage lattice. Small instances sometimes recover both errors; the success disappears in the tested larger instances, even when the projection is well past the information threshold. This is a finite screen, not a proof that every polynomial-time algorithm fails.

## 1. The actual public syndrome

For split prime \(q\), project two Ring-LWE rows onto \(r\) CRT slots and put \(c_j=a_{2,j}/a_{1,j}\) whenever the denominator is nonzero. The observable

\[
z=b_2-c\odot b_1=P_S(e_2)-c\odot P_S(e_1)
\]

has the form \(Ax=z\pmod q\), with \(x=(e_1,e_2)\in\mathbb Z^{2N}\) short and \(A=[-\operatorname{diag}(c)P_S\mid P_S]\in\mathbb F_q^{r\times2N}\). Under uniform responses, \(z\) is uniform. The previous theorem bounds the support of the planted syndrome by the square of the error typical-set size, so that \(r\log q>2N\log(\sqrt{2\pi e}\sigma)\) is the leading information threshold for growing \(\sigma\). This says nothing about finding \(x\).

The experiment `crt_two_error_embedding_screen.py` generates \(P_S\) from a primitive \(2N\)-th root, chooses \(c_j\) uniformly nonzero, draws each error coefficient from a Gaussian truncated at \(10\sigma\), and forms \(z\). It uses either:

1. a Kannan embedding of dimension \(2N+r+1\), looking for a reduced basis row whose syndrome block vanishes and whose target coordinate is \(\pm T\); or
2. LLL followed by Babai nearest plane in the homogeneous lattice of dimension \(2N+r\).

The default syndrome penalty is \(K=\lceil10\sigma\sqrt{2N}\rceil\), and the default embedding target coordinate is \(T=\lceil\sigma\sqrt{2N}\rceil\). `--scale` and `--last` allow sensitivity checks. An embedding success below means the planted error pair itself appears as a certified basis-row candidate. This criterion can miss combinations of reduced rows and does not measure all possible decoders.

## 2. Reproducible finite screen

| \(N\) | \(q\) | \(\sigma\) | \(r\) | \(r\log q/[2N\log(\sqrt{2\pi e}\sigma)]\) | LLL planted recovery, seeds 17/29/43 |
|---:|---:|---:|---:|---:|---:|
| 16 | 257 | 2 | 13 | 1.067 | 3/3 |
| 32 | 641 | 2 | 26 | 1.243 | 0/3 |
| 32 | 641 | 2 | 32 | 1.530 | 2/3 |
| 64 | 1153 | 2 | 64 | 1.669 | 0/3 |

At \(N=32,r=26\), seed 17, BKZ-20 and BKZ-30 with four loops also failed to return the planted pair; the true pair norm was 15.68, while the best target-coordinate basis row after BKZ-30 had norm 42.05. At \(N=64,r=64\), seed 17, the true norm was 20.78 and neither LLL nor BKZ-30 exposed a target-coordinate basis row at the default \(K\). Raising \(K\) to 10,000 forced valid syndrome rows to appear, but the shortest observed candidate had norm 420.93 and was not the planted pair. Setting \(T=1,2,4,8\) at the default \(K\) did not restore recovery. Babai nearest plane agreed with the finite success/failure pattern on the cases checked; at \(N=64,r=64,K=10{,}000\), it returned a valid but long preimage of norm 420.93. For \(N=64,\sigma=4,r=64\), the seed-17 LLL embedding also failed.

The ratio in the table is a leading *entropy scale*, not the finite-\(N\) rigorous threshold of the companion theorem: it drops the concentration slack and theta correction. Full projection \(r=N\) in the larger rows is deliberately easier than the proposed sublinear projection. The failures therefore concern this particular basis-row/Babai method at these parameters, not uniqueness or statistical separation. Three seeds are insufficient for a reliable recovery-rate estimate.

Example reproduction under WSL Ubuntu with `fpylll`:

```sh
python3 crt_two_error_embedding_screen.py --n 16 --q 257 --sigma 2 --r 13 --seed 17
python3 crt_two_error_embedding_screen.py --n 32 --q 641 --sigma 2 --r 26 --seed 17 --beta 30
python3 crt_two_error_embedding_screen.py --n 64 --q 1153 --sigma 2 --r 64 --seed 17 --scale 10000 --last 1
python3 crt_two_error_embedding_screen.py --n 64 --q 1153 --sigma 2 --r 64 --seed 17 --scale 10000 --method babai
```

## 3. Why the classic low-density analogy does not close the gap

The familiar density \(0.9408\ldots\) for subset sum is an average-case threshold **assuming an exact shortest-vector subroutine**, not a proved LLL threshold; see [Coster--LaMacchia--Odlyzko--Schnorr](https://static.aminer.org/pdf/PDF/000/950/958/solving_low_density_subset_sum_problems.pdf). A [recent analysis](https://drops.dagstuhl.de/storage/00lipics/lipics-vol364-stacs2026/html/LIPIcs.STACS.2026.57/LIPIcs.STACS.2026.57.html) requires weight bitlength \(\Theta(n^2)\) for its LLL theorem; its polynomial-time block-reduction extension still uses \(\Theta(n^2\log\log n/\log n)\) bits for fixed polynomial exponent. Here each modulus has only \(O(\log N)\) bits, and the total syndrome budget at the entropy window is \(O(N\log\log N)\) bits. These one-equation subset-sum theorems also do not directly apply to this structured multi-equation matrix.

There is an exact algebraic reason why \(r\log q\) bits of syndrome cannot simply be reinterpreted as a **single** modulus of size \(q^r\). For \(r>1\), every additive homomorphism \(\phi:(\mathbb Z/q\mathbb Z)^r\to\mathbb Z/q^r\mathbb Z\) has image in the subgroup killed by \(q\), which has only \(q\) elements. Hence \(\phi\) cannot be injective. Positional encoding of the \(r\) residues into one integer introduces carries, so it does not preserve the linear subset-sum equation without extra variables. The full \(r\)-equation lattice must be analyzed on its own.

There is a simple certificate that LLL's **worst-case approximation guarantee alone** cannot identify the planted vector. The homogeneous kernel lattice \(\{x:Ax=0\pmod q\}\) contains \(q e_i\) for every coordinate \(i\), so an independent competitor has length at most \(q=\operatorname{poly}(N)\). The embedded lattice has dimension \(\Theta(N)\), where LLL's generic approximation factor is exponential in \(N\). Thus this guarantee is much larger than any polynomial gap between the planted vector and the trivial \(q e_i\) vectors. This does not prove LLL fails on typical instances; the finite screen supplies concrete instances where the straightforward reduction fails.

The polynomial-algorithm route now has an exact task: exploit the structured matrix \([-\operatorname{diag}(c)P_S\mid P_S]\) to recognize or decode a short preimage at \(r=o(N)\) with polynomial work and provable success. Simply knowing that the syndrome distribution is far from uniform is insufficient.


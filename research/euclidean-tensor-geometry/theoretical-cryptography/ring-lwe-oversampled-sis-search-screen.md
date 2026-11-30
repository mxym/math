# Oversampling a short Ring-SIS relation: existence versus reduction quality

**Objective.** Find a polynomial-time algorithm for standard Ring-LWE. The one-coefficient Fourier criterion in `ring-lwe-mske-output-interface.md` reduces a split-prime, coefficient-Gaussian subclass to finding a public, nonzero short relation among ring samples. This note checks whether adding polynomially many samples helps *construct* that relation with ordinary fixed-block reduction. It does not provide the missing polynomial-time finder.

## 1. Sample-count geometry

Let $R_q=\mathbb F_q[X]/(X^N+1)$, where $N$ is a power of two and $q\equiv1\pmod{2N}$ is prime. Given $m$ independent public ring elements $a_i$, consider

\[
\Lambda_m=\{(u_1,\ldots,u_m)\in R^m:\sum_i a_i u_i=0\bmod q\}.
\]

Condition on one $a_i$ being a unit and normalize it to $1$. Then $\Lambda_m$ has integer dimension $D=mN$ and determinant $q^N$. Its determinant root is $q^{1/m}$.

The cube pigeonhole argument with $T=\lceil q^{1/m}/2\rceil$ gives, for every public instance, a nonzero mod-$q$ relation with

\[
Q(u)=\sum_i\|u_i\|_{2,\mathrm{coeff}}^2
\le mN(2T)^2=O(mNq^{2/m}). \tag{1}
\]

Here $2T<q$ for sufficiently large $q$, ensuring the collision difference is nonzero modulo $q$. For $q=\Theta(N)$ and $\sigma=\log_2 N$, the Fourier target is $B_F=q^2\log N/(2\pi^2\sigma^2)=\Theta(N^2/\log N)$. At fixed $m=2$, (1) is of order $N^2$, which does not certify $Q\le B_F$ asymptotically. At every fixed $m\ge3$, it does. Thus three ring samples are the first size where this simple deterministic existence proof enters the chosen Fourier budget.

For a **fixed** $m$, the GSA/GH proxy from `ring-lwe-rank3-sis-bkz-screen.md` predicts first-vector length $\delta_\kappa^{mN}q^{1/m}$. If $\kappa=\rho N$ and $q=\Theta(N)$, then

\[
mN\log\delta_\kappa
  \sim\frac{m}{2\rho}\log N,\qquad
\log(\beta_F/q^{1/m})
  \sim(1-1/m)\log N.
\]

Hence this **generic proxy** requires $\rho\gtrsim m^2/[2(m-1)]$: approximately $2.25N$ at $m=3$, $2.67N$ at $m=4$, $3.6N$ at $m=6$, and $4.57N$ at $m=8$. More samples improve the existence bound but enlarge the ambient basis faster than this model's first-vector quality improves. This is a heuristic about standard generic reduction, not a lower bound on Ring-SIS or on structure-aware algorithms. It does not cover $m$ growing with $N$ by the same fixed-$m$ asymptotic.

## 2. A finite oversampling screen

The reproducible script `rankm_sis_fpylll_probe.py` generates random $a_1,\ldots,a_{m-1}$ and a normalized final row $1$. It constructs an exact integer kernel basis, runs fpylll LLL with $\delta=0.99$ and optionally two BKZ-20 tours, scans every basis row for a nonzero mod-$q$ relation, and verifies the ring equation. It also reports the exact discrete-Gaussian Fourier moment from the Poisson theta expression. A public unit row may be chosen as any pivot; changing the pivot changes the basis, not the kernel lattice or the norm of a candidate mapped back to the original rows. A deterministic shuffle of the non-$q$ basis rows tests basis-order sensitivity.

At $N=64,q=6529,\sigma=\log_2N=6$, the Fourier budget is $B_F=249{,}481.19$. For public seed $0$:

| Ring samples $m$ | Basis preparation | BKZ-20 $Q$ | Active ring blocks | $Q/B_F$ |
|---:|---|---:|---:|---:|
| 3 | normalized last pivot; original order | 516,135 | 3 | 2.069 |
| 6 | normalized last pivot; original order | 516,135 | 3 | 2.069 |
| 6 | normalized last pivot; shuffle seed 0 | 398,603 | 6 | 1.598 |
| 6 | pivot 0; shuffle seed 0 | 329,922 | 6 | 1.322 |
| 8 | normalized last pivot; shuffle seed 0 | 347,731 | 8 | 1.394 |

For seeds 0–2, the unshuffled $m=4,5,6$ runs repeated the corresponding three-sample $Q$ exactly: their selected basis rows had zero coefficients in the newly added sample blocks. This is a **basis-order artifact**, not evidence that oversampling never helps. Shuffling exposed full-support relations and improved the finite objective. The alternative pivot improved it further in the listed instance. The best shown relation still misses the chosen $B_F$ threshold; its exact log Fourier moment is $-5.500$, which is a nonzero finite signal and does not itself settle asymptotic sample complexity. One seed and a few shuffles cannot establish a success-rate trend.

**Reproduction.** In an environment with fpylll and SymPy:

```sh
python3 rankm_sis_fpylll_probe.py --N 64 --q 6529 --sigma 6 --samples 6 --seeds 1 --q-first --bkz-block 20 --bkz-loops 2
python3 rankm_sis_fpylll_probe.py --N 64 --q 6529 --sigma 6 --samples 6 --seeds 1 --q-first --bkz-block 20 --bkz-loops 2 --shuffle-seed 0
python3 rankm_sis_fpylll_probe.py --N 64 --q 6529 --sigma 6 --samples 6 --seeds 1 --q-first --bkz-block 20 --bkz-loops 2 --shuffle-seed 0 --pivot 0
```

## 3. What a polynomial algorithm must add

The current fixed-block runs exploit extra samples only after basis randomization, and no asymptotic relation-length bound follows. A viable polynomial-time approach must use a property of the negacyclic multiplication constraints to control $Q(u)=O(B_F)$ with inverse-polynomial success as $N$ grows, or bypass the short-relation route entirely. The experiment suggests that *which* basis row is used as a unit pivot is worth treating as an algorithmic choice, but enumerating pivots and shuffles is still generic preprocessing and has no proven target guarantee.

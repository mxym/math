# Rank-three Ring-SIS search: generic-reduction screen

**Objective.** The polynomial-time Ring-LWE algorithm remains the goal. This note audits one sufficient search interface from `ring-lwe-mske-output-interface.md`: given independent public $a_1,a_2,a_3\in R_q=\mathbb F_q[X]/(X^N+1)$, find $u\not\equiv0\pmod q$ with

\[
\sum_{i=1}^3u_i a_i=0\pmod q,\qquad
Q(u)=\sum_{i=1}^3\|u_i\|_{2,\mathrm{coeff}}^2
\le B_F:=\frac{q^2\log N}{2\pi^2\sigma^2}. \tag{1}
\]

For split prime $q\equiv1\pmod{2N}$, an inverse-polynomial-success polynomial-time finder satisfying (1) on fresh independent public batches gives the previously proved one-coefficient Fourier distinguisher and, through the split-cyclotomic search-to-decision interface, secret recovery. A constant multiple of $B_F$ would still give inverse-polynomial bias; (1) fixes one convenient exponent. The equation and Euclidean norm are exactly a three-ring-sample Ring-SIS **search** instance. Calling this exact parameter family *provably hard* requires an applicable worst-case reduction with all its modulus, rank, norm and distribution hypotheses; a BKZ estimate alone cannot establish hardness.

## Geometry and the two approximation-factor denominators

Normalize the third row to $a_3=1$ when it is a unit. The integer coefficient kernel has dimension $D=3N$ and a block-triangular basis with determinant $q^N$, so its determinant root is $q^{1/3}$. The Gaussian-heuristic shortest-vector scale, if the heuristic applies to these structured lattices, is

\[
\lambda_{\rm GH}\simeq q^{1/3}V_D(1)^{-1/D}
\sim q^{1/3}\sqrt{D/(2\pi e)}. \tag{2}
\]

Set $q=\Theta(N)$ and $\sigma=\log_2N$. For the target length $\beta_F=\sqrt{B_F}$,

\[
\frac{\beta_F}{q^{1/3}}=\Theta\!\left(\frac{N^{2/3}}{\sqrt{\log N}}\right),\qquad
\frac{\beta_F}{\lambda_{\rm GH}}=\Theta\!\left(\frac{N^{1/6}}{\sqrt{\log N}}\right). \tag{3}
\]

The first ratio is the target Hermite factor relative to the determinant root. It is not an approximation factor relative to an actual shortest vector; the second ratio is only a Gaussian-heuristic proxy for that factor. The $\sqrt N$ in (2) matters when interpreting a claimed $N^{2/3}$ approximation margin.

## Generic BKZ proxy, not a lower bound

Use the elementary GSA/GH root-Hermite proxy

\[
\log\delta_\kappa=
\frac{\log(\kappa/(2\pi e))+\log(\pi\kappa)/\kappa}{2(\kappa-1)},
\quad \kappa\ge50. \tag{4}
\]

The predicted first-vector length is $\delta_\kappa^Dq^{1/3}$. Requiring this to be at most $\beta_F$ gives $D\log\delta_\kappa\le\log(\beta_F/q^{1/3})$. For $q=\Theta(N)$, $\sigma=\log_2N$, and $\kappa=\rho N$, the leading terms are $\frac{3}{2\rho}\log N\le\frac23\log N$, hence the proxy requires $\rho\gtrsim9/4$ asymptotically. Generic block enumeration or sieving with $\kappa=\Theta(N)$ has exponential modeled cost. This calculation does **not** rule out a ring-specific solver, an improved generic algorithm, or an instance family for which the model is inaccurate. The original [Chen–Nguyen BKZ 2.0 paper](https://www.iacr.org/archive/asiacrypt2011/70730001/70730001.pdf) uses a more detailed simulator and explicitly cautions about specially structured input bases; (4) is a simpler proxy, not their full simulator.

The script `rank3_sis_bkz_proxy.py` selects a prime $q\equiv1\pmod{2N}$ near $100N$, checks primality, and evaluates (4):

| $N$ | split prime $q$ | proxy block $\kappa$ |
|---:|---:|---:|
| 64 | 6529 | 50, the model's lower calibration boundary |
| 128 | 12289 | 95 |
| 256 | 25601 | 263 |
| 512 | 50177 | 626 |
| 1024 | 114689 | 1365 |

The expression $100N+1$ is always $1\pmod{2N}$ for these powers of two, but is often **composite**; e.g. $N=128$ gives 12801. Split-prime Ring-LWE conclusions therefore need an actual prime such as those in the table. The determinant calculation itself also applies to a normalized unit row over a composite modulus, but the cited split-prime search-to-decision interface does not follow from that alone.

## Finite exact-kernel experiment

`rank3_sis_lll_probe.py` builds the full integer kernel basis. `rank3_sis_fpylll_probe.py` puts the $q\mathbb Z^N$ rows first (`--q-first`), runs fpylll LLL with $\delta=0.99$ and optionally two BKZ tours, scans **all** basis rows, discards rows zero modulo $q$, verifies the exact ring-kernel identity, and evaluates the discrete-Gaussian Fourier moment by its Poisson theta formula. The original and reversed basis order differ materially, so the choice is recorded. The third public row is normalized to one; two independently uniform rows remain.

For $\sigma=\log_2N$, the deterministic three-sample pigeonhole bound $Q_{\rm exist}=3N(2\lceil q^{1/3}/2\rceil)^2$ lies **inside** $B_F$ at both tested sizes:

| $(N,q,\sigma)$ | $Q_{\rm exist}\le$ | $B_F$ | LLL $Q$ | BKZ-20 $Q$ | BKZ-20 log Fourier moment |
|---|---:|---:|---:|---:|---:|
| $(64,6529,6)$, seeds 0–2 | 76,800 | 249,481 | 729,181; 547,557; 558,774 | 516,135; 446,798; 383,735 | −8.604; −7.448; −6.397 |
| $(128,12289,7)$, seed 0 | 221,184 | 757,584 | 248,229,453 | 189,134,528 | −1211.333 |

The $N=128$ BKZ run used 128-bit MPFR because automatic floating-point BKZ on a different $N=128$ instance raised an `infinite loop in babai` runtime error. Every reported candidate passed the exact modular-kernel assertion. At $N=64$, the best returned relation still has a nonzero Fourier moment of about $0.001667$; failing the chosen $1/N$ target is not a proof of uselessness. At $N=128$, the exact log moment is about $-1211.333$, matching the lower-bound exponent to three decimals. These are seeded finite diagnostics, not a random-instance theorem or a complexity lower bound. Ordinary BKZ-20 did not find the relation whose existence the pigeonhole bound certifies.

**Reproduction.** With Python/SymPy run `python rank3_sis_bkz_proxy.py`. In an environment with fpylll and SymPy, run `python rank3_sis_fpylll_probe.py --N 64 --q 6529 --sigma 6 --seeds 3 --q-first --bkz-block 20 --bkz-loops 2` and `python rank3_sis_fpylll_probe.py --N 128 --q 12289 --sigma 7 --seeds 1 --q-first --bkz-block 20 --bkz-loops 2 --precision 128`. Set `--bkz-block 0` to reproduce the LLL column.

**Algorithmic next step.** The productive target is a method exploiting the *negacyclic multiplication constraints* to return a relation with $Q=O(B_F)$ in polynomial time and inverse-polynomial success on random rows, or a different polynomial-time Ring-LWE statistic that avoids relation search. More generic BKZ tuning alone does not address the asymptotic gap shown by (4), but this screen is not an impossibility result.

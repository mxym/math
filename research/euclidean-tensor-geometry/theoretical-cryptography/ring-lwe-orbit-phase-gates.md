# Quantum orbit and quadratic-phase gates for a Ring-LWE solver

**Status, 2026-11-30.** These checks delimit proposed quantum algorithm steps; they do not solve Ring-LWE. The 2026 [Wen–Zheng MLWE–IP-M-EDCP paper](https://eprint.iacr.org/2026/155) already constructs exponential-branch states in a specified integer-evaluated interface. Branch count alone is therefore not a new polynomial-time algorithm.

## 1. The $2N$-orbit is a coset, with a preparation cost

Let $q$ be an odd prime, $N$ a power of two, $R_q=\mathbb F_q[X]/(X^N+1)$, $A=(R_q,+)$, and $U=\langle X\rangle$ of order $K=2N$. In $G=A\rtimes U$, the set

$$
H_s=\{(u,(1-u)s):u\in U\}
$$

is a subgroup. Left-multiplication by $(1,x_0-s)$ gives the support of the proposed orbit state $K^{-1/2}\sum_u|u,x_0-us\rangle$. For $0<k<2N$, $X^k-1$ is a unit in $R_q$, since every root of $X^N+1$ has exact order $2N$ in odd characteristic. Thus every nonzero dual frequency has a full orbit of size $K$.

Assume a uniform secret, an independent uniform coset base, and access to the *clean* orbit state. After the additive QFT and measurement of the uniform frequency $w$, the branch state has phases $\exp(-2\pi i\langle w,us\rangle/q)$. Averaging over the secret gives $I_K/K$ for $w\ne0$, because the $K$ characters are distinct; the $w=0$ state is secret independent. The one-state Holevo information is exactly

$$
\chi_K=(1-q^{-N})\log_2 K\quad\text{bits}. \tag{1}
$$

The analogous clean two-branch state carries $\chi_2=1-q^{-N}$ bit. A secret-independent quantum channel that uses only $t$ independent such two-branch states, with no other secret-dependent input, cannot output a perfect orbit state for the same ensemble unless $t\ge\log_2(2N)$, by data processing and entropy subadditivity. This allows a polynomial conversion but rules out free *single-state* amplification from norm-preserving rotations. Ordinary classical Ring-LWE samples do not supply either clean state as an axiom. [Regev's original DCP definition](https://cims.nyu.edu/~regev/papers/quantum_average.pdf) even permits failed singleton registers.

In the split-prime case the measured $w$ is uniform, so selecting at most $r$ nonzero CRT frequencies succeeds with probability

$$
q^{-N}\sum_{h=0}^r\binom Nh(q-1)^h. \tag{2}
$$

A sparse-NTT sieve must account for that selection or provide another state-preparation mechanism. Likewise, for two independent uniform labels, $w_1+X^{-\Delta}w_2$ remains uniform for any fixed $\Delta$; an additional quantified collision condition is needed.

## 2. Finite phase resolution

For a normalized state $|\phi_z\rangle=\sum_{c=-B}^B a_c e^{-2\pi i cz/q}|c\rangle$ with $B\le q/4$, all relative phases for neighboring $z$ lie in an arc of half-width $2\pi B/q$, hence

$$
|\langle\phi_z|\phi_{z+1}\rangle|
\ge\cos(2\pi B/q). \tag{3}
$$

For $t$ copies, Helstrom bounds adjacent-label discrimination success by $(1+\sqrt{1-\cos^{2t}(2\pi B/q)})/2$. Constant advantage requires $t=\Omega(q^2/B^2)$ when $B/q$ is small. This is a preparation-conditional bound, not a universal output-noise law. A uniform window over the full modulus permits exact Fourier recovery, so a universal RMS floor $q/(2\pi B)$ is false without a restricted-window premise. At $q=1009,B=8$, the exact neighboring overlap is $0.99953474$; even the conservative bound needs at least 116 copies for success $3/4$.

## 3. Exact chirp comb law and paired cancellation

For even $D$, integer $a$, and $S_a(y)=\sum_{k=0}^{D-1}\exp(\pi i(ak^2+2ky)/D)$, put $g=\gcd(a,D)$, $a'=a/g$, $D'=D/g$. When $a'D'$ is odd, $g$ is necessarily even. Periodic chirp autocorrelation gives

$$
|S_a(y)|=
\begin{cases}
\sqrt{Dg},&y\equiv0\pmod g,\quad a'D'\text{ even},\\
\sqrt{Dg},&y\equiv g/2\pmod g,\quad a'D'\text{ odd},\\
0,&\text{otherwise}.
\end{cases} \tag{4}
$$

Indeed the autocorrelation at shift $h$ is $D e^{\pi i a h^2/D}\mathbf1_{D\mid ah}$; its Fourier transform proves (4). For $g=1$ the normalized magnitude is flat $1/\sqrt D$. For $g>1$ there is a genuine comb, but its support is determined by public gcd/parity data. Example: $D=8,a=2$ has only even $y$ and $|S_a(y)|/D=1/2$.

Two independent normalized conjugate chirps can be projected onto equal indices, canceling their public quadratic phases, but that projection succeeds with probability $1/D$. A perfectly correlated equal-index input cancels deterministically only if the correlation is already supplied. A useful paired-phase Ring-LWE algorithm must specify how the correlation is prepared from its samples, the total success probability, and a *secret-dependent* advantage. A public $O(1)$ peak or an unconditioned claim $\Pr(u=0)>q^{-N}$ does not meet that test.

The companion verify_quantum_ring_interfaces.py checks finite orbit, phase, and chirp identities at $N=4,q=17$, $D=8,16$, and related small parameters; the proofs above carry the general statements.


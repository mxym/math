# Startup-stage and residual-size guards in Costa–Harvey's bit bound

Source: Edgar Costa and David Harvey, [*Faster deterministic integer factorization*, arXiv:1201.2116v1](https://arxiv.org/pdf/1201.2116v1), Definitions 3 and 6, Propositions 7 and 9, and proof of Theorem 1; journal DOI [10.1090/S0025-5718-2013-02707-X](https://doi.org/10.1090/S0025-5718-2013-02707-X). The theorem concerns **complete prime factorization of every binary input**, in deterministic multitape bit complexity $O(M_{\rm int}(N^{1/4}\log N/\sqrt{\log\log N}))$. Here $M_{\rm int}$ is an integer multiplication cost envelope; the bound is not a count of word operations, an expected bound, or a bound polynomial in binary input length. Proposition 9 is a more restricted theorem: for wheel modulus $Q$, $\rho=\varphi(Q)$, stage $r$ with $b=4^r\rho Q$, and supplied modulus $n$, it assumes $(n,Q)=1$ and **strictly** $b<n$. The first statement does not assume these conditions as external promises on the original input. This note audits mathematical implications and cost bookkeeping, without a new factoring procedure.

## 1. The first stage does not inherit a preceding cutoff

Use $N$ for the original integer, $n$ for a residual label, and $Q=\prod_{p<B}p$ with $B=(\log N)/11$ as in the last proof. The proof bounds the number of invocations at each $b$ by $O(\log N/\log b)$ on the ground that prime factors at most $b/4$ have already been removed. This reasoning does apply at all stages $r\ge1$: a new stage inherits the preceding negative assertion, and passing to a divisor of a residual label preserves that assertion. It does not apply verbatim at $r=0$. The initial coprimality leaves possible primes at least $B$, not necessarily larger than $b_0/4$ for $b_0=\rho Q$.

In fact this is an asymptotically real difference even if one records whole multiplicities at once. Consider the purely symbolic labels
\[
 N_Y=\prod_{Y<p\le2Y}p .
\]
The prime number theorem gives $\log N_Y\sim Y$ and $B\sim Y/11<Y$. Hence all primes of $N_Y$ survive the initial coprimality condition. The same theorem and Mertens' estimate as used in the paper give
\[
 \log Q=B+o(B),\qquad
 \log b_0=2B+o(B)=(2/11+o(1))\log N_Y .
\]
All labelled primes are at most $2Y<b_0$, eventually. Even if the stage is counted only while its strict premise $n>b_0$ still holds, a succession of valid single-prime outputs must account for at least
\[
 \frac{\log N_Y-\log b_0}{\log(2Y)}
 = (9/11+o(1))\frac{\log N_Y}{\log\log N_Y}
\]
of those labels before the cutoff can fail. The primes are distinct; grouping equal factors cannot explain this discrepancy. The printed estimate $O(\log N_Y/\log b_0)$ is instead $O(1)$ for this family. This is a statement about size labels and the proof's per-stage call count, not an empirical runtime lower bound.

The theorem's bit bound is unaffected by this first-stage exception. Counting as many as $O(\log N)$ calls there, Proposition 9's displayed expression still charges only $N^{1/5+o(1)}$ altogether: $Q=O(N^{1/10})$, $\rho\le Q$, and the multiplication envelope used in the source is $s^{1+o(1)}$. This remains below the stated bound. The later-stage argument is valid with the inherited cutoff, including multiplicities: if a recorded prime is larger than $b/4$ then it contributes at least $\log(b/4)$ to the sum of log sizes. Only one final negative call per stage is needed in that accounting.

## 2. The residual label and the denominator list have separate guards

The strict premise of Proposition 9 is $b<n$, where $n$ is its **current** input, not the starting $N$. A bound on $b/\sqrt N$ alone does not verify this premise after the label has shrunk. When $r\ge1$, if $1<n\le b$ and all prime factors are larger than $b/4$, then for $b\ge16$ the residual is prime: a composite label, counting multiplicity, would be larger than $(b/4)^2\ge b$. Bounded labels below this constant cause no asymptotic issue. At $r=0$, the same reasoning is unavailable. But on the remaining size class $n\le b_0$, the independently proved [Bostan–Gaudry–Schost Theorem 11](https://specfun.inria.fr/bostan/publications/BoGaSc07.pdf), already cited by Costa–Harvey, supplies a complete bit bound $O(M_{\rm int}(b_0^{1/4}\log b_0))\subseteq O(N^{1/20+o(1)})$ using $b_0\le Q^2=O(N^{1/5})$. Thus accounting for the size class separately does not require applying Proposition 9 outside its hypotheses and does not change the main bit bound.

There is also an exact difference between the formal empty product at $r=0$ and the merged integer list in the proof of Proposition 9. For $r\ge1$, put $\beta=2^r$ and $d_i=2^i\rho$ for $0\le i<r$. Expanding Definition 6 gives two families of cross-differences:
\[
   2^i+j\beta,\qquad (d_i+1+j)\beta\qquad(-d_i\le j\le d_i).
\]
Because $2\mid Q$ and $(n,Q)=1$, $\beta$ is a unit modulo $n$. The second family at $i=r-1$ accounts for all the ordinary integer tests $2,\ldots,2^r\rho+1$ in the merged list; smaller $i$ introduce no new such tests. The first family never contains zero as an integer: $2^i+j2^r=2^i(1+j2^{r-i})$ with $r-i\ge1$. Its absolute values are at most $2^{r-1}+2^{2r-1}\rho\le b$. Thus the merged criterion at positive $r$ is equivalent to the stated unit premises, including signs, and its nonunit witness is an actual nonzero integer of absolute value at most $b$, not just an arbitrary nonunit residue.

At $r=0$, the natural extension of the product in Definition 6 is the empty product $1$, and the initial table in Proposition 7 uses no recursive shift. Consequently the list $2,\ldots,\rho+1$ is not equivalent to the vacuous product condition. For instance the fixed parameters $Q=30$, $\rho=8$, $n=343$, $r=0$ have $b=240<n$ and $(n,Q)=1$, but the printed list contains the nonunit $7$. This extra test is not by itself a correctness failure: its integers still lie in $[1,b]$, so a nonunit is genuine evidence that a prime divisor at most $b$ exists. The point is that a failed optional test is not a failed recursive premise at $r=0$.

**Verification and scope.** Fixed finite checks covered 989 first-family cross-differences and 611 merged-list unit cases, 71,913 forward interval labels in the source product identity, and 3,768 labelled pairs for the late residual inequality. These only test arithmetic implications with predefined numbers. The prime-window example and cost envelopes are proved above and neither assume nor provide a way to extract unknown factors.

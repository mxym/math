# Two finite checks on the eight paired families

Write $P_0=\{3,5,7,11,13,19,23,47\}$ and $E=\{17,31,37\}$. For a positive integer $W$, write $\operatorname{supp}(W)$ for the set of prime divisors. The [earlier support classification](../EACBalancedCores.md) motivates examining $P_0\cup V$ for $V\subseteq E$ and $W=2N+1$. Neither finite statement below requires the classification, the $abc$ inequality or a hypothesis about the distribution of prime pairs.

**Computational Theorem 16.** For every even $4\le N\le10^{24}$ such that
$$
                   P_0\subseteq\operatorname{supp}(2N+1)
                         \subseteq P_0\cup E,
$$
there is a prime $p\le4451$ for which $N-p$ is prime. The [compressed witness stream](paired_witnesses_24.bin.gz) contains one $p$ per center. The set contains 2,530,284 centers, of which 2,425,573 exceed $4\cdot10^{18}$. This is a sparse family, with no claim about the intervening integers.

**Computational Theorem 17.** For every even $4\le N\le10^{40}$ with $P=\operatorname{supp}(2N+1)$ as above and $2p+1\mid 2N+1$ for every $p\in P$, at least one of the integers
$$
                  R_p=\frac{(2N+1)/(2p+1)-1}{2}
$$
is composite. Thus no paired EAC of these eight shapes and multiplier $h=2$ occurs in that interval. For a formal system of that shape the [score](PrimeTensor.md) is at least 1 under the local functional rules. Other components are not excluded. The second bound does not extend the first one.

## 1. Producing and verifying prime pairs

Put $F_0=\prod_{p\in P_0}p=308393085$. The possible $W$ in the first statement are exactly
$$
        W=F_0\prod_{q\in P_0\cup E}q^{t_q},\qquad t_q\ge0,\qquad
        W\le2\cdot10^{24}+1,\qquad W\equiv1\pmod4 .
$$
The product is unique by prime factorization. The [generator](paired_goldbach.cpp) loops through nonnegative exponents in increasing order, starting at the outermost prime 37 and ending at 3, using the reverse of the displayed list $3,5,7,11,13,19,23,47,17,31,37$. The loops stop when the partial product exceeds the bound. Retain exactly the displayed congruence. Store $p$ as one unsigned 16-bit little-endian integer for each center in this traversal order. The [text log](paired_goldbach_24.txt) records increasing maxima along the traversal and the corresponding $N,p,N-p$.

We use [Sorenson and Webster, Theorem 1.1](https://arxiv.org/pdf/1509.00864#page=2), which puts the least composite passing the strong probable-prime tests to the first 13 prime bases at
$$
              \psi_{13}=3317044064679887385961981>10^{24}.
$$
Small summands are ordinary sieve primes. All proposed large summands $q=N-p$ satisfy $41<q<\psi_{13}$ and are odd. To certify one, write $q-1=2^s d$ with $d$ odd. For every prime base $b$ through 41 we require $b^d=1\bmod q$ or $b^{2^j d}=-1\bmod q$ for some $0\le j<s$. This uses the published finite bound to conclude primality. The paper's separate running-time heuristic plays no role. A preliminary test of divisibility by small primes can only skip witnesses.

The [checker](check_paired_finite.py) independently counts centers by splitting the list into alternating subsets. For each partial product on the left, the right products are sorted by residue modulo 4, and binary search counts the matching residue up to the quotient bound. The full replay additionally verifies every pair in the stream. It can use GMP via gmpy2 or Python's exact modular powers in reverse exponent order. No truth of the theorem is inferred merely from the number of recorded pairs.

## 2. Ruling out simultaneous primality

Fix $P=P_0\cup V$ and $v_p=2p+1$. The eight mandatory $v_p$ are $7,11,15,23,27,39,47,95$, and the optional ones are $35,63,75$. Their prime factors all belong to $P_0$. The divisibility hypothesis is therefore equivalent, at this support, to starting at
$$
       W_*=\operatorname{lcm}\left(\prod_{p\in P}p,\,(v_p)_{p\in P}\right)
$$
and multiplying by arbitrary nonnegative powers of the primes of $P$. Retain $W\equiv1\bmod4$ up to $2\cdot10^{40}+1$. All $R_p$ are odd, since $v_p\equiv3\bmod4$. They exceed 997 by the initial lower bound on $W_*$ and $v_p\le95$.

The [eight-family search](paired_search.cpp) uses the following tests.

1. For an odd prime $q\le997$ outside $P$, $W\equiv v_p\bmod q$ gives the proper divisor $q\mid R_p$. Discard that center.
2. For the remaining centers, take the $R_p$ in the indicated order and test $b^{R_p-1}=1\bmod R_p$ at bases 2 and 3. Any failure proves compositeness by Fermat's little theorem. A complete pass would be left unresolved.

There are 727,716,292 eligible centers. Of these 727,030,761 are discarded at the first step, and the other 685,531 fail a Fermat congruence. The [log](paired_search_40.txt) breaks this down by family and by the first failing label in step 2. No simultaneous passes remain. These tests use no upper cutoff for a pseudoprime theorem. In particular no passing label is declared prime by step 2.

The checker recounts the full exponent sets by the split method above. For a separate run through $10^{20}$ it constructs all $R_p$ before screening and compares every rejection bucket using a product gcd and Python modular powers. Agreement of these smaller runs does not constitute an independent full-range compositeness proof.

## Reproduction

From this directory, use Python 3.9 or later, a C++17 compiler and GMP with its C++ interface. For the optional Python speedup install gmpy2, or use the `--stdlib` flag on the checker. The long replay checks the entire Goldbach witness stream.

```sh
work=$(mktemp -d)
clang++ -std=c++17 -O3 paired_search.cpp -o "$work/search" $(pkg-config --cflags --libs gmpxx)
clang++ -std=c++17 -O3 paired_goldbach.cpp -o "$work/gold" $(pkg-config --cflags --libs gmpxx)
"$work/search" 40 > "$work/negative"
"$work/search" 20 > "$work/small"
"$work/gold" 24 "$work/witnesses" > "$work/positive"
cmp "$work/negative" paired_search_40.txt
cmp "$work/positive" paired_goldbach_24.txt
gzip -dc paired_witnesses_24.bin.gz | cmp - "$work/witnesses"
python3 -B -O check_paired_finite.py --small "$work/small" --stream paired_witnesses_24.bin.gz
```

These computer-assisted statements are not formalized. For the full conjecture, excluding a particular terminal component and exhibiting an actual representation are logically different tasks. [Bożek's implication](https://arxiv.org/pdf/1909.09900) only forces the existence of some exceptional autonomous component at a counterexample.

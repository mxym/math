# Erdős #1204: the greedy mean first fails at 93, and span and mean have the same normalized endpoints

Research note, 1 December 2026. The analytic argument and the finite search were author checked; the finite search was run in two different forms.

A finite set of integers is *admissible* if it omits at least one residue class modulo every prime. For \(k\ge1\), let \(A(k)\) be the least possible largest entry of a \(k\)-element admissible set of nonnegative integers, and \(B(k)\) its least possible mean. Let \(g_1=0\), and let \(g_{j+1}\) be the least integer greater than \(g_j\) for which \(\{g_1,\ldots,g_{j+1}\}\) is admissible. Write \(G_k=\{g_1,\ldots,g_k\}\) and \(S_k=\sum_{j=1}^k g_j\).

The finite result is
\[
 kB(k)=S_k\quad(1\le k\le92),\qquad
 93B(93)=22474<22480=S_{93}.
 \tag{1}
\]
In particular the first failure of **mean** optimality is at size 93. An explicit improvement is \(G_{93}\setminus\{282,530\}\ \cup\{366,440\}\). The counterexample itself requires no optimality computation: its omitted residues are listed below. The first-failure and exact-minimum statements are finite-exhaustion results.

The analytic result is
\[
 \liminf_{k\to\infty}\frac{B(k)}{k\log k}
    =\frac12\liminf_{k\to\infty}\frac{A(k)}{k\log k},
 \qquad
 \limsup_{k\to\infty}\frac{B(k)}{k\log k}
    =\frac12\limsup_{k\to\infty}\frac{A(k)}{k\log k}.
 \tag{2}
\]
Thus a normalized asymptotic constant exists for one extremal problem if and only if it exists for the other; either constant determines the other. We do not establish their existence or values.

**Prior work.** [Erdős (1980), p. 108, §6 item 5](https://www.renyi.hu/~p_erdos/1980-03.pdf#page=20) asks both extremal questions and proposes the greedy sequence, saying there is no reason to expect it to give either minimum; this note does not disprove a conjecture of Erdős asserting greedy optimality. [Erdős Problem 1204](https://www.erdosproblems.com/1204) records the prefix lower bound on \(B\) used below. [Patrick White's working report, §§2–5](https://www.erdosproblemaday.com/report/1204) gives the exact reflection and residue-vector reductions, verifies greedy-mean optimality for \(k\le22\), and gives conditional values of the lower limits using Granville's result. The finite calculation here concerns the mean, not the extensively tabulated span \(A(k)\). The upper-limit transfer in (2) comes from an additional shared-endpoint decomposition that also works without any hypothesis about zeroes of \(L\)-functions.

## 1. Transfer of both asymptotic endpoints

Translation lets us normalize a minimizing set to start at zero. If a normalized admissible set has span \(d\), its reflection in \(d/2\) is admissible and the two means sum to \(d\). Also the prefix of length \(j\) of any normalized admissible set has its \(j\)-th entry at least \(A(j)\). Consequently
\[
 \frac1K\sum_{j=1}^K A(j)\le B(K)\le\frac{A(K)}2.
 \tag{3}
\]
The lower-limit assertion in (2) follows at once: for any \(e>0\), eventually \(A(j)\ge(\alpha-e)j\log j\), where \(\alpha=\liminf A(j)/(j\log j)\), and \(\sum_{j\le K}j\log j\sim\tfrac12 K^2\log K\). The upper bound in (3) gives the reverse inequality.

For the upper-limit assertion, a normalized admissible set of size \(m+n-1\), split into its first \(m\) and last \(n\) entries, has two admissible spans summing to the original span. The pieces share their single endpoint. Taking minima gives
\[
 A(m+n-1)\ge A(m)+A(n)\qquad(m,n\ge1).
 \tag{4}
\]
Thus for \(k\ge2\) and \(j\ge1\), \(A(j)\ge\lfloor(j-1)/(k-1)\rfloor A(k)\), since \(A(1)=0\), \(A\) is nonnegative, and (4) can be iterated. For a fixed integer \(t\ge2\), take \(K=t(k-1)+1\) in (3) to get
\[
 B\bigl(t(k-1)+1\bigr)\ \ge\
 \frac{(k-1)t(t-1)/2+t}{t(k-1)+1}\,A(k).
 \tag{5}
\]
Indeed the floors have each value \(0,1,\ldots,t-1\) exactly \(k-1\) times and have value \(t\) once. Along a sequence of \(k\)'s attaining \(\limsup A(k)/(k\log k)\), division by \(K\log K\) in (5) gives a lower bound for \(\limsup B(K)/(K\log K)\) of \((t-1)/(2t)\) times that upper limit for \(A\), because \(K/k\to t\) and \(\log K/\log k\to1\). Now let \(t\) tend to infinity. The matching upper bound is again (3). The normalized quantities are bounded, e.g. choose \(k\) primes larger than \(k\) and use the prime number theorem for their span; these primes omit zero for each prime at most \(k\) and are admissible by cardinality for larger primes. The proof only uses hereditary exclusion and translation/reflection for its arithmetic-set steps.

## 2. A small certificate of the failure at size 93

For reference, direct greedy generation gives the following first 93 entries:
```text
0, 2, 6, 8, 12, 18, 20, 26, 30, 32, 36, 42, 48, 50, 56, 62,
68, 72, 78, 86, 90, 96, 98, 102, 110, 116, 120, 128, 132, 138,
140, 146, 152, 156, 158, 162, 168, 176, 182, 186, 188, 198, 200,
210, 212, 216, 230, 240, 242, 246, 252, 260, 266, 270, 272, 278,
282, 288, 306, 308, 312, 320, 336, 338, 342, 348, 350, 362, 372,
380, 386, 392, 396, 410, 420, 422, 426, 428, 438, 450, 452, 462,
468, 470, 476, 488, 492, 498, 506, 510, 512, 516, 530
```

To regenerate the list, start with 0 and test each even \(x=2,4,\ldots,530\), appending it exactly when the enlarged set misses a residue for every prime not exceeding its size. Odd \(x>0\) never pass after 0 because of modulus 2. This produces 93 entries and sum 22480. The sequence itself also appears as [OEIS A135311](https://oeis.org/A135311); no values from it were used as input.

Delete 282 and 530 and insert 366 and 440 in the list. The resulting sum is \(22480-282-530+366+440=22474\). For the new set the following are single omitted residues, listed in order against **all** primes through 93:
```text
prime:    2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89
omitted:  1 1 4 3  5  1  7  9 11 25 15 23 13 21 14 31  1  9 14  5  3 13  1 14
```
Any prime larger than 93 misses a residue automatically. In particular the move replaces the omitted residue 33 modulo 37 with 23: 282 had residue 23, and both 366 and 440 have residue 33. The direct certificate settles greedy nonoptimality at 93 regardless of the exact search.

## 3. Complete finite search for (1)

The bounded search rests on an induction that makes the coordinate range much smaller than a bound by the whole sum. Assume that the greedy prefix of size \(k-1\) has minimum sum \(S_{k-1}\). Any admissible \(k\)-tuple with sum strictly below \(S_k\) then has top entry strictly below \(g_k\), since its first \(k-1\) sum to at least \(S_{k-1}\). An improving set may be normalized to have minimum zero, so the prime 2 forces all its entries to be even. Thus it suffices to search the finite set \(\{2j:0\le j<g_k/2\}\). For \(k=1\) optimality is immediate; the empty finite candidate domain also passes the same search test.

For \(k\le92\) test for a sum strictly below \(L=S_k\); for \(k=93\) test for a sum strictly below \(L=22474\), the witnessed value. In the last case the same coordinate cap applies since \(L<S_{93}\). Here is the exact first recurrence, with \(S\) the current set of surviving **halved** coordinates, and \(p_i\) the increasing list of primes \(2<p\le k\).

1. Initially \(S=\{0,1,\ldots,g_k/2-1\}\) and \(i=0\) (zero-based prime indexing).
2. If \(S\) has fewer than \(k\) entries, or if twice the sum of its \(k\) smallest entries is at least \(L\), return “no improvement” from this branch.
3. If there is no unused \(p_i\) left, return the \(k\) smallest entries, doubled. Otherwise for each \(1\le r<p_i\), recurse at \(i+1\) on \(S\setminus\{j:j\equiv r\bmod p_i\}\). Return “no improvement” precisely when every child does.

Multiplication by 2 is invertible modulo each \(p_i\), so the omitted residue condition is unchanged by halving; residue 0 cannot be chosen as omitted because the normalized set contains 0. The node bound is valid because taking any \(k\) other surviving entries cannot decrease the sum. After all primes through \(k\) have been imposed, every choice inside the surviving set is admissible, including the first \(k\). The recurrence therefore excludes no possible improvement. It gave no improvement at any of the 93 tests. The final 9 rows of the computation are below. A node means any call of the recurrence, including calls pruned at step 2. Counting all calls gives 871,033 in total.

| \(k\) | \(g_k\) | \(S_k\) | tested \(L\) | calls |
|---:|---:|---:|---:|---:|
| 85 | 476 | 18428 | 18428 | 38369 |
| 86 | 488 | 18916 | 18916 | 43133 |
| 87 | 492 | 19408 | 19408 | 47975 |
| 88 | 498 | 19906 | 19906 | 53335 |
| 89 | 506 | 20412 | 20412 | 58927 |
| 90 | 510 | 20922 | 20922 | 64551 |
| 91 | 512 | 21434 | 21434 | 70169 |
| 92 | 516 | 21950 | 21950 | 75815 |
| 93 | 530 | 22480 | 22474 | 81843 |

For all 93 rows taken as the arrays \([k,g_k,S_k,L,\text{calls}]\) in one minified JSON array, with no newlines, the SHA-256 digest is `8ad70395506498174b3d4d4ee4cbb42e0fabbd15b2f4bc9b0fd19b56725273f4`. The greedy list itself, in the same format, has digest `725ca6b362c75dcc1a1dda10a0c0c9e6742ba41de845fe2abbb5a702f67725a2`.

As a separate arithmetic cross-check, the greedy list was independently regenerated by checking residue sets of each candidate. A second search did not use bitsets or a predetermined prime order: at each node it took the \(k\) smallest surviving even integers, pruned by their actual sum against the incumbent, and, if this candidate violated admissibility, branched on a prime for which it covered all residues. For that prime it deleted each nonzero residue in turn; only children with \(k\) survivors and sum below the incumbent were kept. It chose a violating prime with the fewest surviving choices and used memoization on the actual survivor tuples. If the \(k\) smallest themselves were admissible, they were optimal among the node's survivors and could replace the incumbent. Starting at \(S_k\) found no improvement through size 92; for 93 it found the displayed improvement and no smaller sum. On this version the counts of distinct states at 90, 91, 92, and 93 were respectively 4059, 4385, 4709, and 5047 (58,692 across sizes 1 through 93). The second recurrence is valid because every admissible subset must omit a nonzero class at the selected prime regardless of why the tentative smallest tuple violated it.

This proves (1) by induction through the last tested size and stops there. Nothing in the finite search bounds later greedy departures or resolves the common asymptotic problem in (2).

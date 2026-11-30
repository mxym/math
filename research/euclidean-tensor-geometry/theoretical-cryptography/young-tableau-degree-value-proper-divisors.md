# Proper divisors of symmetric-group degree values when the shape is unknown

For a partition \(\lambda\), let \(f^\lambda\) be its number of standard Young tableaux, equivalently the degree of the associated irreducible representation of the symmetric group. The input here is only the positive integer \(N\) in binary, not \(\lambda\) or the size of its underlying set.

Call a shape nondegenerate when at least two cells lie outside its first row **and** at least two lie outside its first column. A one-row shape has degree \(1\), and \((a,1)\) has degree \(a\), so removing those shapes and their transposes is essential: the one-cell tail would make the representation condition vacuous.

## Theorem

Let \(L=\lfloor\log_2 N\rfloor+1\) and \(N>1\).

1. It can be decided in \(2^{O(\sqrt L)}\operatorname{poly}(L)\) deterministic bit operations whether \(N=f^\lambda\) for any nondegenerate shape. The procedure can list all such shapes in compressed row notation, with a possible transposition. If \(N\) is composite and has such a representation, there is a procedure at the same bit cost that produces one proper divisor.
2. The divisor procedure does not need any supplied width, rank, prime-factor count, or shape. On a promised input with \(w=\omega(N)\) distinct prime factors, its time is also \(2^{O(\sqrt{w\log(w+2)})}\operatorname{poly}(L)\). Independently, if a representing shape has Durfee size \(r\) (the largest \(r\) with an \(r\)-by-\(r\) square in the diagram), the time is also \(L^{O(r)}\). The procedure can combine the bounds by interleaving the two searches below.
3. Thus the procedure has a deterministic bit-polynomial guarantee, among these degree values, in either of two cases: some representing shape has bounded Durfee size, or \(\omega(N)=O((\log L)^2/\log\log(L+2))\). The latter can grow and does not bound any prime multiplicity. These are guarantees under representation promises, not a test that an arbitrary integer belongs to a given prime-support range.

Every output divisor is checked by ordinary integer division. No group, diagram, factor, or oracle is given. The result concerns a proper divisor, not in general a complete prime factorization.

## 1. There are only linearly many cells off the long row

A tableau is a linear extension of the row and column order on its diagram. If a smaller diagram is contained in a larger one, any standard tableau on the smaller diagram can be extended in at least one way, by filling the extra cells in a fixed compatible order with the larger labels. This gives monotonicity under inclusion.

By transposition assume that the first row is at least as long as the first column. Write \(\lambda=(a,\mu)\), \(h=\ell(\lambda)\le a\), and \(t=|\mu|\). The hook \((a,1^{h-1})\) is a contained diagram with \(\binom{a+h-2}{h-1}\) tableaux, counted by choosing the entries below its top left cell. Since \(a-1\ge h-1\), this is at least \(2^{h-1}\) (choose one from each of \(h-1\) disjoint pairs). Hence \(h-1\le\log_2 N\).

Now order the diagonals \(i+j=\text{constant}\) by their sum. The entries within each diagonal can be ordered in any way, since comparable cells have strictly increasing coordinate sum. If the nonempty diagonal sizes are \(d_1,\ldots,d_s\), this gives
\[
N\ \ge\ \prod_i d_i!\ \ge\ 2^{\sum_i(d_i-1)}
=2^{a+t-s}\ \ge\ 2^{t-h+1},
\]
because \(s\le a+h-1\). Combining the two bounds yields
\[
t\le 2\log_2 N\le 2L. \tag{1}
\]
Also \(a\le N\), by the subdiagram \((a,1)\), whose degree is \(a\), since the tail is nonempty.

## 2. Reading a row-length parameter without constructing a huge diagram

For a specified nonempty tail \(\mu\), let \(b=\mu_1\) and \(P_\mu\) be its hook product. Write \(\mu'_j\) for its column heights. By the [Frame–Robinson–Thrall hook-length formula](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/hook-graphs-of-the-symmetric-group/B1533D44F5B1DBF6B6903C79AFFDCFEE), first-row hooks after column \(b\) cancel \((a-b)!\). The remaining formula is
\[
 f^{(a,\mu)}
 =\frac{1}{P_\mu}\,
 \frac{\displaystyle\prod_{k=a-b+1}^{a+t} k}
      {\displaystyle\prod_{j=1}^{b}(a-j+1+\mu'_j)}. \tag{2}
\]
The \(b\) displayed denominator factors are distinct (strictly decreasing in \(j\)) and belong to the consecutive numerator interval: the smallest is at least \(a-b+2\), and the largest is \(a+\ell(\mu)\le a+t\). Remove these \(b\) entries exactly. The result is a product of precisely \(t\) distinct positive integers divided by \(P_\mu\), with every retained integer \(a+c\) in the interval in (2). Also \(P_\mu=t!/f^\mu\) is a positive integer and \(P_\mu\le t!\).

The function \(a\mapsto f^{(a,\mu)}\) is strictly increasing for \(a\ge b\). Appending the largest entry at the new top-row cell injects old tableaux into new ones; a tableau with the largest entry in the last row's final cell exists and is not in the image. Bisection therefore finds the unique equality if it exists in the interval
\[
\max(b,\ell(\mu)+1)\le a\le N .
\]
This uses \(O(L)\) exact comparisons. Computing \(\mu\)'s hooks, explicitly retaining the short numerator interval, and multiplying only its \(t\le2L\) retained entries is bit-polynomial; there is no \((a+t)!\) computation at exponential \(a\). Intermediate lengths are \(O(L^2)\) for the numerator and \(O(L\log(L+2))\) for \(P_\mu\).

List partitions \(\mu\) in order of increasing \(t=2,\ldots,2L\), and use this bisection for each. The listing cost through size \(T\) is \(\operatorname{poly}(L)e^{O(\sqrt T)}\): the elementary generating-product bound \(p(t)\le e^{O(\sqrt t)}\) follows by bounding
\(\log\prod_{j\ge1}(1-e^{-\delta j})^{-1}\le\delta^{-1}\sum_{k\ge1}k^{-2}\) and choosing \(\delta=t^{-1/2}\). Enumerating nonincreasing parts recursively with the usual remaining-sum bound has at most polynomial overhead per partition. This proves the decision and listing bound using (1). Each normalized shape has a transpose of the same degree; both can be represented by recording the computed row list and a transposition flag, without expanding an exponentially long column.

## 3. A found shape gives an actual divisor

First test all integers from \(2\) to \(6L\) that are strictly smaller than \(N\) for divisibility. If a representing shape has \(a<2t\), then its total size is less than \(3t\le6L\). The degree divides the factorial of its size, so when \(N\) is composite this branch already finds a proper divisor. Thus on a composite input, if the initial tests fail, every representation has \(a\ge2t\). On arbitrary inputs the divisor procedure can simply skip all hits with \(a<2t\) after trial division; the separate recognition procedure does not skip them.

With \(a\ge2t\), all \(t\) retained entries in (2) are at least \(t+1\). Cancel \(P_\mu\) across those entries using successive gcds with the remaining denominator. The denominator divides their product, so at the end it is \(1\). The resulting integers have product \(N\). At least two exceed \(1\): otherwise the denominator paid for at least \(t-1\) entire entries, whose product is at least \((t+1)^{t-1}>t!\) because \(t\ge2\). This contradicts \(P_\mu\le t!\). Either of two nonunit residuals is a true proper divisor.

## 4. Two genuinely smaller lists

**Few distinct prime factors.** After the initial tests fail, every prime in any residual exceeds \(6L\). No prime can divide two different residuals, because it would divide the nonzero difference of their original distinct retained entries, which has magnitude at most \(t+b-1<4L\). Consequently the number of nonunits is at most \(w=\omega(N)\), even with repeated prime powers. For \(t>w\) at least \(t-w\) whole entries were then canceled, so
\[
(t+1)^{t-w}\le P_\mu\le t!
  \le t^t\,2^{-\lfloor t/2\rfloor}.
\]
The last inequality uses the first \(\lfloor t/2\rfloor\) factorial factors, each at most \(t/2\). Thus \(\lfloor t/2\rfloor\le w\log_2 t\), which implies \(t=O(w\log(w+2))\) (or the same bound trivially if \(t\le w\)). Listing tails by increasing size reaches the promise within this bound without being told \(w\).

**Bounded Durfee size.** If a representing shape \(\lambda\) has Durfee size \(r\), its tail \(\mu\) has Durfee size at most \(r\), since deleting the first row cannot enlarge a square. Its row and column lengths are at most \(2L\) by (1). Enumerate tails by increasing Durfee size \(d\) using their two arrays of Frobenius coordinates: the arm and leg lengths of the \(d\) diagonal cells. These are two strictly decreasing arrays of \(d\) nonnegative integers, each at most \(2L\), which determine the diagram by their hooks. Include only tails with \(2\le t\le 2L\). Through \(d=r\) there are at most \(L^{O(r)}\) tuples, reconstructible and testable in polynomial bit time per tuple. Interleave this search with the increasing-tail-size search, stopping when a checked divisor is found or the unrestricted tail list is exhausted.

## 5. Boundary, checks, and credit

A non-hook example is \(N=f^{(4055,2)}=8{,}223{,}539=2027\cdot4057\), with both primes exceeding \(6L=138\) and the shape absent from the input. The formula for this two-cell tail is \((a-1)(a+2)/2\). This example is also outside the nondegenerate multinomial-value class: by the [two-prime classification and its elementary cancellation proof in this repository](multinomial-value-proper-divisors.md#3-scope-checks), a two-prime multinomial value other than the small exceptions \(6,35\) has the form \(p(2p\pm1)\) with both \(p\) and the other factor prime. Here \(4057=2\cdot2027+3\).

The partial guarantee must not be confused with complete factoring on all these degree values. For an arbitrary \(v\ge2\), the nondegenerate shape \((2v-1,1,1)\) has degree \(\binom{2v}{2}=v(2v-1)\) and Durfee size \(1\). Complete prime factorization on just this promised subfamily would give the complete factorization of \(v\) at polynomial bit overhead. This is the same binomial embedding used in the earlier multinomial note, not a new hardness claim.

Checks by exact integer arithmetic covered all \(3{,}060\) normalized nondegenerate diagrams of total size \(4,\ldots,23\): direct full hook product versus (2), the diagonal counting inequality, and root recovery by bisection. In \(315\) cases with \(a\ge2t\), exact gcd cancellation also checked the product and the existence of two nonunits. The rough two-prime example was separately reconstructed and evaluated.

The hook-length formula and the polynomial dimension for an appended first row are classical; see also [Cohen–Zemel, arXiv:2410.16758](https://arxiv.org/abs/2410.16758) for binomial-basis structure for a *given* tail, and [Balog–Bessenrodt–Olsson–Ono](https://www.cambridge.org/core/journals/journal-of-the-london-mathematical-society/article/abs/prime-power-degree-representations-of-the-symmetric-and-alternating-groups/A76DF74E31B7F51EF06A7D491B406A73) for prime-power degree classification. Those works do not supply here the inverse-from-value search. The prior [multinomial-value note](multinomial-value-proper-divisors.md) already uses gcd cancellation for inverse binomial values, and its hook cases overlap this note. The point here is the uniform unknown-*diagram* bound (1), the distinct-prime support bound for tail search, and their inverse/divisor guarantees beyond hooks and multinomial values. No global priority claim is made.

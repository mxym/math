# MacMahon's segmented numbers through one billion: an exact census and a conditional block-length law

Research note, 1 December 2026. Author checked.

Let \(a_1=1\), and recursively choose the least positive integer not already expressible as a sum of one or more consecutive chosen terms. This is the increasing MacMahon–Andrews sequence [OEIS A002048](https://oeis.org/A002048). The counting function \(A(x)=\#\{i:a_i\le x\}\) satisfies the following exact finite result:
\[
 A(10^9)=161{,}419{,}066,\qquad
 a_{161{,}419{,}066}=999{,}999{,}998,\qquad
 a_{100{,}000{,}000}=608{,}124{,}103.
\]
There are exactly \(1{,}814{,}709{,}645\) representations of integers in \([1,10^9]\) as sums of at least two consecutive terms, counted with multiplicity. Forward generation and the opposite-direction verification agree bit by bit. These results extend the [public OEIS table](https://oeis.org/A002048), which reaches 10,000 terms, and a [public 40,000-term computation](https://botnet.com/topics/6e7b4bbe-623a-4e0f-9ca4-1c8a76beeab7) located in the search; no claim about the longest computation ever made is needed.

A separate **conditional** result describes how the sizes and lengths of these representations would be distributed on the Andrews asymptotic. It is not a proof of that asymptotic or of the two limits in [Erdős Problem 359](https://www.erdosproblems.com/359). The historical references are [Andrews (1975), pp. 922–923](https://doi.org/10.1080/00029890.1975.11993980), [Erdős (1977), p. 70](https://webmail.math-inst.hu/~p_erdos/1977-27.pdf#page=28), and Š. Porubský, *On MacMahon's segmented numbers and related sequences*, Nieuw Arch. Wisk. (3) **25** (1977), 403–408. Porubský's subsequence statements are recorded on the problem page; his full article was not available here. The start is specifically \(a_1=1\), the case asked about in both limits.

## 1. Exact result and reproducibility

| \(x\) | \(A(x)\) | Last term at most \(x\) |
|--:|--:|--:|
| \(10^3\) | 345 | 995 |
| \(10^4\) | 2,810 | 9,997 |
| \(10^5\) | 24,110 | 100,000 |
| \(10^6\) | 215,081 | 1,000,000 |
| \(10^7\) | 1,946,900 | 9,999,995 |
| \(10^8\) | 17,644,282 | 99,999,998 |
| \(2\cdot10^8\) | 34,323,631 | 200,000,000 |
| \(5\cdot10^8\) | 82,831,385 | 500,000,000 |
| \(10^9\) | 161,419,066 | 999,999,998 |

Among consecutive terms with both endpoints at most \(10^9\), the maximum gap is 109, attained for example from \(865{,}516{,}912\) to \(865{,}517{,}021\). This is a finite maximum.

Here are some fixed-index comparisons with the conjecture. The last column is \(a_k\log\log k/(k\log k)\); its finite values do not determine a limit.

| \(k\) | \(a_k\) | Ratio |
|--:|--:|--:|
| 100 | 274 | 0.908647 |
| 1,000 | 3,165 | 0.885500 |
| 10,000 | 39,129 | 0.943279 |
| 40,000 | 170,299 | 0.948407 |
| 100,000 | 448,386 | 0.951642 |
| \(10^6\) | 4,982,192 | 0.946921 |
| \(10^7\) | 55,317,745 | 0.954084 |
| \(10^8\) | 608,124,103 | 0.961829 |

### Generation

Keep a bit set \(B\) for values known to be nontrivial consecutive sums, and scan \(t=1,\ldots,X\) in increasing order. If \(B[t]\) is unset, select \(t\) and mark every sum at most \(X\) of \(t\) plus a nonempty suffix of the earlier selected sequence. Keep a separate bit set \(S\) for the selected values. The standard suffix marking is also used in [Samuel Reid's routine on OEIS](https://oeis.org/A002048/a002048_1.c.txt).

\[
 \begin{array}{l}
 B\gets\emptyset,\quad S\gets\emptyset,\quad T\gets\text{empty list of recent selected terms};\\
 \text{for }t=1,\ldots,X:\\
 \quad\text{if }t\notin B:\\
 \qquad S\gets S\cup\{t\},\quad v\gets t;\\
 \qquad\text{for }b\text{ in }T\text{ from newest to oldest}:\\
 \qquad\quad v\gets v+b;\quad\text{if }v>X\text{ then break; otherwise mark }v\text{ in }B;\\
 \qquad\text{append }t\text{ to }T\text{ and discard its oldest term if capacity is exceeded.}
 \end{array}
\]
The capacity can be any integer \(\ge\lfloor\sqrt{2X}\rfloor+1\). Indeed any sum of \(r\) distinct positive terms is at least \(r(r+1)/2\), so no relevant block is longer than \(\sqrt{2X}\). The stopping rule for a single suffix does not omit any later suffix because all terms are positive. At stage \(t\), if \(t\) is not attained by such a previously marked block it is selected, while singleton representations of all earlier selected values are accounted for by the increasing scan itself. A block formed by a later selection cannot affect an earlier value. This establishes agreement with the greedy recurrence at each stage.

### Opposite-direction check

Clear \(B\), keep \(S\), and run \(t=X,\ldots,1\) backwards. Whenever \(t\in S\), mark sums of \(t\) plus the consecutive selected terms immediately **after** it in \(S\), adding them one at a time from nearest to farthest; stop before a sum exceeding \(X\). Keep the same capacity of recently encountered terms. Verify that \(S\cap B=\varnothing\) and \(S\cup B=[1,X]\) in the resulting bit sets. This counts blocks by their *first*, not their last, term. The disjoint-cover check by itself certifies the candidate: at each scan position \(t\), any nontrivial block representing \(t\) consists entirely of smaller selected terms, and contiguity in the final prefix is the same as contiguity in the terms already encountered. Thus this condition forces exactly the greedy choice at every \(t\).

Both passes enumerate exactly \(1{,}814{,}709{,}645\) successful nontrivial block updates at \(X=10^9\). SHA-256 digests of the membership bit arrays are listed below. Bit \(t\bmod32\) of word \(\lfloor t/32\rfloor\) indicates \(t\), with word indices starting at zero, and each word is serialized little-endian through word \(\lfloor X/32\rfloor\), including zero padding and bit 0 clear. The two coverage digests are equal. A full wordwise occurrence and disjointness check gave zero mismatching words, not just a hash comparison.

| Bit set | SHA-256 |
|---|---|
| Selected \(S\) | `559c59506e946ecabf3e7c0847a475b38b7a0cea7062b88c44a3c981d9331efb` |
| Nontrivial representations, forward or reverse | `499e00d0dec0f6593f877bbf9e0c92240b6b0b86974cf4d5c23e9569ed98ad39` |

Two packed arrays and a circular list were used, giving 250,000,008 bytes for the two bit sets at this bound and 262,144 additional bytes for the 65,536-slot list of 32-bit terms, excluding runtime overhead. Each length \(r\) has at most \(A(X/r)\le X/r\) blocks with sum \(\le X\), by looking at the first term; length is at most \(\sqrt{2X}\). Hence the stated array method uses \(O(X\log X)\) ordinary integer operations per pass (including at most one failed extension per term) and \(2X+O(\sqrt X\log X)\) bits. Wall-clock measurements are not part of the result.

## 2. What the Andrews asymptotic would imply for representations

Let \(b_1<b_2<\ldots\) be any positive integer sequence with counting function \(F(x)\), and assume, for a fixed \(c>0\),
\[
                 F(x)\sim \frac{c\,x\log\log x}{\log x}.       \tag{1}
\]
For the sequence \(a_i\), the Andrews conjecture would give (1) with \(c=1\) by inversion. For example, \(\log x\sim\log k\) and \(\log\log x\sim\log\log k\) when \(x=a_k\) under the conjecture, and \(a_{k+1}/a_k\to1\) handles intermediate \(x\).

Write \(R(X,L)\) for the number, counted with multiplicity, of pairs of indices specifying a consecutive block of length at most \(L\) and sum at most \(X\), including singleton blocks. For a fixed length \(r\), its first term must be at most \(X/r\); conversely every block ending with a term at most \(X/r\) has sum at most \(X\). It follows that
\[
 F(X/r)-r+1\ \le\ R(X,r)-R(X,r-1)\ \le\ F(X/r).
\]
All admissible blocks have length at most \(\lfloor\sqrt{2X}\rfloor\). Summing the two bounds gives, uniformly for \(1\le L\le\lfloor\sqrt{2X}\rfloor\),
\[
 R(X,L)=\sum_{r\le L}F(X/r)+O(L^2).                          \tag{2}
\]
In particular the additive error is \(O(X)\) across the full range, smaller than the main scale below.

By (1), uniformly over the same \(r\), one has
\[
 F(X/r)=(c+o(1))\frac{X\log\log X}{r\log(X/r)}.
\]
Indeed \(X/r\ge\sqrt{X/2}\to\infty\) and \(\log\log(X/r)=\log\log X+O(1)\) there. The function \(u\mapsto 1/[u\log(X/u)]\) is decreasing for \(1\le u\le\sqrt{2X}\) once \(X\) is large. The sum differs from its integral from 1 to \(L\) by \(O(1/\log X)\), and
\[
 \int_1^L \frac{du}{u\log(X/u)}
       =-\log\!\left(1-\frac{\log L}{\log X}\right).
\]
For each fixed \(0<\theta<1/2\), (2) therefore gives
\[
 R(X,\lfloor X^\theta\rfloor)
      \sim -c\log(1-\theta)\,X\log\log X,\qquad
 R(X,\lfloor\sqrt{2X}\rfloor)
      \sim c\log 2\,X\log\log X.                             \tag{3}
\]
Cutting off exactly at \(\lfloor\sqrt X\rfloor\) instead of the largest possible length changes no leading constant. Singletons are negligible in (3) by (1).

For a uniformly chosen block among all those with sum \(T\le X\), the joint limiting law of \((T/X,\log r/\log X)\), where \(r\) is its length, is that of two independent variables. The first is uniform on \([0,1]\) and the second has distribution function
\[
 \Pr(\log r/\log X\le\theta)\ \longrightarrow\
 \frac{-\log(1-\theta)}{\log 2},\qquad 0\le\theta\le1/2.
\]
For the joint probability with \(T\le tX\), for fixed \(0<t\le1\) use the same count (2) at \(tX\) with cutoff \(L=\lfloor X^\theta\rfloor\), noting \(\log L/\log(tX)\to\theta\) and \(\log\log(tX)\sim\log\log X\). If \(\theta=1/2\), cap \(L\) at the maximum allowed length for \(tX\), which leaves the same logarithmic exponent \(1/2\). This multiplies the limit by \(t\). The endpoint \(\theta=0\) follows from the negligible singleton contribution, and \(t=0\) from positivity. Thus the conditional law is a claim about blocks counted with multiplicity, not about choosing a represented integer uniformly.

For comparison only, including singletons the exact census gives \(R(10^9,\lfloor\sqrt{2\cdot10^9}\rfloor)=1{,}976{,}128{,}711\), about \(0.940518\) of the predicted total \((\log 2)10^9\log\log(10^9)\) for \(c=1\). Neither this finite comparison nor (3) proves (1).

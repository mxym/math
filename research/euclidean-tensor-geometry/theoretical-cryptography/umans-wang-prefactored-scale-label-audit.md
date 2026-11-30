# Scale and label assumptions in the Umans–Wang conditional bit bound

## Source and scope

This is a model audit of Chris Umans and Siki Wang, [*A number-theoretic conjecture implying faster algorithms for polynomial factorization and integer factorization*, arXiv:2511.10851v1](https://arxiv.org/pdf/2511.10851v1). The integer theorem is §5, not the randomized polynomial theorem in §4. Theorem 5.2 starts at the individual integer input $N$, sets $n=\lfloor\sqrt N\rfloor$, and assumes a covering list at that scale, fast modular interval-product access, and a deterministic routine returning the prime labels of individual list entries. The bound counts bit time, with the cost of arithmetic on binary integers discussed at the beginning of §5.1. Theorem 5.5 states a deterministic bound $\widetilde O(N^{\max(\alpha,\beta)/2+o(1)})$ assuming the Strong Prefactored $(\alpha,\beta)$-Divisor Conjecture. Even the proposed $1/6$ is an exponential-time bound in the input bit length, not classical polynomial time in that length, and neither theorem is a claim about random-input or expected time. The present note neither designs a factorization process nor proves or disproves the high-rank conjecture.

The issue is what can actually be concluded from the printed premises. Two facts need to be kept separate: a **scale** must cover the given input at the right cost, and the **ordered labels of the cover** must be accessible at that scale. The quantitative scale formula below and the progression counterexamples are pure mathematical comparisons.

## 1. From infinitely many scales to a single-input bound

Conjecture 3.3, box 3, asks for sets that are sums of at most $n^{o(1)}$ progressions. Conjecture 5.1 additionally asks for cheap factorizations of the differences. Both start with an assertion at **infinitely many** $n$. The proof of Theorem 5.5 instantiates the fixed-scale interface of Theorem 5.2. Literal cofinal existence of covers is different from uniform access to a useful cover at the scale of each $N$. In particular the extra label hypothesis is not itself a method for locating the useful scales and their descriptions.

Here is the exact loss from just replacing a requested scale by a larger one. Let the available scales be $2\le m_1<m_2<\cdots$, and write
$$
M(n)=\min\{m_j:m_j\ge n\},\qquad
G=\limsup_{j\to\infty}\frac{\log m_{j+1}}{\log m_j}.
$$
The purely numerical identity is
$$
\limsup_{n\to\infty}\frac{\log M(n)}{\log n}=G. \tag{1}
$$
Indeed, for integers $m_j<n\le m_{j+1}$ the quotient is largest at $n=m_j+1$. Also $\log(m_j+1)/\log m_j\to1$, even if the other ratio is unbounded. This proves (1).

A cover at a larger scale also covers the requested smaller scale, so if a **uniform** supplier and the required callbacks are assumed with a time guarantee $M^{\gamma+o(1)}$ including identification of the chosen scale $M$, $\gamma>0$, the formal padding bound has exponent at most $\gamma G/2$ in $N$ for finite $G$, provided the one-scale reduction is supplied. Here $\log N=2\log n+o(1)$, and the negligible exponent loss remains negligible when the ratio is bounded. This is a worst exponent of the **displayed padding bound**, not a lower bound on actual time. For $G=1$, i.e. $m_{j+1}=m_j^{1+o(1)}$, this argument preserves $\gamma/2$ uniformly. Cofinality alone even allows $G=\infty$ (for example $m_{j+1}=2^{m_j}$). If the cover data are available only at the exact scales $m_j$, the individual scale estimates apply to the windows $m_j^2\le N<(m_j+1)^2$ for which those data are supplied; this is not a worst-case statement over all integers.

Thus the proof as written needs a scale and uniform-access interpretation stronger than unqualified existence on an infinite subsequence for a uniform exponent over all $N$. Assumed availability at all sufficiently large scales would also avoid this issue. The argument is not that the genuine cover conjecture must have large gaps, or that other routes cannot pass between the scales. Neither is established here.

## 2. Cardinality does not count progression representations

Lemma 5.3, Appendix A.1, represents a set by a sum of progressions
$$
S=S_1+\cdots+S_r,\quad S_i=\{a_i+j b_i:0\le j\le d_i\}.
$$
The arrow from tuple indices to integer labels is onto, but it need not be one-to-one. The expression $\prod_i(d_i+1)=|S|$ used in the proof is precisely properness (injectivity of that representation), not part of the sumset condition in Conjecture 3.3. The same identity appears in Lemma 4.2, though here we are interested in the integer bound. In particular the proof by processing each tuple cannot be costed from the cardinality bound alone.

This distinction persists with the literal positivity, divisor, cardinality, height, and small-rank requirements of the Strong conjecture, in a non-improving parameter regime. Let $p\ge11$ be prime, put $r=(p-5)/2$, and set
$$
U=2[0,r]+3[0,2]
  =[0,p+1]\setminus\{1,p\},\quad
S=3p+1+pU,\quad T=[1,3p].
$$
All intervals in this section denote integer intervals. The two even rows of $U$ together contain every even integer from $0$ through $2r+6=p+1$; the odd row contains precisely the odd integers from $3$ through $2r+3=p-2$. This proves the expression for $U$. The ordered jumps in $U$ are at most $2$, so the intervals $[pu+1,pu+3p]$, $u\in U$, cover $[1,p^2+4p]$. These intervals are exactly the pieces of $S-T$. Thus the $n$-divisor property holds at $n=p^2$, with positive differences only. For any fixed $\alpha>0$ and $\beta>1/2$, the cardinalities $p,3p$ and height $O(p^2)$ are within the source bounds for all large $p$.

Now choose $k=\lfloor(\log p)^2\rfloor<r$ for all large $p$. In that very same supplied sumset presentation, write
$$
2[0,r]=\underbrace{\{0,2\}+\cdots+\{0,2\}}_{k\text{ times}}+2[0,r-k].
$$
This has rank $k+2=n^{o(1)}$ after adding $3[0,2]$, but at least $2^k$ tuples, more than $n^C$ for any fixed $C$. Even replacing the presentation by an **exactly equal** proper progression is not always possible: $|S|=p$ is prime, so if a proper sum of progressions had image $S$, the product of the lengths would be $p$. All but one length would be one, and $S$ would itself be an arithmetic progression. Its first gap is $2p$ and its second gap is $p$, a contradiction. This is not a lower bound on other ways of handling that set. For example its short improper presentation need not have the cost of the deliberately redundant presentation. General proper-progression comparison theorems, such as [Tao–Vu](https://arxiv.org/abs/math/0701005), concern comparison or containment, not exact equality to these labelled sets.

The example tests the structural step of Lemma 5.3. It is not a counterexample at $(1/3,1/3)$, does not test the additional prefactored promise, and gives no way to improve a divisor cover.

## 3. Modular descriptions do not determine distinct integer labels

A separate question is whether one can simply work modulo the requested modulus and discard repeated **residues**, without knowing which coordinates produced the same actual integer. A fixed counterexample shows that even the complete product of the distinct differences can be ambiguous. Take $d=4$, $T=\{1\}$, and the two sets
$$
S=4+4[0,3]+6[0,4],\qquad
S'=4+8[0,3]+2[0,4].
$$
The reduced coordinate data are identical: offset $0$, step residues $(0,2)$, and bounds $(3,4)$. Both actual sets have 17 distinct integer labels. In the first, 10 labels are $0$ modulo $4$ and 7 are $2$; in the second these multiplicities are 9 and 8. For verification, after removing the translation and dividing by $2$, the two label sets are respectively $2[0,3]+3[0,4]=[0,18]\setminus\{1,17\}$ and $4[0,3]+[0,4]=[0,16]$. In particular neither the reduced coordinate box nor the total count 17 determines the multiset of residues of distinct integer labels. Every difference $s-1$ is positive and odd, yet
$$
\prod_{s\in S}(s-1)\equiv1\pmod4,\qquad
\prod_{s\in S'}(s-1)\equiv3\pmod4.
$$
Thus even a single full-row product in the ordered-label interface cannot be recovered from this reduced-only information. This is a statement about the projection of a supplied label set, not about the complexity of computing the product from full integer labels.

For the logical reading of §5 one can separate the conditions: an appropriate uniform choice of scales, efficient access to **distinct integer labels with stable indexing** (or another correct interface), and the efficient per-label factorization premise. Proper supplied lists are a sufficient way to avoid the particular duplication seen above but are not necessary for a possible different proof. Lemmas 5.3–5.4 also state $d\le n$ while Theorem 5.2 calls for $d\le N$; the latter still has $\log d=O(\log n)$, so this is a separate parameter-range alignment, not an explanation for lost label information.

[He–Sahai, arXiv:2608.06681v1](https://arxiv.org/abs/2608.06681) disprove the one-dimensional arithmetic-progression variant in a specified exponent region. That is not a disproof of the high-rank Strong Prefactored conjecture and does not settle either interface issue here. Conversely the counterexamples above concern misstated implications about stated inputs, not existence of smaller divisor covers.

## 4. Exact checks on supplied finite sets

These checks concern only abstract progression images, integer intervals, and the scale ratio on integral logarithm fixtures. There is no implementation of the source reduction.

~~~~python
from fractions import Fraction
from itertools import product
from math import gcd, prod

# Formal finite sets generated from given labels only.
def sums(steps, lengths, shift=0):
    return {shift + sum(a*b for a,b in zip(steps, u))
            for u in product(*(range(k+1) for k in lengths))}

fixture=0
for r in range(2,100):
    S=sums((2,3),(r,2))
    assert S == set(range(2*r+7))-{1,2*r+5}
    assert len(S)==2*r+5
    fixture+=1

cover=0
for p in (11,13,17,19,23,29,31,37,41,43,47):
    r=(p-5)//2
    U=sums((2,3),(r,2))
    S={3*p+1+p*u for u in U}
    T=set(range(1,3*p+1))
    D={s-t for s in S for t in T}
    assert min(D)==1 and max(D)==p*p+4*p
    assert len(D)==p*p+4*p
    assert len(S)==p and len(T)==3*p
    assert sorted(S)[1]-min(S)==2*p
    assert sorted(S)[2]-sorted(S)[1]==p
    cover+=1

d=4
v=(3,4)
A=sums((4,6),v,4)
B=sums((8,2),v,4)
assert (4%d,6%d)==(8%d,2%d)
assert len(A)==len(B)==17
assert all(gcd(s-1,d)==1 and s>1 for s in A|B)
assert (prod(s-1 for s in A)%d,prod(s-1 for s in B)%d)==(1,3)

# Gaps in an abstract scale system, tested on integral exponents
# of a common base so that the logarithm ratios are exact.
gaps=0
for ex in ((4,5,9,12),(3,12,48,192),(10,11,12,13,14)):
    for x,y in zip(ex,ex[1:]):
        ratios=[Fraction(y,r) for r in range(x+1,y+1)]
        assert max(ratios)==Fraction(y,x+1)
        gaps+=1

print(fixture,cover,1,gaps)
~~~~

Output: 98 distinct-label fixtures, 11 finite cover fixtures, 1 modular ambiguity, 10 scale-gap checks.

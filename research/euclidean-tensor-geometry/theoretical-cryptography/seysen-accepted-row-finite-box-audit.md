# Finite-box class laws and acceptance in Seysen's fixed-input analysis

## Source and cost model

M. Seysen, [*A Probabilistic Factorization Algorithm with Quadratic Forms of Negative Discriminant*](https://doi.org/10.1090/S0025-5718-1987-0878705-X), Math. Comp. 48 (1987), 757–780 ([full article scan](https://scispace.com/pdf/a-probabilistic-factorization-algorithm-with-quadratic-forms-4sxy4xmvw9.pdf)), states a conditional complete-factorization result for fixed $N$, with success probability at least $1/2$ at time $L(N)^{\sqrt{5/4}+o(1)}$, where $L(N)=\exp\sqrt{\log N\log\log N}$. This is the Main Theorem in §6 under the Extended Riemann Hypothesis. The coefficient $\sqrt{5/4}$, sometimes garbled in OCR, also follows by substituting $z=1/\sqrt5$ in the displayed exponent $\max(2z,5z/4+1/(4z))$. This is neither polynomial in the input bit length nor an average over integers. The class-group subargument takes the processed odd discriminant input described in §2, including its small-prime stipulation; the Main Theorem is stated for a natural number $N$.

Page 761 explicitly distinguishes bit operations from arithmetic operations on integers of $O(\log N)$ bits, treating the polynomial overhead as part of the $L^{o(1)}$ term. For such operands a fixed power of the input bit length indeed has logarithm $o(\sqrt{\log N\log\log N})$. This order-level convention is not a claim that arithmetic and bit charges are identical, nor does the source's average cost of class processing bound every random tape. The class processing assumption and the sparse linear-algebra charge in §6 are separate.

This note concerns only the **forward law of the accepted auxiliary rows** and its effect on the proof's probability quantifiers. The direct source starting points are Lemmas 4.5 and 8.2 and the passage to (8.5.1) in Proposition 8.5. The additions are a sharp two-sided finite box bound, a sharp conditional truncation bound with uniform specialization over the source's quoted size cap, and a precise separation between generating 2-torsion and having access to the required full-group average. No factoring procedure is developed, and no instance of the original algorithm is implemented.

## 1. Exact rectangular bounds for a supplied group map

Let $g_1,\ldots,g_m$ be given elements of a finite abelian group, $H_i=\langle g_1,\ldots,g_i\rangle$, $H_0=0$, and
$$
d_i=[H_i:H_{i-1}],\qquad H=H_m,\qquad h=|H|=\prod_i d_i.
$$
Let $A_i$ be independent uniform integers on arbitrary intervals of lengths $W_i\ge1$. For every $x\in H$,
$$
\prod_i\frac{\lfloor W_i/d_i\rfloor}{W_i}
\ \le\ \Pr\left(\sum_i A_i g_i=x\right)
\ \le\ \prod_i\frac{\lceil W_i/d_i\rceil}{W_i}. \tag{1}
$$
Proof: the image of $g_i$ has order $d_i$ in $H_i/H_{i-1}$. At a fixed target in $H_i$, the last coefficient $A_i$ must therefore lie in a single residue class modulo $d_i$. Conditional on any such last coefficient, the required target for the preceding coefficients belongs to $H_{i-1}$; apply the uniform induction bounds to that target. The interval can have only the stated two rounded counts of a specified residue. The empty prefix starts the induction. The bounds are exact extrema over maps having these index increments: in the direct product $\prod_i\mathbb Z/d_i\mathbb Z$, take $g_i$ to be the coordinate unit and select a minimum-count or maximum-count residue independently in each coordinate.

For a cube of width $W$, (1) implies the dimension-free two-sided bound
$$
\left|h\,\Pr\left(\sum_i A_i g_i=x\right)-1\right|\le\frac{h-1}{W}. \tag{2}
$$
For the upper bound, each normalized factor in (1) is at most $1+(d_i-1)/W$, and
$$
(1+(a-1)/W)(1+(b-1)/W)\le 1+(ab-1)/W
$$
for $W\ge1$. For the lower bound, if $W<h$ the desired inequality is immediate. Otherwise multiply the nonnegative lower bounds $1-(d_i-1)/W$ and use $\sum_i(d_i-1)\le h-1$. The coefficient $h-1$ in each direction is sharp on infinite choices of $W$: use one cyclic coordinate of order $h\ge2$, and respectively $W\equiv1$ or $W\equiv-1\pmod h$, choosing a high- or low-count residue. No shape assumption beyond an axis-aligned integer box is being made. Lemma 4.5 of the source contains the one-sided cube lower bound and the slicing idea; (1) keeps both exact rounded factors and yields the upper bound needed for a pointwise two-sided comparison.

### Consequence for a rare class gate and a mean charge

If $\mathsf D$ is this cube's class law, $U_H$ is uniform on $H$, and $\delta=(h-1)/W<1$, (2) is the likelihood-ratio bound $1-\delta\le d\mathsf D/dU_H\le1+\delta$. Thus **any** nonnegative class-observable function, including an acceptance probability or a conditional mean cost, retains the same multiplicative guarantee. There is no loss proportional to the inverse acceptance probability in this comparison.

For clarity, if iid trials have success probability $p>0$ and nonnegative cost $C$ of finite mean (which can be correlated with success on the same trial), then the total cost through the first success has expectation $\mathbb E C/p$. Summing $\mathbb E[C_i{\boldsymbol1}_{\{\text{all earlier trials fail}\}}]$ proves this immediately by independence from the earlier trials. Hence the ratio between the mean charges under the two class laws, when computed with the same class-specific success and mean-cost functions, lies between $(1-\delta)/(1+\delta)$ and its reciprocal. This is a comparison of **mean** auxiliary charges. Conditioning on a deadline is different: for any success event of probability at least $s>0$ and any total charge of mean $T$, its intersection with charge at most $2T/s$ has probability at least $s/2$ by Markov's inequality, without a timing-independence assumption. The latter gives no bound on every tape.

## 2. Conditional truncation at complete periods

Independently of the two-sided class comparison, consider a box with coordinate $i$ uniform on $[0,W_i-1]$. Let a positive integer period $P_i\le W_i$ be supplied in each coordinate, and write $W_i=q_iP_i+r_i$ with $0\le r_i<P_i$. The clipped box keeps $[0,q_iP_i-1]$ in each coordinate. An observation may depend on all the reduced residues $A_i\bmod P_i$ and independent randomness, and the accept/reject decision may depend on that observation. For every positive-probability such event $D$,
$$
\Pr(\text{all coordinates in the clipped box}\mid D)
\ \ge\ \prod_i \frac{q_i}{q_i+\boldsymbol1_{\{r_i>0\}}}. \tag{3}
$$
Indeed, after prescribing an exact residue $x_i\in[0,P_i-1]$, that fibre in the original interval has $q_i+\boldsymbol1_{\{x_i<r_i\}}$ representatives, of which $q_i$ lie in the clipped interval. The coordinates are independent conditional on their residues, and the conditional law within each fibre is unchanged by the independent observation randomness. This proves the product bound before averaging over the event $D$. The constant is attained for residue-visible events by conditioning every coordinate with $r_i>0$ on a residue in its extra block. If the decision can inspect unreduced representatives, (3) need not hold: with $W=5,P=4$, accepting just representative $4$ leaves no accepted mass in the clipped interval. In particular the claim is not about arbitrary elapsed-time transcripts.

For a fixed number $n$ of accepted iid rows, condition on the event that every selected row is in the clipped box. Each selected row's law is then exactly the law of a row formed with clipped proposals and the same acceptance rule. To see this it suffices to check one row: its distribution is the original proposal conditional on success (sum the geometric series over the first successful trial), and further conditioning on clipping equals first clipping the proposal and then conditioning on success. Independent rows give the product assertion. Thus the total variation distance of the joint accepted rows, or of any derived observable, is at most
$$
1-\left(\prod_i \frac{q_i}{q_i+\boldsymbol1_{\{r_i>0\}}}\right)^n
\ \le\ n\sum_{i:r_i>0}\frac1{q_i+1}. \tag{4}
$$
The identity that the law before and after conditioning differs in total variation by the probability of exclusion is applied here to the full law including the unreduced rows; for a derived observable use contraction. No inverse acceptance probability occurs, even for very rare accepted labels.

### Specialization to the bounds in Seysen's proof

In §8 let the source's small generator set have $m$ labels, its larger one $n$, and put $h_G=h_{-N}$. The cutoff in (8.5.1) is the largest multiple $N_0$ of $2h_G$ not exceeding $N$. Success of the row test depends only on the represented class and internal randomness; this is also the dependence used explicitly after (8.5.2). It therefore satisfies the period assumption with $W_i=N$ and $P_i=2h_G$. At large $N$ this period is at most $N$. Formula (4) bounds the clipping loss after all row acceptances by $2mnh_G/N$. For uniformity at the full parameter cap $c,l\le N^{1/4}$, use the actual number of prime-indexed labels, not just the real parameter bounds: $m,n\ll N^{1/4}/\log N$ by the Chebyshev upper bound on prime counts. With Theorem 2.2, $h_G\ll\sqrt N\log N$, one then obtains $O(1/\log N)$. The much smaller main-theorem choices also give $o(1)$. Merely inserting $m\le c$, $n\le l$ into a bound of this kind would not by itself give $o(1)$ at the full stated cap. This is an analytical truncation only; the computed or supplied value of $h_G$ is not assumed available, and the argument does not modify the row-generation procedure.

## 3. Which subgroup does the estimate cover?

Equation (2) approximates uniformity on $H$, the subgroup generated by the **actual proposal generators**. It says nothing about classes outside $H$. The proof of Lemma 8.2 expressly uses that its small base generates the whole class group $G$. If one retains only that this subgroup contains the ambiguous forms $G[2]$ (the generation referred to in 6.2.1) but keeps the success average over the whole group as in 6.2.2, the success-rate inference is not a formal consequence.

In fact, write $\rho=|H|/|G|$ and let $a:G\to[0,1]$ be a class-dependent acceptance weight, of exact full-group average $w_G$. The mean over $H$ can be as low as
$$
\max\{0,(w_G-1+\rho)/\rho\}. \tag{5}
$$
The bound follows by allowing the complement of $H$ to contribute at most $1-\rho$; it is attained by using that complement first and assigning any remaining required probability mass inside $H$. For a fixed toy, take $G=\mathbb Z/4\mathbb Z$, $H=\{0,2\}=G[2]$, and accept exactly classes $1,3$. The whole-group average is $1/2$ yet acceptance of every proposal supported on $H$ is zero. This is not an assertion about the existence of such a distribution for a specified arithmetic discriminant. It shows the correct alternatives for the probability proof: whole-group generation or genuine mean-success and cost bounds on the subgroup reached by the proposals. The application in the Main Theorem has a whole-group generation statement available conditionally in Theorem 3.3, so the distinction is not a counterexample to its main instantiation. Neither the finite-fibre result nor the toy removes any analytic ERH premise.

## 4. Fixed finite checks

The replay concerns supplied cyclic-product maps and explicit small residue fibres only.

~~~~python
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,prod

# Known maps into fixed cyclic groups; no integer is factored.
cases=0
for h in range(2,10):
    for g in product(range(h),repeat=2):
        if gcd(h,gcd(*g))!=1:
            continue
        d1=h//gcd(h,g[0])
        d=(d1,h//d1)
        for lengths in product(range(1,9),repeat=2):
            counts=Counter(sum(x*y for x,y in zip(g,u))%h
                           for u in product(*(range(B) for B in lengths)))
            lo=prod(B//e for B,e in zip(lengths,d))
            hi=prod((B+e-1)//e for B,e in zip(lengths,d))
            for c in range(h):
                assert lo<=counts[c]<=hi
                if lengths[0]==lengths[1]:
                    B=lengths[0]
                    assert abs(F(h*counts[c],B**2)-1)<=F(h-1,B)
                cases+=1

diagonal=0
for d in ((2,2),(2,3),(3,4),(2,5,3),(3,3,3)):
    for B in range(1,11):
        counts=Counter(tuple(x%i for x,i in zip(u,d))
                       for u in product(range(B),repeat=len(d)))
        values=[counts[g] for g in product(*(range(i) for i in d))]
        assert min(values)==prod(B//e for e in d)
        assert max(values)==prod((B+e-1)//e for e in d)
        diagonal+=1

fibres=sharp=0
for P in range(1,7):
    for B in range(P,3*P+1):
        q,r=divmod(B,P)
        C=[Counter(u%P for u in range(x)) for x in (B,q*P)]
        for u,v in product(range(P),repeat=2):
            den=C[0][u]*C[0][v]
            trunc=C[1][u]*C[1][v]
            bound=F(q,q+(r>0))**2
            assert F(trunc,den)>=bound
            if r and u<r and v<r:
                assert F(trunc,den)==bound
                sharp+=1
            fibres+=1

# Whole-space mean does not control a proper generated subgroup.
G=set(range(4))
H={0,2}
accept={1,3}
assert len(G&accept)==len(G)//2 and not(H&accept)
# Accepting on a nonperiodic unreduced representative invalidates clipping.
assert [x for x in range(5) if x==4] and not [x for x in range(4) if x==4]

print(cases,diagonal,fibres,sharp)
~~~~

Output: 109440 coset probability checks, 50 simultaneous rounded-extremum checks, 973 clipped residue fibres, and 210 attained worst fibres, plus the two negative controls.

# True prime reflections at a prime modulus independent of the target

Let $N$ be even, $L=\log N$, $I=[N/3,2N/3]$, $\mathcal P=I\cap\mathbb P$, $P=|\mathcal P|\sim N/(3L)$ and $\mathcal Y=\{N-p:p\in\mathcal P\}$. In this note use the **unweighted** count $G_*=\#\{(p,r)\in\mathcal P^2:p+r=N\}$, including the possible diagonal. Let $\mathcal D=[\lceil 2N/3\rceil,\lfloor4N/3\rfloor]\cap\mathbb Z$, $m=|\mathcal D|$ and $B=P^2/m\asymp P/L$.

## 1. A fourth moment at the level of integer products

**Proposition 35 (unconditional).** For $\mathcal Y$ as above one has
$$
 \#\{(u,v,x,y)\in\mathcal Y^4:uv=xy\}
   =2P^2-P+O\left(\frac{N^2(\log L)^{12}}{L^3}\right)
   =(2+o(1))P^2.                                                     \tag{1}
$$
The two diagonal matchings account for the first two terms. For $\mathcal P$ itself they are the whole answer by unique factorization.

**Proof.** Write $u=ga,x=gb$ with $(a,b)=1$, hence $v=hb,y=ha$. Outside the two diagonal matchings $a\ne b$ and $g\ne h$. Since $ga,gb,ha,hb$ all lie in $I$, each of the pairs $(a,b),(g,h)$ is comparable within a factor of two. One pair consists of numbers $\le 2\sqrt N$. Use this shorter pair as $c,d$ and the other pair as $j,k$, allowing both choices in the upper bound. Group $\min(c,d)$ in dyads $[U,2U)$. There are $O(U^2)$ possible ordered pairs.

For each, $N-cj$ and $N-dj$ are primes in $I$, with $j\ll N/U$. The same holds for $k$. We claim there are at most
$$
               \ll \frac{N}{U L^2}(\log L)^6
$$
choices for each of $j,k$. Indeed any common prime factor of $N$ and $cd$ would have to equal one of these primes, impossible since $c,d\le 2\sqrt N$. Outside $Ncd(c-d)$ the two affine forms have two distinct roots at each prime. Apply the elementary upper sieve of [Theorem 20, section 3](BothComposite.md#3-uniform-sieve-after-fixing-some-factors) up to $N^\epsilon$ for an absolute sufficiently small $\epsilon>0$, omitting the prime divisors of $Ncd(c-d)$. The interval length is $\gg\sqrt N$ if enlarged to $[1,2N/U]$, so the same rounding bound applies. Mertens gives the two log powers. The omitted roots for odd primes cost a factor
$$
        \prod_{\substack{p\mid Ncd(c-d)\\p>2}}(1-2/p)^{-1}
             \ll \prod_{p\mid Ncd(c-d)}(1-1/p)^{-2}
             \ll(\log L)^2 .
$$
The last bound follows by splitting at $L^2$ and using $\log |Ncd(c-d)|\ll L$. We have kept extra log-log factors in (1). Counting the two choices independently and summing over $O(L)$ dyads proves (1).

## 2. Canceling the diagonal of an auxiliary transform

For a prime $q\ge2N$ put $d_q=q-1$. Use all multiplicative characters modulo $q$ and write
$$
       A_\chi=\sum_{p\in\mathcal P}\chi(p),\qquad
       C_\chi=\sum_{y\in\mathcal Y}\chi(y).
$$
On the nonzero residues let $(R_t f)(x)=f(t-x)$ with $f(0)=0$. Conjugate by the unitary transform $Uf(\chi)=d_q^{-1/2}\sum_{x\ne0}\chi(x) f(x)$. Put
$$
 J_t=U R_t U^*,\qquad
 K=J_N-\frac1m\sum_{t\in\mathcal D}J_t .
$$
Each $R_t$ is a self-adjoint partial permutation, and $J_N A=C$. If the inner product is the ordinary complex Euclidean one, then
$$
           \frac1{d_q} A^* K A = G_* - B .                           \tag{2}
$$
For each $t$ the congruence $p+r\equiv t\bmod q$ here is equality by the ranges. Every ordered prime pair has precisely one sum in $\mathcal D$. This proves (2) without estimating any other target.

Writing the characters as zero at zero gives the matrix entries
$$
 (J_t)_{\chi,\psi}
   =\frac{(\chi\overline\psi)(t)}{d_q}
          \sum_{x\bmod q}\chi(x)\overline{\psi}(1-x).
$$
Consequently
$$
 K_{\chi,\chi}=0,\qquad
 |K_{\chi,\psi}|\le 2\sqrt q/d_q\quad(\chi\ne\psi),\qquad
 \|K\|_{2\to2}\le2 .                                                  \tag{3}
$$
For the entry bound, if one character is principal the finite sum has absolute value one. Otherwise multiply Gauss sums for $\chi,\bar\psi$ and group by the sum of the two arguments. At zero the contribution vanishes since $\chi\bar\psi$ is nonprincipal, and elsewhere one obtains the displayed Jacobi sum times the Gauss sum for $\chi\bar\psi$. Each of the three Gauss sums has modulus $\sqrt q$ by orthogonality, proving the claim. This calculation uses only $\chi\ne\psi$. In particular all characters with $\chi=\psi$ disappear exactly, including the principal-principal term.

## 3. Quantitative stability under deletion of characters

**Theorem 36 (unconditional).** There are constants $c_1,c_2>0$ such that the following holds for all large even $N$. If $G_*=0$, one can remove the principal character and **any** sets of further characters, chosen independently for the left and right copies of $A$, subject to the limits below. Write $A^{(1)},A^{(2)}$ for the resulting vectors (deleted entries set to zero). Then
$$
                  \frac1{d_q}\Re\big((A^{(1)})^* K A^{(2)}\big)
                            \le -B/2 .                              \tag{4}
$$

* For **every** prime $q>N^2$, up to $c_1 d_q/L^2$ entries may be removed in each copy.
* For **at least half** the primes $2N\le q\le 3N$, up to $c_2 d_q/L^3$ entries may be removed in each copy.
* For **every** prime $q>N^4$, the limit improves to $c_4 d_q/L^{4/3}$ entries per copy with an absolute $c_4>0$.

The limits may be taken to include the principal character. In either case, one can additionally delete any set of matrix entries meeting each row and column at most $c_3\sqrt q/L$ times, for a sufficiently small absolute $c_3>0$, and retain (4) by choosing the constants jointly. The diagonals in (3) and the deletion assertions do not invoke GRH. An odd/even projection modulo the target itself as in [Theorem 27](CompositeRatios.md) has a different geometry. The displacement here is nonzero modulo the auxiliary prime, and (2) subtracts the actual average over possible sums.

**Proof.** In this proof use the normalized norm $\|v\|_p=(d_q^{-1}\sum_\chi |v_\chi|^p)^{1/p}$ and corresponding normalized inner product $(v,u)_q$. Thus $\|A\|_2=\|C\|_2=\sqrt P$. Put $J_{\rm av}=m^{-1}\sum_{t\in\mathcal D}J_t$. We have
$$
                     \|J_{\rm av} A\|_2\ll P/\sqrt N .
$$
Indeed the physical function $m^{-1}\sum_t R_t{\bf1}_{\mathcal P}$ has sup norm at most $P/m$ and sum at most $P$. Use unitarity and the normalization of $A$.

In the first range of $q$, fourth moments of $A,C$ are integer multiplicative energies by character orthogonality because all products in question are below $q$. Hence
$$
                 \|A\|_4^4+\|C\|_4^4\ll D P^2,\qquad D=1.             \tag{5}
$$
In the second range the same bound holds with $D=L$ for the nonprincipal entries and at least half the primes. To see this, let $b(n)$ count the ordered factorizations $n=uv$ in either of the two sets. Its support lies below $N^2$ and its squared norm is $O(P^2)$ by (1). Apply the [multiplicative large sieve](https://kskedlaya.org/18.785/largesieve2.pdf) with $Q=3N$ to each sequence $b$. Every nonprincipal character at a prime modulus is primitive. Summing the two fourth powers over these characters at all $2N\le q\le3N$ costs $O(N^2 P^2)$. There are $\gg N/L$ such primes, so the claim follows by averaging the sum of the two moments.

For both ranges first remove the principal coordinate from both vectors, writing $A',C'$ for these restrictions. In the second range we do **not** use (5) for the principal coordinate. This leaves (2) unchanged. Indeed
$$
        (J_t A)_{\chi_0}=P-{\bf1}_{t\in\mathcal P}=P\quad(t\in\mathcal D),
                 \qquad (K A)_{\chi_0}=K_{\chi_0,\chi_0}=0.
$$
The only possible integer in $\mathcal D\cap I$ is $2N/3$, which when integral is even and larger than 2. The restricted fourth moments in (5) therefore suffice in both ranges.

Let $S$ be any set of further deleted indices, $|S|\le f d_q$. From (5) on the restricted entries,
$$
            \|{\bf1}_S A'\|_2+\|{\bf1}_S C'\|_2
                  \ll (fD)^{1/4}\sqrt P.
$$
For a deletion on just one side take the other side initially equal to the full $A$, and use $K A=C-J_{\rm av} A$. By Cauchy the change is bounded by
$$
                 O\left(P(fD)^{1/2}
                            +P(fD)^{1/4}/\sqrt L\right).              \tag{6}
$$
Returning the other side to $A'$ costs at most $2\|{\bf1}_S A'\|_2 P/\sqrt{d_q}$, absorbed in (6). The double-deletion correction is $O(P(fD)^{1/2})$ by (3). Thus for $f\le c/(D L^2)$ the total cost can be kept below $B/4$ with a sufficiently small fixed $c$. Finally, by (3) a matrix restricted to the stated number of entries per row and column has operator norm $O(c_3/L)$ by the row and column sum bound. Its effect is $O(c_3 P/L)$, proving (4).

## 4. Improving the deletion exponent by using the missing pair

Assume $G_*=0$. No $p\in\mathcal P$ divides any $y\in\mathcal Y$. Indeed $y\le2p$, equality being impossible since $y$ is odd, and $y=p$ would give a pair. The prime divisors of all elements of the two sets are therefore disjoint. For any nonnegative integers $j,k$ with $q>N^{j+k}$, orthogonality now gives
$$
  \frac1{d_q}\sum_\chi |A_\chi|^{2j}|C_\chi|^{2k}=
  \left(\frac1{d_q}\sum_\chi |A_\chi|^{2j}\right)
  \left(\frac1{d_q}\sum_\chi |C_\chi|^{2k}\right).
$$
The congruences are integer equalities and unique factorization separates the two kinds of products. This is a statement about **fixed moments in the indicated range**, not full statistical independence modulo $q$.

Take $j=k=2$. By (1), $\|AC\|_4\ll P$ and hence
$$
             |({\bf1}_S A,C)_q|\ll f^{3/4}P .
$$
Also $\|A\|_8^8\le4!P^4$ by the four-prime product count, so $\|{\bf1}_S A\|_2\ll f^{3/8}\sqrt P$ for any $|S|\le f d_q$. The one-sided cost (6) is now $O(P(f^{3/4}+f^{3/8}/\sqrt L))$, including the principal subtraction, and the double-deletion cost is $O(P f^{3/4})$. Taking $f\le c_4 L^{-4/3}$ proves the third assertion.

**Remaining gap.** The matrix estimates only localize the negative discrepancy that would be needed if $G_*=0$. They do not estimate the sign of its off-diagonal sum. In particular the fourth moments in (1) alone do not imply independence between $A$ and $J_N A$.

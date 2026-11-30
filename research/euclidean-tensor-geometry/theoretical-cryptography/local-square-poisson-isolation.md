# Poisson isolation for independently sampled prime square rows

Let \(N=pq\) be a product of distinct odd primes, with \(p+q\le3\sqrt N\), and let \(L\) be its bit length. Write \(A=\lceil2\sqrt N\rceil\), \(U=\lfloor3\sqrt N\rfloor\), and \(D_s=s^2-4N\). Exactly one integer in the window has square \(D_s\), namely \(s=p+q\). Put \(M=U-A\), the number of false integers.

Assume the critical-line zero statement for primitive real Dirichlet characters. From \(N\) alone, form the list of odd primes \(\ell\le B=L^6\) and give them positive weights proportional to
\[
                       (1-\ell/B)^2\log\ell .                     \tag{1}
\]
One can replace the logarithms by explicit positive rationals to absolute accuracy \(L^{-8}\). Independently sample \(k=O(L)\) rows from these weights. A row accepts \(s\) if \(D_s\) is square modulo its prime, including zero. Let \(X_N\) be the number of *false integers* accepted by all sampled rows, and put \(\lambda_N=M2^{-k}\). Uniformly along such inputs:

* If \(\lambda_N\) stays bounded, the total variation distance between the law of \(X_N\) and \(\operatorname{Poisson}(\lambda_N)\) tends to zero.
* If \(\lambda_N\to\infty\), then \(X_N/\lambda_N\to1\) in probability.

The same assertions hold for the prime-power test at each selected prime, including the corresponding rows of [the original local-square table](https://github.com/mxym/math/blob/7b62285603a3f20bca7e72161212894a645638a2/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-window-isolation.md). Replacing sampling with replacement by drawing distinct primes from the weighted list does not affect either limit. This gives the randomized row-count transition at \(\log_2 M+O(1)\), with no assumption on the distribution of the unknown primes beyond balance. It supplies no method to find the surviving integer and is not a statement about PSD in the full original table.

## 1. Uniform small collections of tests

Write \(D=d t^2>0\) with \(d\) squarefree. At an odd prime not dividing \(D\) the local character is the value of the primitive real Dirichlet character for the fundamental discriminant of \(\mathbb Q(\sqrt d)\); when \(d=1\), it is \(+1\). The primitive conductor in the nontrivial case is at most \(4d\). For any fixed number \(h\) of \(D_s\), primes dividing their product have (1)-mass \(O_h(L/B)\): the sum of their distinct \(\log\ell\) is at most the log of that product. This argument controls squared multipliers as well as prime divisors of \(d\).

Here is the analytic bound used for the other primes. Under the stated zero hypothesis, every primitive nonprincipal real character of conductor \(f\) satisfies
\[
 \sum_{n\le B}\Lambda(n)\chi(n)(1-n/B)^2
                         =O(\sqrt B\log(2f)).                    \tag{2}
\]
For clarity, apply Mellin inversion with kernel \(2/[z(z+1)(z+2)]\) to \(-L'/L(z,\chi)\) and move the line from 2 to \(1/4\). The crossed zeros have real part \(1/2\); there is no pole at 1, and neither trivial zeros nor kernel poles are crossed. The real part of the Hadamard logarithmic derivative at \(2+iT\) bounds the number of zeros with ordinates in \([T-1,T+1]\) by \(O(\log(2f(|T|+2)))\): under the hypothesis the completed real character has zero real logarithmic derivative at regular points of the critical line by its functional equation, so the real constant of the Hadamard partial fraction cancels on comparing with that line. At \(2+iT\), the log derivative of the uncompleted function is bounded by its absolutely convergent series and the completion contributes \(O(\log(2f(|T|+2)))\). Each nearby zero on the critical line adds a positive amount bounded below to the real part there. Thus the sum of the kernel magnitudes over the zeros is \(O(\log(2f))\). Comparing the Hadamard logarithmic derivative at \(1/4+iT\) and \(2+iT\), each term of the difference is bounded by a constant times \((1+|T-\Im\rho|^2)^{-1}\), and the gamma terms are harmless. This bounds the new vertical integral by \(O(B^{1/4}\log(2f))\). Horizontal segments tend to zero along heights at distance \(\gg1/\log(2f(|T|+2))\) from the nearest ordinates, using the same local zero count and the cubic decay of the kernel. This proves (2), the standard smoothed character estimate used in the line of work of [Bach](https://doi.org/10.1090/S0025-5718-1990-1023756-8) and [McGown–Treviño–Trudgian, Lemma 1](https://campus.lakeforest.edu/trevino/GrosswaldGRH.pdf).

The elementary Chebyshev estimate bounds the total \(\Lambda\)-weight of proper prime powers up to \(B\) by \(O(\sqrt B)\): sum \(\sum_{j\ge2}\vartheta(B^{1/j})\). The prime number theorem and partial summation give total prime weight \((1+o(1))B/3\) in (1). Consequently the normalized expectation of any such nonsquare product character is \(O_h(L/\sqrt B)\) when its product is bounded by \((5N)^h\). Replacing the logarithms by the indicated rationals modifies the normalized law by \(O(L^{-8})\) in total variation. These rational logarithms can be computed by range reduction to \([1,2]\) and the usual series in \((x-1)/(x+1)\), with \(O(\log L)\) terms and polynomial bit cost. The list, its weights, and each selected prime residue table are all defined by \(N\); no discriminant factorization enters their construction.

For an ordered \(h\)-tuple of distinct false integers \(s_i\), let \(r\) be the rank of their squareclasses in \(\mathbb Q^\times/\mathbb Q^{\times2}\) over \(\mathbb F_2\). On primes not dividing the product, the joint acceptance indicator is \(2^{-h}\prod_i(1+\chi_{D_{s_i}}(\ell))\). There are precisely \(2^{h-r}\) principal product terms. Thus one sampled row accepts the entire tuple with probability
\[
                      2^{-r}+O_h(L/\sqrt B),                      \tag{3}
\]
with rational weights as well. Prime-power rows give the same bound because for \(\ell\nmid D_{s_i}\), a square modulo an odd prime lifts to every power; the omitted zero-prime mass was already bounded. Since \(B=L^6\) and \(k=O(L)\), \(k\) independent rows accept the tuple with probability \(2^{-rk}(1+O_h(L^{-1}))\). Also the probability of any repeated prime is
\(O(k^2\log B/B)=o(1)\); conditioning on no repetition or drawing sequentially without replacement with the same weights changes the law by \(o(1)\).

For comparison, the \(h=1\) estimate at cutoff \(B=C_\varepsilon L^2\), with a sufficiently large fixed constant, gives a weighted rejection fraction at least \(1/2-\varepsilon\) for every nonsquare \(D\le5N\), without requiring it to be coprime to the list. This is stronger than mere existence of a rejecting prime but does not by itself prove any joint thinning law.

## 2. Arithmetic of the squareclass fibers

For fixed squarefree \(d>1\), each occurrence \(D_s=d t_s^2\) gives the totally positive algebraic integer
\[
                \alpha_s=(s+t_s\sqrt d)/2,\qquad
                N_{\mathbb Q(\sqrt d)/\mathbb Q}(\alpha_s)=N ;
\]
integrality also follows from \(X^2-sX+N\). With the positive real embedding chosen,
\[
                   1<\alpha_s/\sqrt N\le\kappa,
                   \qquad \kappa=(3+\sqrt5)/2.
\]
The left inequality is strict because \(N\) is nonsquare. In a fixed real quadratic field there are at most four integral ideals of norm \(pq\). This follows directly by factoring each rational prime ideal: splitting gives two possibilities, ramification one, and inertia none at exponent one. Two positive generators of the same such ideal differ by a totally positive norm-one unit. Any such unit \(v>1\) has integer trace \(v+1/v\ge3\), hence \(v\ge\kappa\). The half-window above has multiplicative length strictly less than \(\kappa\) between any pair of its members. There is at most one \(s\) per ideal, proving the cap of four.

As a sharper comparison only, outside \(d\in\{2,3,5,21\}\) the cap is two. Indeed a unit \(1<v\le\kappa^2\) would have trace in \(\{3,4,5,6,7\}\), and the squarefree parts of those squared traces minus four give exactly those four fields. In the other fields one may count both embeddings of every \(\alpha_s\) in the symmetric interval \([\sqrt N/\kappa,\kappa\sqrt N]\), still at most one per ideal. The example \(N=209\), \(d=5\), with \(s=29,31,34,41\), shows why a universal cap of two would be incorrect.

The following three estimates are unconditional.

1. **Large class for most integers.** For any fixed \(0<\eta<1/6\), all but \(o(M)\) false \(s\) have \(d_s\ge N^{1-3\eta}\). In fact \(D_s<N^{1-\eta}\) holds for \(O(N^{1/2-\eta}+1)\) values by the spacing of \(s^2\). For \(N^\eta<t_s\le N^{1/3}\), count the congruence \(s^2\equiv4N\bmod t_s^2\). At each odd prime dividing \(t_s\) there are at most two roots at any prime power, since \(p,q\asymp\sqrt N>N^{1/3}\); at 2 there are at most eight (divide by four after writing \(s=2v\) for the higher powers). The total count is bounded by
\[
 O\left(\sum_{N^\eta<t\le N^{1/3}}
                 2^{\omega(t)}(M/t^2+1)\right)
      \le M N^{-\eta+o(1)}+N^{1/3+o(1)} .
\]
If \(t_s>N^{1/3}\), then \(d_s\le5N^{1/3}\) and the cap of four supplies \(O(N^{1/3})\) more points. The same large-multiplier argument alone applies at \(\eta=1/6\).

2. **Rare equal classes.** The number of ordered pairs of different false \(s,z\) with \(d_s=d_z\) is \(O(N^{1/3+o(1)})\). Pairs involving a multiplier exceeding \(N^{1/6}\) have this bound by the preceding estimate and the cap of four. Otherwise write \(D_s=d t^2\), \(D_z=d w^2\). Then \(t\ne w\) and
\[
             (tz-ws)(tz+ws)=4N(t^2-w^2).
\]
For fixed \(t,w\) the divisor pairs of this nonzero integer determine \(s,z\); their number is \(N^{o(1)}\) by the divisor bound, uniformly here. There are at most \(N^{1/3}\) choices of the two multipliers. In particular, deleting every \(s\) with a nonunique squareclass deletes only \(o(M)\) points.

3. **Small common factors for most pairs.** For any fixed small \(\eta>0\), all but \(o(M^2)\) ordered pairs of distinct false \(s,z\) have \(\gcd(d_s,d_z)\le N^\eta\). Put \(G=N^\eta\). For primes \(\sqrt G<\ell\le M\), the number of window values with \(\ell\mid D_s\) is \(O(M/\ell)\) by the at-most-two residue roots; summing the squared counts gives \(O(M^2/\sqrt G)\). For \(\ell>M\) only \(O(1)\) primes of this size can divide any fixed \(D_s\), and each such prime divides the discriminants of \(O(1)\) values in the window. This accounts for \(O(M)\) ordered distinct pairs. If the common squarefree product exceeds \(G\) without a prime exceeding \(\sqrt G\), it has a squarefree divisor \(m\in(\sqrt G,G]\). The congruence modulo \(m\) has at most \(2^{\omega(m)}\) roots, by CRT. Summing squared fiber counts over these \(m\) gives \(O(M^2\sum_{m>\sqrt G}4^{\omega(m)}/m^2)=o(M^2)\). The elementary bounds \(a^{\omega(m)}\ll_{\epsilon,a}m^\epsilon\) and \(\tau(m)\ll_\epsilon m^\epsilon\) suffice in all three parts.

## 3. Rank-defective tuples cannot contribute at the critical scale

Fix \(h\) and take \(0<\eta<1/(100h)\). Call a basis of \(r\) candidates good if all its classes are globally unique, all \(d_i\ge N^{1-3\eta}\), and the pairwise gcds are at most \(N^\eta\). Sections 2.1–2.3 show that all but \(o(M^r)\) ordered choices are good, for each fixed \(r\). The squarefree part of a product of \(j\ge2\) of the basis classes is at least
\[
 \frac{\prod_i d_i}{\prod_{i<i'}\gcd(d_i,d_{i'})^2}
                     \ge N^{j(1-(j+2)\eta)}>5N,
\]
where the products in this display concern the \(j\) chosen members. The first inequality follows prime by prime by subtracting all pairwise coincidences, which can only over-subtract the repeated powers. So that product cannot be the class of any candidate in the window. Products with one basis member cannot produce a different candidate by class uniqueness. The empty product is principal, not a false candidate.

An ordered \(h\)-tuple of distinct false candidates having rank \(r<h\) must therefore have a bad basis. There are \(o(M^r)\) choices of a bad basis, finitely many choices of its positions, and at most \(4\cdot2^r\) choices for each further candidate in its span by the cap of four. Hence the number of rank-\(r\) tuples is \(o(M^r)\), not just \(O(M^r)\). This last little-oh is essential at criticality.

Using (3), the full-rank tuples contribute \(\lambda_N^h(1+o(1))\) to the \(h\)-th falling factorial moment. Every deficient rank contributes only \(o(M^r)2^{-rk}=o(1)\) when \(\lambda_N\) remains bounded. Along any subsequence on which \(\lambda_N\to\lambda\), these moments converge to the Poisson factorial moments \(\lambda^h\), so the method of factorial moments gives convergence to \(\operatorname{Poisson}(\lambda)\). On the nonnegative integers this is also convergence in total variation, by convergence on finite sets and a uniform first-moment tail bound. Subsequence compactness proves the formulation with moving bounded \(\lambda_N\).

For diverging \(\lambda_N\), (3) for singles and pairs gives
\[
              E X_N=\lambda_N(1+O(L^{-1})),\qquad
              \operatorname{Var}X_N
                         =O(\lambda_N)+O(\lambda_N^2/L).
\]
Here the \(O(\lambda_N)\) term includes equal-class pairs, bounded even by the elementary cap. Chebyshev proves the other regime.

## 4. Prior work and checks

The basic local square sieve and the multiple-choice formulation are in [Hittmeir, §5, in particular (5.1)](https://arxiv.org/pdf/2205.10074v2). That estimate there is heuristic for its specified panel, while this note proves a limiting distribution for a specified randomized panel and does not claim to prove (5.1) for deterministic rows. The rational prime sampling here is different from fixed very large prime-power panels. [Pomerance and Shparlinski, §1.1 and Theorem 1](https://math.dartmouth.edu/~carlp/PDF/pseudonew2.pdf) treat pseudosquare size and distribution, including Soundararajan's pigeonhole argument for repeated Legendre signatures; those size estimates alone do not give the present rank count for \(s^2-4N\). The new parts here are the uniform small-fiber and collision analysis of this family and the resulting joint thinning law. The critical-line analytic hypothesis has been stated explicitly; no Hecke character hypothesis for the real quadratic fields used in Section 2 is needed. Neither the use of small prime rows nor their Poisson law is a general factorization algorithm.

The exact finite checker below verifies the collision identity, multiplicity bounds and the sharp example on 330 small balanced windows (30,310 squareclass groups; 1,626 nontrivial collision pairs counted unordered), as well as the joint-sign rank numerology on all 127 nonempty subsets of the seven nonzero vectors in \(\mathbb F_2^3\). It does not replace the asymptotic proof or test any actual cryptographic quantities.

```python
from collections import Counter, defaultdict
from itertools import combinations, product
from math import isqrt

def prime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))

def square_class(n):
    d=1
    a=2
    while a*a<=n:
        parity=0
        while n%a==0:
            n//=a
            parity^=1
        if parity: d*=a
        a+=1
    return d*n

multiplicities=Counter()
collision_products=0
windows=0
sharp=None
for p,q in combinations([p for p in range(3,180,2) if prime(p)],2):
    if q>2*p: continue
    N=p*q
    A,U=isqrt(4*N-1)+1,isqrt(9*N)
    groups=defaultdict(list)
    for s in range(A,U+1):
        D=s*s-4*N
        d=square_class(D)
        t=isqrt(D//d)
        assert d*t*t==D
        groups[d].append((s,t))
    assert groups[1][0][0]==p+q and len(groups[1])==1
    for d,cs in groups.items():
        assert len(cs)<=4
        if d not in (2,3,5,21): assert len(cs)<=2
        if N==209 and d==5: sharp=cs
        multiplicities[len(cs)]+=1
        for (s,t),(z,w) in combinations(cs,2):
            assert t!=w
            a,b=t*z-w*s,t*z+w*s
            assert a*b==4*N*(t*t-w*w)
            assert (b-a)//(2*w)==s and (b+a)//(2*t)==z
            collision_products+=1
    windows+=1
assert sharp==[(29,1),(31,5),(34,8),(41,13)]
print(windows,sorted(multiplicities.items()),collision_products,sharp)

# All nonzero classes represented by masks in F_2^3; test the exact
# principal-subset count and sign-character expansion for every subset.
rank_cases=0
for h in range(1,8):
    for classes in combinations(range(1,8),h):
        span={0}
        for v in classes: span|={w^v for w in span}
        principal=0
        for use in product((0,1),repeat=h):
            z=0
            for v,chosen in zip(classes,use):
                if chosen: z^=v
            principal+=z==0
        all_plus=sum(all(((v&a).bit_count()%2==0) for v in classes) for a in range(8))
        assert principal*len(span)==(1<<h)
        assert all_plus*len(span)==8
        rank_cases+=1
print("joint-sign rank fixtures:",rank_cases)
```

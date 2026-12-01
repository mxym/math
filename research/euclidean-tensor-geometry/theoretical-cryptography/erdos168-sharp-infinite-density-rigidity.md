# The sharp lower and logarithmic densities for avoiding \(\{n,2n,3n\}\)

Research note, 1 December 2026. Author checked.

Let \(A\subseteq\mathbb N\) contain no triple \(\{n,2n,3n\}\). Then its upper logarithmic density is at most \(3/4\), and its lower natural density is at most \(3/4\). These bounds are attained by
\[
                         A_0=\{n:v_3(n)\text{ is even}\}.
\]
There is also rigidity: if the lower natural density of \(A\) is \(3/4\), then \(A\triangle A_0\) has natural density zero. More uniformly, for every \(\epsilon>0\) there is \(\delta>0\) such that a lower natural density of at least \(3/4-\delta\) implies \(\overline d(A\triangle A_0)<\epsilon\).

In contrast, the maximum upper natural density of a single infinite avoiding set equals the finite extremal limit in [Erdős #168](https://www.erdosproblems.com/168), and this limit is strictly larger than \(3/4\). The two density questions are therefore different, even with identical forbidden triples. We do not evaluate the classical finite extremal limit or decide its irrationality.

[Graham–Spencer–Witsenhausen (1977), Theorem 2](https://mathweb.ucsd.edu/~ronspubs/77_05_extremal_density.pdf) gives the finite extremal density through the smooth components. [Chung–Erdős–Graham (2002), §§3–4](https://mathweb.ucsd.edu/~ronspubs/02_04_linear_forms.pdf) develops the finite integer problem and the different continuous covering problem. See [Chapman (2021), Theorem 2.3.2](https://pure.manchester.ac.uk/ws/portalfiles/portal/205622481/FULL_TEXT.PDF#page=42) for the same older extremal constant stated as a sharp lower natural density bound for the *complementary* hitting sets, or equivalently an upper natural density bound for avoiding sets. In the other direction, the argument here gives an upper logarithmic density bound for avoidance and determines and characterizes the largest attainable lower natural density. The factorization into smooth components is classical; the harmonic weights and the use of translated component profiles below distinguish the density notions.

## 1. A class of patterns and a weighted certificate

Let \(M>1\) be an integer and let \(E\) be a finite nonempty set of positive integers, each coprime to \(M\). Suppose
\[
                            M\ge\sum_{a\in E}a.             \tag{1}
\]
A set will be called avoiding if it contains no full dilate of \(E\cup\{M\}\); that is, no \(\{an:a\in E\}\cup\{Mn\}\) for \(n\ge1\). Let \(\nu_M(t)=\max\{j:M^j\mid t\}\), even when \(M\) is composite, and put \(A_0=\{t:\nu_M(t)\text{ even}\}\). The set \(A_0\) is avoiding, since multiplication by \(a\in E\) leaves \(\nu_M\) unchanged and multiplication by \(M\) increases it by 1. It has natural density \(M/(M+1)\), from the geometric densities \((1-1/M)M^{-j}\) of the \(\nu_M=j\) layers and the bound \(M^{-K}\) on the density of the tail \(\nu_M\ge K\).

Every avoiding set has upper logarithmic density at most \(M/(M+1)\). Moreover the same rigidity and qualitative uniform stability as above hold with that bound and \(A_0\), provided either (1) is strict, or equality holds and
\[
        a\in E\ \Longrightarrow\ d/a\in E,\qquad d=\max E. \tag{2}
\]
In particular \((M,E)=(3,\{1,2\})\) satisfies (2).

Let \(Q\) be the product of the primes dividing \(M\prod_{a\in E}a\), and let \(\mathcal S\) be the semigroup of all positive integers with prime factors dividing \(Q\), including \(1\). Write each integer uniquely as \(rs\) with \((r,Q)=1\) and \(s\in\mathcal S\). A dilate of the pattern stays in one such component \(r\mathcal S\). For each fixed \(r\), let \(B_r\subseteq\mathcal S\) describe the accepted smooth multipliers, and write \(B_0=\{s\in\mathcal S:\nu_M(s)\text{ even}\}\) for the canonical component. Define
\[
 W(B)=\sum_{s\in B}\frac1s,\qquad
 V=\sum_{s\in\mathcal S}\frac1s
    =\prod_{p\mid Q}(1-p^{-1})^{-1}.
\]
Multiplication by \(M\) bijects \(B_0\) with the odd-\(\nu_M\) layers of \(\mathcal S\), so \(W(B_0)=MV/(M+1)\). Also \(\sum_{s\in\mathcal S}(\log s)/s<\infty\) by the same geometric sums.

For any avoiding \(B\subseteq\mathcal S\), let \(\chi=\mathbf1_{\mathcal S\setminus B}\) and
\(c(s)=\chi(Ms)+\sum_{a\in E}\chi(as)\ge1\). For each even-\(\nu_M\) anchor \(s\), assign weight \(\lambda(s)=1/(Ms)\). The anchored constraints then give the exact identity
\[
\begin{split}
 W(B_0)-W(B)={}&
        \sum_{\substack{s\in\mathcal S\\ \nu_M(s)\ {\rm even}}}
                        \lambda(s)\bigl(c(s)-1\bigr)\\
 &+\sum_{\substack{t\in\mathcal S\\ \nu_M(t)\ {\rm even}}}
        \left(1-\frac1M\sum_{\substack{a\in E\\a\mid t}}a\right)
                                \frac{\chi(t)}t.            \tag{3}
\end{split}
\]
Indeed \(\sum\lambda(s)=W(B_0)/M=V-W(B_0)\). An odd-\(\nu_M\) vertex \(t\) appears only from the multiplier \(M\), with coefficient \(1/t\). An even-\(\nu_M\) vertex arises from the multiplier \(a\) exactly when \(a\mid t\), with coefficient \(a/(Mt)\). All sums converge absolutely. Both terms on the right are nonnegative by (1), giving the desired weighted bound.

If (1) is strict, equality in (3) disallows every even-\(\nu_M\) selected cover vertex \(t\) with \(\chi(t)=1\). The even anchors must then all be covered by the multiplier \(M\), forcing precisely the canonical cover \(\mathcal S\setminus B_0\). Suppose instead there is equality in (1) and (2) holds. If an even-\(\nu_M\) vertex \(t\) is selected into an optimal cover, the second sum in (3) forces every \(a\in E\) to divide \(t\). Each even anchor \(t/a\) already has its unique selected vertex \(t\), by the first sum, so every \(Mt/a\) is absent from the cover. In the odd anchor \(Mt/d\), all the choices \(aMt/d=Mt/(d/a)\) are absent by (2). The covering constraint for this anchor then forces the even-\(\nu_M\) vertex \(M^2t/d\) into the cover. Iterating would force \(d^j\mid t\) for all \(j\), since \((M,d)=1\), which is impossible; here \(d>1\), as \(d=1\) in the equality case would require \(M=1\). Thus no even-\(\nu_M\) vertex is selected, and the same canonical cover is forced. In both cases of the rigidity statement, \(B_0\) is the unique maximizer of \(W(B)\).

Now
\[
 \sum_{\substack{n\le X\\ n\in A}}\frac1n
  =\sum_{\substack{r\le X\\(r,Q)=1}}\frac1r
            \sum_{\substack{s\le X/r\\s\in B_r}}\frac1s
  \le W(B_0)\sum_{\substack{r\le X\\(r,Q)=1}}\frac1r
  =\frac{M}{M+1}\log X+O_{E,M}(1).
\]
The last step uses the harmonic sum in the fixed reduced residue classes modulo \(Q\). This proves the upper logarithmic bound, taken with \(\limsup\) after division by \(\log X\). Partial summation shows that the lower natural density cannot exceed the upper logarithmic density: an eventual lower bound for \(|A\cap[1,X]|/X\) gives the same asymptotic lower bound for the normalized harmonic sum. The canonical set attains both maxima.

## 2. From uniqueness of the weighted optimizer to natural-density rigidity

Assume either of the conditions ensuring uniqueness in §1. For each fixed \(s\in\mathcal S\) there is \(c_s>0\) such that every avoiding \(B\subseteq\mathcal S\) satisfies
\[
 W(B_0)-W(B)\ge c_s
          |\mathbf1_B(s)-\mathbf1_{B_0}(s)|.                \tag{4}
\]
The space of all avoiding subfamilies of \(\mathcal S\) is closed in the compact binary product space, since each forbidden pattern uses finitely many coordinates. The weight \(W\) is continuous by summability, and the closed subset with the wrong bit at \(s\), if nonempty, excludes the unique maximizer. Its maximum therefore has a positive gap, proving (4).

Here is a proof of the stronger uniform stability statement, which includes rigidity. Suppose it fails for some \(\epsilon>0\). Choose avoiding sets \(A_j\) with lower natural density at least \(M/(M+1)-1/j\), but \(\overline d(A_j\triangle A_0)\ge\epsilon\). (For rigidity of a single set, the sequence may be constant.) There is a threshold \(T_j\) for which the normalized counting difference of \(A_j\) and \(A_0\) is at least \(-3/j\) for all \(X\ge T_j\), by the definition of lower density and existence of \(d(A_0)\). Choose \(X_j\ge e^j T_j\) with \(X_j\to\infty\) and \(|(A_j\triangle A_0)\cap[1,X_j]|/X_j\ge\epsilon/2\). Put \(v_j=\log X_j\).

For \(s\in\mathcal S\) and \(v\in\mathbb R\), define the normalized cumulative component profile
\[
 g_{s,j}(v)=e^{-v}\sum_{\substack{r\le e^v\\(r,Q)=1}}
              \bigl(\mathbf1_{A_j}(rs)-\mathbf1_{B_0}(s)\bigr).
\]
Its terms have one fixed sign for each \(s\), and \(|g_{s,j}|\le1\). Writing
\[
 D_j(v)=e^{-v}\bigl(|A_j\cap[1,e^v]|-|A_0\cap[1,e^v]|\bigr),
 \qquad
 U_j(v)=e^{-v}|(A_j\triangle A_0)\cap[1,e^v]|,
\]
the unique factorization above gives the exact formulas
\[
 D_j(v)=\sum_{s\in\mathcal S}\frac{g_{s,j}(v-\log s)}s,
 \qquad
 U_j(v)=\sum_{s\in\mathcal S}\frac{|g_{s,j}(v-\log s)|}s.
                                                               \tag{5}
\]
And by summing (4) over cores, for every \(s\in\mathcal S\),
\[
                  -\sum_{t\in\mathcal S}\frac{g_{t,j}(v)}t
                                \ge c_s |g_{s,j}(v)|.      \tag{6}
\]
The absolute value moves outside the sum over cores because the coordinate has fixed sign.

The profiles translated by \(v_j\) have locally uniform continuous limits along a common subsequence, one limit \(g_s(v)\) for each \(s\). To justify this without assuming the original functions continuous, for \(u\le v\) their change is bounded by
\[
 |g_{s,j}(v_j+v)-g_{s,j}(v_j+u)|
         \le 2(v-u)+e^{-v_j-v}.
\]
This follows by bounding the change in the normalization factor and counting the at most \(e^{v_j+v}-e^{v_j+u}+1\) newly included integers. First take a diagonal subsequence over all \(s\) and rational \(v\); the displayed bound gives a Lipschitz extension and, by a finite mesh on any compact interval, locally uniform convergence for each \(s\).

Define continuous functions
\[
 H(v)=\sum_{s\in\mathcal S}\frac{g_s(v-\log s)}s,\qquad
 U(v)=\sum_{s\in\mathcal S}\frac{|g_s(v-\log s)|}s,\qquad
 \Delta(v)=-\sum_{s\in\mathcal S}\frac{g_s(v)}s .
\]
All limits and sums commute by the uniform reciprocal tail. From (5) and the choice \(X_j\ge e^jT_j\) one has \(H(v)\ge0\) for each fixed real \(v\), and \(U(0)\ge\epsilon/2\). From (6) one has \(\Delta(v)\ge c_s|g_s(v)|\) for every fixed \(s\), in particular \(\Delta\ge0\).

The following bounded function relates the unshifted and shifted profiles:
\[
                   C(v)=\sum_{s\in\mathcal S}\frac1s
                              \int_{v-\log s}^{v}g_s(u)\,du.
\]
The series is uniformly bounded by \(\sum(\log s)/s\); its termwise derivative is uniformly summable by \(2\sum1/s\). Thus
\[
                 C'(v)=\sum_s\frac{g_s(v)-g_s(v-\log s)}s
                       =-\Delta(v)-H(v)\le0.
\]
A bounded nonincreasing \(C\) implies that \(\Delta\) is integrable on \(\mathbb R\). Hence each fixed \(g_s\) is integrable on \(\mathbb R\) by (6) in the limit. The integral in each term of \(C(v)\) therefore tends to zero at both extremes \(v\to\pm\infty\), and domination by \((\log s)/s\) shows \(C(v)\to0\) at both extremes. Monotonicity now forces \(C\equiv0\), hence \(\Delta\equiv0\) and all \(g_s\equiv0\). This contradicts \(U(0)\ge\epsilon/2\).

This proves the uniform statement. Applying it to a fixed \(A\) with extremal lower natural density and taking \(\epsilon\) arbitrarily small gives \(d(A\triangle A_0)=0\), hence \(d(A)=M/(M+1)\) as well. The lower natural density hypothesis is important. For example, delete from \(A_0\) all its elements in \((X_j,2X_j]\) with \(X_j=2^{2^j}\). This preserves the full logarithmic density: each interval contributes \(O(1)\) to the harmonic deletions and at most \(O(\log\log X)\) intervals start before \(X\). But the symmetric difference has positive upper natural density by counting the deletions in \((X_j,2X_j]\).

## 3. Separation from the finite extremal limit for \(\{1,2,3\}\)

For this specialization, every component \(r\mathcal S\) with \((r,6)=1\) and \(N/8<r\le N/6\) has exactly the five elements \(r,2r,3r,4r,6r\) in \([1,N]\). On it the canonical set contains \(r,2r,4r\). The alternative set \(r,3r,4r,6r\) is avoiding: the only complete triples in that finite component have anchors \(r\) and \(2r\), both hit by the now-omitted \(2r\). Replace the canonical component on all such cores, leaving the other components untouched. The four-element optimum in this component was also used by [Veselinov (2026), Proposition 6.2](https://arxiv.org/pdf/2604.15515#page=12) to rule out a nested family of finite smooth optima. The gain is \(N/72+O(1)\), because the density of reduced residues modulo \(6\) is \(1/3\). Thus
\[
       \liminf_{N\to\infty}\frac{F(N)}N
                         \ge \frac34+\frac1{72}>\frac34 .
\]
This explicit small component switch is just a certificate of separation, not an improvement on the much stronger known finite numerical lower bounds.

Finally, write \(\alpha=\lim F(N)/N\), which exists by Graham–Spencer–Witsenhausen. Any infinite avoiding set has upper natural density at most \(\alpha\), by restriction to \([1,N]\). Conversely choose \(N_j\to\infty\) with \(3N_{j-1}/N_j\to0\), and retain only the elements above \(3N_{j-1}\) of a maximizing set in \([1,N_j]\) for each \(j\). Their union is still avoiding, since a triple whose smallest member belongs to an earlier block is entirely at most three times that block's upper endpoint and cannot meet the later blocks. Along \(N_j\) the union has density tending to \(\alpha\). Thus the maximum upper natural density equals the finite limit, whereas the maximum lower natural, ordinary natural, and upper logarithmic densities all equal \(3/4\).

As a finite check on the weighted certificate (3), all changes to the canonical pattern on the first at most 11 smooth multipliers up to 40 were examined for \((M,E)=(3,\{1,2\}),(4,\{1,3\}),(7,\{1,3\}),(7,\{1,2,4\})\), keeping the rest canonical. Of the \(2{,}180\) valid covers across these tests, exact rational arithmetic gave equality only for the canonical cover in each case. No finite test is needed for the proof.

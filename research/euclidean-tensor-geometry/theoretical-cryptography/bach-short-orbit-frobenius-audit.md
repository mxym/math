# The first non-birthday term in Bach's fixed-window quadratic-orbit count

Eric Bach's [*Toward a theory of Pollard's rho method*](https://doi.org/10.1016/0890-5401(91)90001-I), Information and Computation 90 (1991), 139–155, Theorem 1, gives the leading fixed-window collision term over a prime field, with a possible \(p^{-3/2}\) error. See [the original article, §§5 and 7](https://paperzz.com/doc/7104874/toward-a-theory-of-pollard-s-rho-method-fo=x--fi-=x2---y-...). Its two random variables are the starting point and an additive constant held fixed throughout the orbit. This note examines only that finite-field point-count question. It does not analyze a cycle-detection procedure, composite inputs, divisors found, or running time.

The fourth observed point still admits an elementary \(O(p^{-2})\) discrepancy from a uniform random map. At the fifth point, the \(p^{-3/2}\) scale is necessary on a set of primes of positive lower Dirichlet density. For every fixed window of at least five points the weaker proposed \(O(p^{-2})\) discrepancy fails, and over extension towers the sharp square-root coefficient is the sum of the genera of known dynamical curves.

## 1. Models and an exact first-repeat decomposition

Let \(Q\) be an odd prime power and choose \((x,c)\) uniformly from \(\mathbb F_Q^2\). Define \(X_0=x\) and \(X_{j+1}=X_j^2+c\). Write \(P_k(Q)\) for the probability that \(X_0,\ldots,X_{k-1}\) are not all distinct. For a uniform random function on a \(Q\)-element set, the corresponding probability is
\[
 B_k(Q)=1-\prod_{j=1}^{k-1}(1-j/Q).
\tag{1}
\]
Indeed, until a repeated state occurs, the next function value is at a previously unqueried argument and is uniform independently of the values already revealed. This also gives the first-collision probability for independent uniform observations. Put \(D_k=P_k-B_k\). The discussion below always fixes \(k\) before varying the field.

Write \(U_{i,d}\), for \(i\ge0,d\ge1\), for the locally closed set of pairs having exact preperiod \(i\) and exact period \(d\). Equivalently \(X_{i+d}=X_i\) and \(X_0,\dots,X_{i+d-1}\) are pairwise distinct: an earlier entry or shorter period would force a repetition earlier, and conversely exact preperiod and period force the first repeat at time \(i+d\). Thus, over every field,
\[
 Q^2 P_k(Q)=\sum_{i+d<k}\#U_{i,d}(\mathbb F_Q).
\tag{2}
\]
The sets on the right are disjoint, unlike the closed plane curves given by individual return equations.

In characteristic zero these are nonempty open subsets of geometrically irreducible curves: for \(i=0\) use [Gao–Ou, Theorems 1.1–1.2](https://arxiv.org/pdf/1304.4751), and for \(i>0\) use the \(d_{\rm map}=2\) case of [Gao, Theorem 1.2](https://www.impan.pl/shop/en/publication/transaction/download/product/91299). The symbol \(d_{\rm map}\) here is polynomial degree; \(d\) in (2) is period. The curves are defined over \(\mathbb Q\), since the exact conditions are polynomial equalities and inequalities over \(\mathbb Q\). Let \(C_{i,d}\) be their smooth projective models and \(g_{i,d}\) their genera. The boundary of each open curve is finite. For fixed \(k\), after inverting finitely many rational primes the projective models are smooth and geometrically connected and their open subsets identify with the exact-condition loci in (2); the boundary has a uniformly bounded number of geometric points. This spreading-out assertion can be seen by spreading the generic-fibre open embeddings and their inverses over a localization of \(\mathbb Z\), then shrinking the base until the closed complements are finite. Any nilpotents in the defining equations do not change point sets. Equivalently one can start on the reduced generic fibres and clear denominators in the polynomial conditions on finitely many charts.

Put \(G_k=\sum_{i+d<k} g_{i,d}\). For a good prime \(p\) and \(Q=p^m\), let \(T_{p,m}\) be the sum of the traces of the \(m\)-th powers of Frobenius on the Tate modules of the Jacobians of these curves, with an auxiliary prime different from \(p\). The curve point-count formula and the finite boundary give
\[
 Q^2 P_k(Q)=\binom{k}{2}(Q+1)-T_{p,m}-\sum_{i+d<k}\#(C_{i,d}\setminus U_{i,d})(\mathbb F_Q).
\]
In particular
\[
 Q^2 D_k(Q)=-T_{p,m}+O_k(1),\qquad |T_{p,m}|\le 2G_k\sqrt Q .
\tag{3}
\]
There is no uniform-in-\(k\) claim. The main term \(P_k(Q)=\binom{k}{2}/Q+O_k(Q^{-3/2})\) follows in both directions, and (3) identifies the only possible error beyond the bounded boundary correction to the counts.

A different convention about including zero in the two sampled coordinates does not affect (3) at its indicated precision. More generally, removing any bounded number of horizontal or vertical lines from the sampling plane changes the probability by \(O_k(Q^{-2})\). On each line \(c=c_0\), a polynomial \(X_j-X_i\) for \(j>i\) has degree \(2^j\) in \(x\) and is nonzero. On each line \(x=x_0\), the \(X_j\) for \(j\ge1\) are monic in \(c\) of strictly increasing degrees \(2^{j-1}\), and \(X_0\) is constant. Thus the removed collision mass comprises \(O_k(1)\) pairs per line, and the total collision count is \(O_k(Q)\) while the denominator changes by \(O(Q)\). The exact formulas below use the full plane.

## 2. Exact counts through the fourth point

Set \(y=X_1\). The map \((x,c)\mapsto(x,y)\) is a bijection. Set \(s=x+y,\ t=y-x\), also bijective in odd characteristic. With \(z=X_2\), \(w=X_3\), the successive differences are
\[
 y-x=t,\qquad z-y=ts,\qquad w-z=ts(z+y),\qquad z+y=s+(1+s)t.
\]
So \(Q^2P_2(Q)=Q\), and the first three points are distinct exactly when \(t\ne0\) and \(s\notin\{0,-1\}\). In particular \(Q^2P_3(Q)=3Q-2\), agreeing exactly with \(B_3\). On the surviving histories the conditions \(w=z,y,x\), respectively, give
\[
 t=-s/(s+1),\qquad t=-1,\qquad t=-1-1/(s(s+1)).
\]
The first two are nonzero and pairwise distinct; the third is also different from both, and equals zero exactly when \(s^2+s+1=0\). With \(r_Q=\#\{s\in\mathbb F_Q:s^2+s+1=0\}\), this proves
\[
 Q^2P_4(Q)=6Q-8-r_Q,\qquad D_4(Q)=\frac{3-r_Q}{Q^2}-\frac6{Q^3}.
\tag{4}
\]
For characteristic \(3\) the root count is \(1\); otherwise it is \(2\) if \(Q\equiv1\bmod3\) and \(0\) if \(Q\equiv2\bmod3\). The same parametrizations show each exact-period/preperiod curve with \(i+d\le3\) is rational: for arrival at time \(1\) or \(2\) it is one of the displayed lines, and at time \(3\) it is one of the three rational graphs.

## 3. The fifth point and its two nonrational curves

After four distinct points put \(v=z+y=s+(1+s)t\) and \(u=w+z\). Then
\[
 u=v+\frac{s(v-s)(v+1)}{s+1},\qquad
 s\notin\{0,-1\},\quad v\notin\{s,0,-1,-1-1/s\}.
\tag{5}
\]
The additional difference \(X_4-w=tsvu\) follows from \(f_c(a)-f_c(b)=(a-b)(a+b)\). There are four possibilities for a first repeat at time \(4\).

- For \((i,d)=(1,3)\), the first iterate marks a point on a 3-cycle. Away from finitely many points, the unique different preimage of that marked point is the negative of its cycle predecessor. This gives a birational equivalence with \(C_{0,3}\); its genus is zero.
- For \((2,2)\), \(X_4=z\) means \(u=-1\). Using (5) one has \(u+1=(v+1)(1+s(v-s)/(s+1))\); since \(v\ne-1\), this is a rational graph and the genus is zero.
- For \((3,1)\), \(X_4=w\) means \(u=0\). Multiplying by \(s+1\) gives \(s v^2+(2s+1-s^2)v-s^2=0\). Putting \(W=2sv+2s+1-s^2\) gives \(W^2=s^4+2s^2+4s+1\). With \(A=(W+s^2+1)/2,\ B=As\), this is birational to
\[
 E:\quad B^2+B=A^3-A^2 .
\]
Indeed, \(A^2-(s^2+1)A-s=0\), so multiplying by \(A\) gives the equation of \(E\); the inverse recovers \(s=B/A\) on \(A\ne0\). The elliptic discriminant is \(-11\), \(c_4=16\), and \(j=-4096/11\). In odd characteristic other than \(11\), this case has exactly \(\#E(\mathbb F_Q)-5\) pairs: the smooth quartic loses two points at infinity, two over \(s=0\), and one over \(s=-1\). None of the four excluded \(v\)'s in (5) yields an extra point for \(s\ne0,-1\), since substitution into the quadratic yields respectively \(s(s+1),-s^2,-s-1,-1\).
- For \((0,4)\), [Morton's original period-four theorem](https://matwbn.icm.edu.pl/ksiazki/aa/aa87/aa8721.pdf) identifies the smooth period-four curve over \(\mathbb Q\) with the genus-two modular curve \(X_1(16)\), by a birational equivalence. The period-four equation is taken off the smaller-period locus as in (2).

Consequently \(G_5=3\), and \(G_k>0\) for every fixed \(k\ge5\).

## 4. Two distinct sharpness statements

**Any fixed \(k\ge5\), all sufficiently good extension towers.** Fix a good prime \(p\). List the \(2G_k\) eigenvalues in (3) as \(\sqrt p\,\omega_j\), with \(|\omega_j|=1\). There are arbitrarily large \(m\) with all \(\omega_j^m\) arbitrarily close to \(1\), by recurrence in a compact torus (or simultaneous pigeonhole approximation). The sum of the normalized eigenvalues is real and at most \(2G_k\). Dividing (3) by \(\sqrt Q\) therefore gives the exact one-sided bound
\[
 \liminf_{m\to\infty}(p^m)^{3/2}D_k(p^m)=-2G_k.
\tag{6}
\]
In particular this liminf is \(-6\) at \(k=5\). This is an extension-field statement, not by itself evidence about infinitely many distinct rational primes.

**Any fixed \(k\ge5\), distinct rational primes.** The discrepancy is not \(O_k(p^{-2})\) on the prime fields. Indeed take the product \(J\) of the Jacobians in (3). Equation (6) gives unbounded integers \(T_{p_0,m}\) along some powers of Frobenius at one good prime \(p_0\). If \(|T_{p,1}|\le M\) for all sufficiently large good primes \(p\), choose \(m\) with \(T_{p_0,m}>M\) and choose an auxiliary prime \(\ell\ne p_0\) and \(a\) with \(\ell^a>T_{p_0,m}+M\). The arithmetic Frobenius power at \(p_0\) has a conjugacy class in the finite Galois image on \(J[\ell^a]\). [Finite Chebotarev](https://www.college-de-france.fr/media/jean-pierre-serre/UPL9140953003901187132_14___Lectures_on_N_X.pdf), §9.3, realizes that class at a positive Dirichlet-density set of primes. At those primes \(T_{p,1}\equiv T_{p_0,m}\pmod{\ell^a}\), so \(|T_{p,1}|>M\), a contradiction. Trace compatibility here is that of good reduction on prime-to-\(p\) torsion; only finite extensions are used. By (3), \(p^2|D_k(p)|\) similarly exceeds any prescribed bound on a positive Dirichlet-density set, which may depend on the bound. This alone does not give a prime-field \(p^{-3/2}\) lower bound.

**Exactly \(k=5\), a prime-field square-root lower bound.** The two positive-genus contributions are \(E\) and \(X_1(16)\). At good primes \(T_{p,1}/\sqrt p\) is the sum of three normalized weight-2 eigenvalues \(\lambda_f(p)=a_p(f)/\sqrt p\): one from \(E\) by the [elliptic modularity theorem](https://www.ams.org/jams/2001-14-04/S0894-0347-01-00370-8/S0894-0347-01-00370-8.pdf), and two from \(S_2(\Gamma_1(16))\) by [Eichler–Shimura on the modular Jacobian](https://doi.org/10.2969/jmsj/01010001). The latter are distinct newforms, since \(X_1(8)\) has genus zero (index \(24\) in \({\rm PSL}_2(\mathbb Z)\), six cusps and no elliptic points), so the levels properly dividing \(16\) contribute no oldforms. The elliptic form has level divisible by \(11\) since \(v_{11}(j(E))=-1\); it is distinct from the level-\(16\) forms.

For distinct normalized weight-2 newforms in this fixed family, [Rankin–Selberg convolution](https://www.math.columbia.edu/~hj/Rankin%20Selberg%20convolutions.pdf) and [Shahidi's nonvanishing theorem](https://www.math.purdue.edu/~fshahidi/articles/Shahidi%20%5B1980%2C%203pp%5D---On%20nonvanishing%20of%20L-functions.pdf) give, for real \(\sigma\downarrow1\),
\[
 \sum_{p\ {\rm good}} \lambda_f(p)\overline{\lambda_g(p)}p^{-\sigma}
   ={\boldsymbol 1}_{f=g}\log(1/(\sigma-1))+O(1).
\]
To see the normalization, the prime terms are the first Euler terms of \(\log L(\sigma,\pi_f\times\widetilde\pi_g)\) in unitary normalization. The higher prime powers sum to \(O(1)\) near \(1\), since the good-prime local eigenvalues have modulus \(1\). The self convolution has a simple pole at \(1\); otherwise it is regular and nonzero there. In the weight-2 arithmetic convention this statement is at \(s=2\); see [Lei–Loeffler–Zerbes, Theorem 4.4.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v180-n2-p06-p.pdf) for this normalization. Omitting the finite common bad-prime set affects only the \(O(1)\) term. Summing over the three forms and using the reality of the total trace yields
\[
 \lim_{\sigma\downarrow1}
 \frac{\sum_{p\ {\rm good}} (p^{3/2}D_5(p))^2p^{-\sigma}}
 {\log(1/(\sigma-1))}=3 .
\tag{7}
\]
The bounded boundary error in (3) contributes \(O(p^{-1/2})\) to the summand before the weight. By the Weil bound \(|T_{p,1}|/\sqrt p\le6\), so its mean square \(3\) forces a lower Dirichlet density of at least \((3-1)/(36-1)=2/35\) for \(|T_{p,1}|/\sqrt p\ge1\). Apart from finitely many primes on that set, \(|D_5(p)|\ge\tfrac12p^{-3/2}\). No joint Sato–Tate or conjectural equidistribution is required.

## 5. Scope and checks

Bach already used the geometry of collision curves to establish the fixed-window leading term from below and considered increasing \(k\) separately. This note uses exact preperiod and period, the published irreducibility and modularity results for their curves, and prime trace arguments to distinguish the second-order error from that of the random-map model. [Bridy–Garton](https://arxiv.org/pdf/1801.03215) study the distribution of the number of cycles in families, not the joint starting-point and parameter probability here. [Martins–Panario](https://arxiv.org/pdf/1505.02983) address other mapping comparisons, including indegree restrictions and the average first-repeat time; (1) here is specifically the uniform **unrestricted** random function. None of (2)–(7) gives a birthday-window limit with \(k\) growing, a result for fixed \(c\), a bound for a divisor event, or a bit-complexity theorem.

Finite self-check: all 348,119 pairs over odd prime fields with \(p<174\) were enumerated against the coordinate relations, the exact counts through four points, and the tail-three period-one count outside characteristic \(11\). For \(p=3,5,7,13,17,19\), the counts through four and five points were respectively \((9,9),(22,25),(32,43),(68,100),(94,149),(104,155)\). The modular and density assertions use the proofs above, not extrapolation from the finite table.

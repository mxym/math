# Seven marking primes below a total multiplier of $(\log N)^{500}$

Let K denote [Karalis and Cleveland, *A bilinear estimate at a Goldbach target*, v4](https://doi.org/10.5281/zenodo.24915629) ([PDF](https://zenodo.org/records/24915629/files/A-bilinear-estimate-at-a-Goldbach-target.pdf)). We use its notation locally. This is an implication from the analytic components of K, including the determinant completion, model comparison, unlinked estimate and rough Vaughan argument, **with changes to the proof**. In particular the family below is not admissible by K, Definition 2.1. We give the new parameter and counting arguments instead of applying the final theorem to that family. The unmodified components have not been independently reconstructed here.

**Proposition 81.** Assume the Dirichlet zero-free half-plane $\Re s>7/8$ and the indicated component estimates of K. Put $L=\log N$. For $1\le i\le6$ set
$$
        u_i=25.50+.01(i-1),\qquad v_i=u_i+.01,
        \qquad u_7=345,\quad v_7=346.
$$
Let $\mathcal P_i$ be the primes in $(L^{u_i},L^{v_i}]$ not dividing $N$, and $\mathcal A$ the set of products of one prime from each. Put
$$
        V_i=\sum_{p\in\mathcal P_i}1/p,\qquad V=\prod_{i=1}^7 V_i.
$$
For every sufficiently large even integer $N$, uniformly in intervals $I\subset[N/3,2N/3]$,
$$
 \sum_{\substack{p+aq=N,\ a\in\mathcal A\\p,q\ {\rm prime},\ p\in I}}
       (\log p)(\log q)
       = |I|\sum_{a\in\mathcal A}\frac{S_a(N)}a + O(N L^{-.01}),
                                                                   \tag{1}
$$
with $S_a(N)$ from [Proposition 80](PrimeShortQuotient.md). In particular the number of **distinct** $p$ in that central third with such a representation is asymptotic to
$$
   \frac{S(N)N}{3L^2}\prod_{i=1}^7\log(v_i/u_i).
$$
Indeed $L^{498.15}<a\le L^{499.21}$, so $q$ is the unique prime factor of $N-p$ above $L^{346}$, and the two logarithms are $(1+o(1))L$. Also $V_i\to\log(v_i/u_i)>0$ by Mertens, and the change from $S(N)$ to $S_a(N)$ has relative size $O(L^{-25.5})$.

K, Remark 17.4 gives the exponent $768639200$ for its seven-prime family. The much smaller exponent in (1) comes from clustering six bands, using all the lines of a returning product in the count of K, Appendix C, and distinguishing the lower bound for an individual prime from the lower bound for the **product**. It still gives seven extra factors. The error in (1) is for an aggregate, without a maximum over subsets of $\mathcal A$.

## 1. Choice of parameters and tests

Use
$$
\begin{gathered}
 k=7,\quad C=.001,\quad E=5.02,\quad
 \zeta=\zeta_\beta=.999,\quad \theta_2=.001,\quad
       \iota=.87,\quad\varrho=.88,\qquad
 J=\lfloor L^\iota\rfloor,\quad R=\lceil L^\varrho/2\rceil,\quad M_0=2kR,\\
 F=E+4C-2\zeta=3.026,\qquad t=3.03,\qquad A_0=3.05 .
\end{gathered}                                                       \tag{2}
$$
Then $\theta_2+\iota<\varrho<1-\theta_2$, $\iota k=6.09>2t$ and $\iota k>t+\varrho$. We use $A_0>t$ in place of $A_0\ge t+1$ in the unlinked estimate because $\log(2Y)=O(\log L)$ here. For every multiplier scale $[Y,4Y]$ meeting $\mathcal A$ we have for all large $N$
$$
      L^{498}<Y<L^{500},\qquad
      p_7>Y^{.69},\qquad Z=\prod_{i<7}p_i\le L^{153.21}<Y^{.31}.
                                                                    \tag{3}
$$
In these inequalities $p_i$ are arbitrary choices in their bands. All $V_i^{-1}$ are bounded by a fixed constant. In one-edge estimates this changes constants depending on the bands. In a path estimate one must keep the normalization. With $\varpi(p)=1/(V_i(p+1))$ we still have $\sum_{\mathcal P_i}\varpi(p)\le1$, and
$$
             \kappa_J\sum_c 1/c\le1,\qquad
         \kappa_J=((J+1)!)^k V^{-(J+1)}
$$
for labels $c$ with $J+1$ different primes from each band, by expanding each power of a harmonic sum. This proves the normalization used in K, (5.11), (10.5) and (A.8), including for large $J$. The extra factors in the absolute path counts are at most $\exp(O(J+R))$.

Use K, Sections 5 and 17, with the following two tests on a position of ratio $r\bmod1$ and label $c$. A shared divisor means $d=c/b$ for $b\mid c$, $b\in\mathcal A$, $D\le d<2D$, at the current scale $D$.
* For every shared divisor and $1\le l\le Y^{.473}$ require $\|ldr\|>Y^{-.527}$, with distance to the nearest integer. This implies K, (G1).
* For any two distinct values of $dZ$, with $d$ as above and $Z$ as in (3), require $\|(dZ-d'Z')r\|>100L^{-345}$. This is only the all-return case of K, (G2).

The measure of failure in $r$ is
$$
 \ll (J+1)^7 Y^{-.054}+(J+1)^{14}L^{306.42-345}
                      \ll L^{-20}.                                 \tag{4}
$$
In fact the two exponents are at most $6.09-498\cdot.054$ and $12.18+306.42-345$. The second bound counts all integers $Z$ up to the indicated size. The number of test boundaries and their heights per state are $N^{o(1)}$, since $D\le\exp(O(J\log L))$ and the remaining factors are powers of $L$. This suffices for the subdivisions in K, Proposition 7.2 and Section 17.2, Step 1. In that argument the path and congruence logarithms are $O(L^{\varrho+\theta_2})$, and the extra tests have at most $\exp(O(L^{\iota+\theta_2}))$ boundaries per state. In particular, with polynomial dyad lengths, both are dominated by a fixed power saving in $N$.

The rest of the argument checks that no separation of the lower six bands is needed. The two main points are the multiplicity estimate for a column sharing a large prime with another row, and a stronger version of the short rectangle estimate when the large band changes.

## 2. A larger rectangle in the congruence estimate

We use a version of K, Lemma C.5 with side exponents
$$
              h=.0157,\qquad b_0=.764 .                            \tag{5}
$$
To state it explicitly, let $Q$ be squarefree and let integer points $(n,y)$ with different first coordinates lie in a rectangle of sides $Q^h,Q^{b_0}$. At each $\ell\mid Q$, $\ell$ prime, suppose
$$
                   A_\ell(n)y=B_\ell(n)\pmod\ell
$$
with polynomials of degree at most one, not both identically zero. At one prime $p\mid Q$ with $p>2Q^h$ require $A_p$ linear of degree one and $B_p$ nonzero at its zero. Then for each fixed $\epsilon>0$ there are $O_\epsilon(Q^\epsilon)$ points.

Translate the coordinates by integers so their absolute values are bounded by the side lengths. The hypotheses are preserved. Use the 16 columns $n^i,n^iy$, $0\le i\le7$. A determinant on 16 rows is divisible by $Q^7$, by the seven independent relations at each prime obtained by multiplying the congruence by $1,n,\ldots,n^6$. Indeed the polynomials giving the relations are independent over the field, so after an invertible change of columns modulo that prime seven columns vanish. But the determinant has modulus at most
$$
             16!\, Q^{56h+8b_0}=16!\,Q^{6.9912}<Q^7
$$
for large $Q$. Thus the matrix has rank below 16, and its minors give a nonzero relation $P_1(n)y+P_0(n)=0$ of degrees at most 7 and height $Q^{O(1)}$. If $P_1=0$ there are at most seven points. Otherwise remove a common polynomial and the common content, losing at most seven first coordinates. The resulting integer polynomials have polynomial height, for example by the factor bound used in K after (C.28). If $P_1$ is nonconstant, its value at each remaining first coordinate divides the fixed nonzero resultant of polynomial size, using the integral Bézout identity. There are $Q^{o(1)}$ possible values, each with at most seven preimages. If $P_1$ is a nonzero constant, $A_p P_0+P_1 B_p$ is a nonzero polynomial modulo $p$. Evaluate at the zero of $A_p$ if $p\nmid P_1$, and use primitivity otherwise. The distinct first coordinates are distinct modulo $p$, giving at most eight points. This proves the claim.

## 3. The new count for a full exchange

Use K, Appendix C.2. In one memory block a row $(w,b,d)$ and a column $(v,c')$ with a nonzero entry satisfy $c'=ad$, $\det(w,v)=d(b-a)$ and the shared line conditions at primes of $d$. A second row $(z,b',d')$ through this column has $c'=a'd'$ and $\det(z,v)=d'(b'-a')$. The prime factors of $b,b'$ belong to the memory and have prescribed lines there. They are prime to $c'$. Each position is primitive and the ratio of the linear form $\tau$ at any two positions is in $[1/16,16]$. We show that for each fixed first row the number of pairs consisting of a column and a second row through it is $O(Y)$.

For a fixed arriving product $a$ there are at most 16 positions by K, (A.1). Thus the first row has $O(Y)$ columns. If $b'$ has the **same seventh prime** $p$ as $b$, then for fixed column the prescribed line modulo $p$ confines $d'(b'/p)\rho(v)$ to an arc of length at most $16/p$, as in K, (C.10). The second test in part 1 leaves at most one value of $d'(b'/p)$. Its gcd with $c'$ gives $d'$, and there are at most 16 choices for the position of the second row. This part costs $O(Y)$.

Otherwise there are at most $M_0^7$ choices of $b'$, and $(b,b')<Y^{.31}$. For $d'=d$ use the $O(Y^{4/5})$ bound of K, (C.14), which uses (G1) and $b'\ne b$. For $d'\ne d$ write
$$
       d=ge,\quad d'=ge',\quad a=e's,\quad a'=es,
       \quad g=(d,d'),\quad e/2<e'<2e,\quad Y\le es\le4Y.
$$
The four integers $g,e,e',s$ are pairwise coprime. For fixed $b',e$ we prove the replacement
$$
              O(Y^{1-.0255}+Y/e)                                    \tag{6}
$$
for K, Lemma C.4. Use its coordinates in the frame at $w$ scaled by $g$, so $v$ has coordinates $(x,e(b-e's))$, and $z$ has coordinates $(j,u)$. Write $\alpha=d\rho(w)$, $\tau_v=\tau(v)/\tau(w)$, $\tau_z=\tau(z)/\tau(w)$. We recall the equations
$$
\begin{split}
  &\tau_v=x+(b-e's)\alpha,\quad e\tau_z=ej+u\alpha,
         \quad 0<|u|<144eY,\\
  &je(b-e's)-ux=e'(b'-es),\qquad
    u\tau_v=eb\tau_z-e'b'+(1-\tau_z)ee's .
\end{split}                                                        \tag{7}
$$
These are K, (C.18)–(C.22). The number of second positions for $|u|\le U$ is $O(1+U/Y)$ by K, Lemma C.3 with the prescribed lines at $b'$.

If $e$ does not use band 7, then $e<Y^{.31}$. Here are the changes to the count of K, C.5. For $|u|\le Y^{.39}$ the first test gives $|1-\tau_z|>Y^{-.527}/e$. By the last equation of (7) the length available to $s$ is $O(Y^{.917}/e)$ for each $e'$, costing $O(e+Y^{.917})$ in all. For $|u|>Y^{.39}$, write $m=(u,j-1)$. The unchanged congruence count following K, (C.26) is bounded per position by
$$
          1+2e+\frac{4Ym}{e|u|}+\frac{8Y(b,b')}{|u|}.
$$
The first two terms total $O(e^2)$ and the last one $O((Y^{.61}+\log Y)Y^{.31})$ by dyadic summation. Up to $eY^{.85}$ the third term totals $O(Y/e+Y^{.85})$. Above that point, if $|u|/m\le Y^{.1}$ use the first test with $l=|u|/m$ to obtain $m\le16eY^{.527}$, so $m/|u|\ll Y^{-.1}$ in either case. This gives $O(Y^{.9})$ and proves (6) in this case.

### Changing band 7

Now $e>Y^{.69}$ has a prime factor $p_e>Y^{.69}$, and $s\le4Y/e$. Choose relatively prime integers $q,c$ with
$$
  Y^{.473}\ll q\ll Y^{.527},\qquad |q\alpha-c|\ll Y^{-.473},
                \qquad (q,b')=1,\qquad p_e\nmid c .                 \tag{8}
$$
Here $q$ denotes an approximation denominator only within this count. To prove (8), use the lattice of $(q/\sqrt Y,\sqrt Y(q\alpha-c))$ as in K, (C.30). Its shortest nonzero vector has length at least $Y^{-.027}$ by our first test. A reduced basis has both lengths $O(Y^{.027})$, since the determinant is 1. The formula for that determinant implies that one first component has absolute value $\gg Y^{-.027}$. Add to this basis vector $j_0$ times the other, $0\le j_0\le 8$, choosing the sign of the other vector to avoid shortening the first component in absolute value. Each prime of $b'$ excludes at most one choice, and $p_e\nmid c$ excludes at most one more, by the basis determinant and the fact that all these primes exceed 8. Take the sign giving $q>0$. The new pair is still primitive.

Define
$$
 \xi=qx+c(b-e's),\qquad \upsilon=qej+cu,\quad
       T=\max(q,Y|q\alpha-c|).
$$
Then by (7),
$$
 \begin{gathered}
    |\xi|\ll T,\quad |\upsilon|\ll eT,\quad
             Y^{.473}\ll T\ll Y^{.527},\\
        \upsilon(b-e's)-\xi u=qe'(b'-es).
 \end{gathered}                                                     \tag{9}
$$
At fixed $s,\xi$ let $\kappa=(q,s)$. The possible pairs $e',x$ are on an integer line
$$
         e'=e'_0+(q/\kappa)n,\qquad x=x_0+(cs/\kappa)n ,
$$
if any exist. As in K, (C.33), restrict $n$ to the interval given by $e/2<e'<2e$ and $1/16\le\tau_v\le16$. Its number of integers is
$$
                              O(1+e\kappa/T).                       \tag{10}
$$
Indeed the length for $e'$ is $O(e)$ and also $O(q/(s|q\alpha-c|))$ when $q\alpha\ne c$, by $q\tau_v=\xi+(q\alpha-c)(b-e's)$. Use $s\ge Y/e$ and divide by the step $q/\kappa$. Over all slices the sum of these numbers of integers is $O(Y)$ by counting triples $(s,e',x)$ instead, with at most 16 choices of $x$ per $s,e'$. There are $O(Y^{.31+.527})$ slices. For each actual triple choose a single admissible $z$ in (7). This loses a factor of at most 16 in bounding the original count, since $v$ is fixed and $\det(z,v)$ is prescribed.

Discard slices satisfying $\xi\equiv cb\bmod p_e$ or $(\xi,b')>1$. For each $s$ there are $O(1+T L^{-25.5})$ of these, using all seven primes of $b'$. By (10) the total cost is
$$
 \ll (1+T L^{-25.5})
        \left(\frac Ye+\frac{Y\tau(q)}{T}\right)
       \ll Y^{1-.04}.                                               \tag{11}
$$
Here $\sum_{s\le4Y/e}(q,s)\le(4Y/e)\tau(q)$, $\tau(q)=Y^{o(1)}$ and $L^{-25.5}\le Y^{-.051}$. Keeping the same $T$ in both counts avoids a loss of $Y^{.054}$.

For the remaining slices we use the **whole modulus**
$$
                         Q=e b',\qquad Y^{1.69}<Q\le16Y^2.
$$
It is squarefree. At each prime $\ell\mid e$ we have, as in K, (C.35),
$$
                   x(n)\upsilon=-c b'e'(n)\pmod\ell .
$$
Its left coefficient is not the zero polynomial since $x$ is coprime to $e$ at any actual point by primitivity. At $p_e$ it is linear of degree one. The right side does not vanish at its root by (8), $p_e\nmid sb'$ and $\xi\not\equiv cb\bmod p_e$, using $qx-cse'=\xi-cb$ and $p_e\nmid\kappa$. At **each** $\ell\mid b'$ use the prescribed line of $z$, written $\gamma_1 j+\gamma_2 u=0\bmod\ell$ in the frame, with coefficients not both zero. Put $\gamma_3=qe\gamma_2-c\gamma_1$. Then $\gamma_1\upsilon+\gamma_3u=0\bmod\ell$, so (9) yields
$$
          (\gamma_1\xi+\gamma_3(b-se'(n)))\upsilon
                             =-\gamma_3 qese'(n)\pmod\ell .
$$
For $\gamma_3\ne0$ the right side has degree one, as $qes$ is a unit there. Otherwise $\gamma_1\xi\ne0$ by (8) and (11). Thus the conditions apply at all primes of $Q$. Using only the seventh prime of $b'$ in this step would give a smaller modulus.

The second coordinate $\upsilon$ runs in an interval of length $\ll eY^{.527}\le o(Q^{.764})$, because $e\le4Y$ and $.236+.527<.764$. Also $p_e>2Q^{.0157}$. Partition the intervals of (10) into lengths at most $Q^{.0157}$. By part 2 with $\epsilon=.0002$, and uniqueness of the chosen $\upsilon$ for each $n$ in a slice, this gives in all
$$
  \ll Y^{.0004}\left(Y^{.837}+Y^{1-1.69\cdot.0157}\right)
                      \ll Y^{1-.0255}
$$
triples. This proves (6).

### Summing the exchange counts

There are at most $(J+1)^7$ values of $e$, and the sum of $1/e$ over them with $e>1$ is $O(J L^{-25.5})$ by expanding the product in K, (C.17). Thus the total apart from the common seventh prime is
$$
     \ll Y M_0^7\left(Y^{-1/5}+(J+1)^7Y^{-.0255}
                                        +J L^{-25.5}\right)=o(Y).
$$
For the middle term $7(.88+.87)=12.25<498\cdot.0255=12.699$. This proves the required $O(Y)$ count. By the row-sum estimate on the Gram matrix, K, (C.3)–(C.6) now give
$$
    \|E^{\rm raw}_{[k],\emptyset}\|
            +\|E^{\rm raw}_{\emptyset,[k]}\|
                        \ll (J+1)^{-7/2}.                           \tag{12}
$$
The factor in the change to counting measure is $O((J+1)^{-7}Y^{-1/2})$ and each state occurs on the row side at most $(J+1)^7$ times. The same bound holds for multipliers of modulus at most one on the moves.

## 4. The other blocks and the moment

Here $S,I$ in subscripts denote the sets of stored and returning primes in K, Appendix A, independently of the interval in (1). In all estimates constants may depend on the seven fixed band widths.

For the exact kernel when $I=[k]$, choose the returning prime $p$ of band 7 from the memory in at most $M_0$ ways. The prescribed line forces $dZ\rho(w)$ into an arc of length $\le16/p$ by K, Lemma A.6. The second test in part 1 permits at most one integer $dZ$, determining $d$ by intersection with the current label and hence determining the departing and returning products. Thus the row sum is $O(M_0(J+1)^{-7})$. It is $O(1)$ if $I=\emptyset$. For a nonempty proper $I$ we use the **row calculation** of K, Lemma C.6, which needs only (G1): fixing the returning primes with product $Z_1$ forces the other position to one class modulo $Z_1$ for the exact kernel. Counting the class in the lattice box of K, Lemma A.5, and multiplying by the weight $O(Z_1/Y)$ of the newly chosen primes gives a row bound
$$
                        \ll M_0^7(L^{-25.5}+Y^{-1/5}).
$$
This uses $Z_1>L^{25.5}$ and $Z_1/Y\le4L^{-25.5}$. No version of the spacing test for a proper $I$ is used. The column estimates follow by reversal using $S$ in place of $I$. By Schur's test the full/full block is $O(L^{.88-6.09})$, and every block involving a proper nonempty set has norm $\ll L^{(7\cdot.88-25.5)/2}$. The remaining two linked exact blocks were treated in (12).

For the major kernel in the linked blocks we refine the lattice count of K, Lemma A.7. If $I$ has $j>0$ elements, choose all $j$ returning pairs and set $Z_1$ equal to their prime product. With $w,d$ fixed, write $w'=n_1 w+n_2d\bar w$ where $\det(w,\bar w)=1$. Here $|n_2|\le5Y$, $|n_1+n_2 d\rho(w)|\le16$, and $(n_1,n_2)=1$ by primitivity. All prescribed lines together give a subgroup of index $Z_1$ in these coordinates, since $d$ is coprime to each returning prime. K, Lemma C.3 bounds the number of choices by $O(1+Y/Z_1)$. The major kernel is $O(L^{3A_0}/Y)$, the born primes have total weight at most one, and the divisor weights sum to one. Thus the row bound is
$$
  \ll L^{3A_0} M_0^j (Y^{-1}+L^{-25.5j})
        \ll L^{3A_0+.88-25.5}.
$$
For no returns use $O(L^{3A_0})$ by counting positions directly. Apply the reverse estimate to the columns. Every linked major block consequently has norm
$$
                 \ll L^{3A_0+(.88-25.5)/2}=L^{-3.16}.
$$
In particular taking all possible choices of seven returns against a bound for one line only would be too costly for these bands.

For the unlinked block use K, Lemma A.5 with $\Delta\ll L^{-25.5}$. Its proof only requires the first test in the weaker form (G1), disjoint bands, $\sum_{p\in\mathcal P_i}\varpi(p)\le1$ and bounded normalizing constants. The result is
$$
              \ll (L^{-A_0}+Y^{-1/5})\log(2Y)+L^{3A_0-25.5}.
$$
This is $o(L^{-t})$ since $A_0=3.05>3.03$. In (12) we have $.87\cdot7/2=3.045>t$ as well.

K, Appendix A.9 restores distinct births by averaging phase multipliers on the newly chosen primes. Their product in a move is bounded by $2^7$, and on the unlinked block it acts by column multiplication. The preceding estimates remain $o(L^{-t})$ with that factor. The total number of blocks is fixed. Therefore the norm of the phased operator is at most $L^{-t}$ for large $N$, uniformly. The norm at the initial label costs at most $2^{7(J+1)}$ by (A.8), absorbed by $L^{2R(t-F)}$. This gives the model moment bound $L^{-2RF}$.

## 5. Returning to the arithmetic square

Use the both-sign square of K, Proposition 10.3(i), with $X=M_1M_2$ between $N/12$ and $N$, $M_i\ge N^{1/11}$, and **both** coefficient sequences supported on rough integers prime to $N$. The first is the twisted rough Möbius coefficient in the proof of Proposition 10.3(ii). Our goal on each scale is
$$
                       Q_Y^\pm\ll XYL^{-E}.                        \tag{13}
$$

For the minor part the estimates before testing the states use only the minimum mark size, bounded normalizations, and the scale conditions in (3). In detail, the common marks in K, Lemma 3.2 and the major comparison following (3.9) cost at most $O(XYL^{4C+3+3A_0-25.5})$. The exceptional endpoints of Lemma 3.6(ii) are absent, since $n,s$ are rough and all marks are below $z=\exp(L^\zeta)$. This avoids the loss of half the minimum mark exponent. In Lemma 5.3 the loss from repeated or forbidden pads in absolute value is $O(L^{2-25.5})$ times the bound in (3.9). All these errors are $O(XYL^{-E})$ since $4C+3+3A_0+2-25.5<-E$. The major arcs of K are disjoint by (3). Constants can change by absolute factors when $X\ge N/12$ and cofactors have either sign as in K, Section 10.2.

In the removal of the tests, K, Section 17.2, Step 2, the bound from (4) multiplied by $L^{4C+3A_0}$ is $O(L^{-E-2})$. The one-edge estimate applies by the boundary count in part 1. For the moment comparison of Section 17.2, Step 1 use K, Proposition 7.2 with the model moment just proved. The inequalities on lengths and on $J,R$ in that comparison have fixed power margins by (2). With $H=DY$, $U=HM_1$, we have $UM_2\ge N$ and $H^{1/(2R)}=O(1)$. K, Lemma 5.6 and the endpoint norm calculation (10.5) then give the minor bound in (13). More explicitly, the pairing normalized by $UM_2$ is
$$
         \ll L^{4C-2\zeta-F}s_D^{1-1/(2R)},\qquad
      s_D=\kappa_J\sum_{DY/2\le c\le16DY,\ c\ {\rm label}}\frac1c .
$$
Here $\sum_D s_D\le6$ by the normalization in part 1, so the sum of the fractional powers is $O(1)$ by Hölder. The exponent is $-E$.

For the major part we separate the precision for prime sums from the height of truncation. In K, Section 4, take the cutoff for the real frequencies at $L^{80}/2$, with twists through $L^{80}$. In Step 5(c) split off the **seventh** prime of $b$. For nonprincipal characters modulo $N\kappa$, $\kappa\le L^{A_0}$, for $P\ge L^{345}/2$ in the indicated band and $|u|\le L^{80}$ we have
$$
      \sup_{J'\subset[P,2P)}
         \left|\sum_{p\in J'}\chi(p)p^{iu}\right|\ll P L^{-34}.       \tag{14}
$$
Indeed in the proof of K, Lemma 2.3 one can shift to the fixed line $.88$ because its distance from the assumed zero half-plane boundary is $.005$. The local formula for $L'/L$ and the truncated Perron estimate of that lemma give $O(P^{.88}L^3)$, uniformly since the logarithm of the product of modulus and height is $O(L)$. More explicitly every nearby zero is at distance at least $.005$ from the new contour, their local number is $O(L)$, and the factors removed in passing to an imprimitive character have logarithmic derivative $O(L)$ there. The horizontal segments at height comparable to $P$ and the truncation remainders obey the same bound. Removing prime powers and $\log p$ by partial summation gives (14), since $.12\cdot345>37$.

The rest of $b$ consists of primes in the first six bands. The complementary normalized sum in Step 5(c) is bounded by 4 using its harmonic normalization. The Mellin tail beyond $L^{80}/2$ costs $O(L^{2A_0-80})$ per prime dyad. Thus (14) gives $B(\chi;\tau)\ll L^{2A_0+1-34}$ there, including the cost of the dyads. The principal case in Step 6 uses K, Lemma 2.5, available with precision 80 and the fixed polynomial twist heights used here, for the first rough coefficient. All marks are units at the auxiliary moduli since $25.5>A_0$. These are the separate uses of the smallest and largest primes in that argument.

For clarity, apply K, (4.6)–(4.8) without replacing the doubled saving on the central square by a single saving. The two resulting contributions to the major bound after division by $XY$ are
$$
             \ll L^{17A_0+4C+5-2\cdot34}
                         +L^{13A_0+4C+3-80}.
$$
The first exponent is $-11.146$, the second is $-37.346$. The first uses (14) twice in the two square-root factors of (4.6), or the corresponding principal estimate. The second uses the tail of the two-dimensional Fourier integral in (4.5) with the original high cutoff. Both are below $-E$. This proves (13).

## 6. From the square to primes

Apply the Perron step of K, Proposition 10.3(ii) on $I$, now with (13). The cutoff is $L^{2E+4C+34}$, below $L^{80}$, and the truncation estimate for near and far pairs is unchanged up to constants since $V^{-1}$ is bounded. K, (8.1) on the rough integers with both cutoffs $N^{1/10}$ has $O(L)$ contributing Type II dyad pairs, since $p\in[N/3,2N/3]$. On these pairs the length conditions of part 5 hold. Use the normalization $L^{C-1}$ on the second rough coefficient in K, Proposition 10.4, and $1_{\{q\ {\rm prime}\}}\log q/L$ on the cofactor. Its normalized square-root density is $O(L^{-1/2})$ by $q\asymp N/Y$. There are $O(\log L)$ scales for $a$. Hence after restoring both weights and the harmonic normalization, the Type II bound is
$$
         \ll N L^{1+(1-C)+1-1/2-E/2}(\log L)^2
                 = N L^{-.011}(\log L)^2 .
$$
For Type I use K, Proposition 8.3 and Corollary 10.6. The mark sizes are below $z$, $|\mathcal A|\le L^{500}$ and $q>\sqrt N$ in the interval, which are sufficient in the repeated-factor deletion and in (8.2). The short divisor congruences are handled for each $a$ by maximal Bombieri–Vinogradov exactly as there, the total length cost being $\sum_{a\in\mathcal A}N/a=NV$. The product of the small sieve density and the Vaughan coefficient sum is $S_a(N)$, and the final weighted prime sum over $q$ is $|I|/a$ up to arbitrary relative powers of $L^{-1}$ measured against $N/a$. This proves (1) since $(\log L)^2=o(L^{.001})$. $\square$

In this argument the Gram bound (12) remains of order $(J+1)^{-7/2}$. If the number of bands is reduced to six, its resulting saving in the model would have exponent $3\iota<3$, insufficient to take $t>F$ in part 4. The reduction of the total multiplier exponent concerns its size only.

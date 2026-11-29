# A fixed positive Markov chain can hide all lower moments of a binary count

## 1. Sharp obstruction

A finite state Markov chain is observed only through a fixed binary
state label, with the order of the emitted labels discarded. Let \(K_n\)
be the number of ones in the first \(n\) labels, including the initial
state's label.

**Theorem.** There is one strictly positive rational transition
matrix on ten states, one deterministic binary labelling of its
states, and two different full-support rational initial laws
\(\mu,\mu'\), all independent of \(n\), with the following property.
For every \(n\ge1\), their count generating polynomials differ by
\[
       \mathbb E_\mu z^{K_n}-\mathbb E_{\mu'}z^{K_n}
          =-\frac{1}{100^n\,2^n}(z-1)^n.                       \tag{1}
\]
Consequently the first \(n-1\) moments of the two counts agree and
the \(n\)-th moments differ. Their total variation distance is
exactly \(1/(2\cdot100^n)\).

This is the largest possible gap in the moment degree: the count
is supported on \(\{0,\ldots,n\}\), so its moments through order
\(n\) determine its law by polynomial interpolation. It also
separates unordered binary count moments from moments of the full
state counts, where for a fixed fully labelled irreducible chain
the first two moments suffice to determine the same initial-law
fibre as the full count law [F]. Our two starts already differ in
the first emitted label's mean, so this assertion does not apply
to ordered data or to observations at all shorter horizons.

The construction gives a positive five-state underlying chain
with transition-dependent binary emissions, then makes these
emissions deterministic state labels on ten states. We show
directly that the state-labelled transition matrix, not just
the underlying one, is strictly positive. No hidden-state number,
transition matrix, or start law changes with the count horizon.

## 2. A binary edge tilt with an exact vanishing direction

Let \(B_0,B_1\) be the following nonnegative five-by-five matrices,
written with common denominator 1200:
\[
1200B_0=
\begin{pmatrix}
30&30&30&255&255\\
84&48&60&222&186\\
6&42&30&243&279\\
0&0&0&300&300\\
0&0&0&300&300
\end{pmatrix},
\qquad
1200B_1=
\begin{pmatrix}
200&200&200&0&0\\
200&200&200&0&0\\
200&200&200&0&0\\
184&148&160&72&36\\
180&180&180&30&30
\end{pmatrix}.
\]
Every row in each matrix sums to \(1/2\), so \(P=B_0+B_1\)
is stochastic, and \(P\) has all entries strictly positive.
A transition from \(i\) to \(j\) can be assigned bit \(b\)
with probability \(B_b(i,j)\). Write \(M(z)=B_0+zB_1\)
for the tilted transition kernel. Let
\[
                   s=e_1-e_3,\qquad
                   r=(2,-1,0,1,-2),\qquad
                   c=\lambda=1/100 .
\]
The matrices were arranged to satisfy the four small linear identities
\[
              sB_0=c r,\qquad sB_1=0,\qquad
              rB_0=-\lambda r,\qquad rB_1=\lambda r.             \tag{2}
\]
These can be verified by multiplying the displayed integer matrices.
In particular for every \(n\ge1\),
\[
               sM(z)^n=c\,\lambda^{n-1}(z-1)^{n-1}r.           \tag{3}
\]
The vector \(r\) has total mass zero, so without another
observation the contrast (3) would not be seen by a terminal
sum over states.

Assign a potential \(h=0\) to states 1, 2, 3 and \(h=1\) to
states 4, 5. Replace an edge bit \(b\) by \(b+h(j)-h(i)\).
It is still a bit on every edge with nonzero weight:
every upward transition uses \(B_0\) and every downward
transition uses \(B_1\); within a level the bit is unchanged.
The new tilt \(K(z)=K_0+zK_1\), with nonnegative \(K_b\) and
\(K_0+K_1=P\), is
\[
       K(z)=D(z)^{-1}M(z)D(z),\qquad D(z)=\operatorname{diag}(1,1,1,z,z).
                                                               \tag{4}
\]
This is just telescoping of the potential increments, or
ordinary diagonal conjugation. The expressions in (4) on the
right have no negative powers after their cancellation by the
zero pattern. The formula holds as a polynomial identity where
it is used.

Take the initial underlying state to be 1 or 3, and count
the bits on the first \(n\) transitions. The difference
of their generating functions is \(sK(z)^n\mathbf1\). Since
\(sD(z)^{-1}=s\) and \(rD(z)\mathbf1=1-z\), (3)–(4) give
\[
                         sK(z)^n\mathbf1
                      =-c\lambda^{n-1}(z-1)^n.                 \tag{5}
\]
The potential increment is crucial: it exposes exactly the
signed direction in (3) through the boundary observation,
while staying within the binary alphabet on each edge.

For clarity, the linear identities in (2) do not depend on
isolated numerical coincidences. Write \(r=(r_L,r_H)\) with
\(r_L=(2,-1,0)\), \(r_H=(1,-2)\), and use block form
\(B_0=\left(\begin{smallmatrix}Z&U\\0&W\end{smallmatrix}\right)\),
\(B_1=\left(\begin{smallmatrix}X&0\\V&Y\end{smallmatrix}\right)\).
Let \(\zeta=(1,1,1)/40\), \(u=(17,17)/80\),
\(y=(1,1)/40\), \(v=(3,3,3)/20\). With \(c,\lambda\) any
positive numbers at most \(1/100\), take
\[
\begin{array}{ll}
 Z:\ \zeta,\ 2\zeta+\lambda r_L,\ \zeta-c r_L,&
 U:\ u,\ 2u-(1,1)/4+\lambda r_H,\ u-c r_H,\\
 X:\ \text{all rows }(1,1,1)/6,&
 W:\ \text{all rows }(1,1)/4,\\
 V:\ 2v-(1,1,1)/6+\lambda r_L,\ v,&
 Y:\ 2y+\lambda r_H,\ y .
\end{array}
\]
Entries in every listed block stay positive. Row sums
in the corresponding full matrices are \(1/2\);
the relations follow from \(r_L\mathbf1=1\),
\(r_H\mathbf1=-1\), and the difference of rows 1 and 3.
The displayed integer fixture is \(c=\lambda=1/100\).
This family is optional for the theorem but shows how the
vanishing signed mode is imposed on nonnegative kernels.

## 3. Positivity and deterministic state labels

Replace each emitted bit independently by its opposite with
probability \(\epsilon\in(0,1/2)\). The new bit transition
kernels are
\[
 \bar K_0=(1-\epsilon)K_0+\epsilon K_1,\qquad
 \bar K_1=\epsilon K_0+(1-\epsilon)K_1.
\]
Both are strictly positive because \(K_0+K_1=P>0\).
Their generating-function substitution for \(n\) bits is
\[
 T(z)\ \longmapsto\
 (1-\epsilon+\epsilon z)^n
 T\left(\frac{\epsilon+(1-\epsilon)z}{1-\epsilon+\epsilon z}\right).
\]
Indeed each output 0 contributes \(1-\epsilon+\epsilon z\)
and each output 1 contributes \(\epsilon+(1-\epsilon)z\)
to the conditional generating function. Applied to (5) it gives
\[
             -c\lambda^{n-1}(1-2\epsilon)^n(z-1)^n.             \tag{6}
\]
We use \(\epsilon=1/4\).

Now define the ten states \((j,b)\), \(1\le j\le5\), \(b=0,1\),
with deterministic label \(b\). From \((i,a)\) the transition
probability to \((j,b)\) is \(\bar K_b(i,j)\), independently of
\(a\). This is a positive stochastic matrix on the ten states.
For underlying start \(i=1\) or \(3\), use initial law
\(\mu_i(j,b)=\bar K_b(i,j)\) on the ten states. These laws have
total mass one and full support. At every \(n\) the probability
of a labelled path of \(n\) visits, summed over underlying
states, is precisely the probability of the \(n\)-transition
emission word from underlying start \(i\). This follows by
multiplying the first transition probabilities in \(\mu_i\)
and then the remaining \(n-1\) factors. Thus (6) gives (1)
for the two initial laws of this fixed state-labelled chain.

## 4. Moment degree and distance

The \(j\)-th derivative at \(z=1\) is the \(j\)-th falling
factorial moment. By (1) all such differences vanish for
\(j<n\), and the \(n\)-th difference is
\(-n!/(100^n\,2^n)\). The falling factorials are a triangular
basis for raw powers, so the same statements hold for the
raw moments. Since the other label count is \(n-K_n\), all
mixed moments of total degree below \(n\) also agree.
The coefficients of (1) have absolute sum
\((100^n\,2^n)^{-1}\sum_{j=0}^n{n\choose j}=100^{-n}\),
giving the stated total variation distance.

This example is an exact limitation of moment order at a
single supplied horizon. For independently repeated **count**
experiments at that horizon, their product total variation
is at most the number of experiments times the one-count
distance, by the usual telescoping bound; it does not say
ordered sequences have that limitation. When the colouring
is strongly lumpable (each hidden state of a fixed colour
has the same distribution on the next colour), the observed
colour process itself is Markov, and the fully labelled
moment theorem [F] applies at the level of the quotient
initial law. No such lumpability is assumed or used for
the counterexample.

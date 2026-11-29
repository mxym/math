# Compressed factor frequencies of primitive substitutions

A recognizable substitution cuts every long word into a bounded
number of large tiles, but this does not directly give its factor
frequency table: a tile has exponentially many offsets, and the
partial tiles at the two ends can merge several ancestors. We show
that a constant-size arrangement of inequalities in the window
radius and the tile offset gives the exact whole table. Its moving
cutoffs are linear recurrence sequences. Thin offset strips can
change an extreme frequency even when they contribute zero to the
limiting histogram; we give a separate exact treatment of them.

## 1. Results

Let \(\sigma:\mathcal A\to\mathcal A^+\) be a primitive substitution
whose two-sided subshift \(X=X_\sigma\) is aperiodic. Let \(M\)
be its letter incidence matrix, with counts in columns, and
\(\lambda>1\) its Perron eigenvalue. Write \(\mu\) for the unique
invariant probability. The *frequency table* at length \(n\)
maps each frequency \(q>0\) of a legal length-\(n\) word to the
number of distinct such words with frequency \(q\). No list of
the words themselves is required.

**Theorem.**
1. The table is computable exactly, with algebraic frequencies in
   \(\mathbb Q(\lambda)\), in deterministic bit time polynomial in
   \(\log(2+n)\) for each fixed \(\sigma\). Preprocessing from the
   substitution is effective. There is no uniform polynomial
   preprocessing claim. Neither a synchronized numeration system
   nor a Pisot eigenvalue hypothesis is needed.
2. For a computable increasing tier sequence \(T_k=K|\sigma^k(a_*)|\)
   (taking a fixed power of \(\sigma\) if necessary), put \(n=2m+1\),
   \(T_k\le m<T_{k+1}\), and \(x=m/\lambda^k\), using the growth
   eigenvalue of the chosen power. There is a fixed finite alphabet
   of positive weights \(\mathcal W\subset\mathbb Q(\lambda)\)
   such that the frequencies are \(\lambda^{-k}\omega\),
   \(\omega\in\mathcal W\). If \(H_{k,\omega}(m)\) is their
   multiplicity, then
   \[
          \lambda^{-k}H_{k,\omega}(m)=h_\omega(x)+o(1)
          \tag{1}
   \]
   uniformly within the tier. The \(h_\omega\) are effectively
   computable nonnegative continuous piecewise-affine functions
   on the limiting tier interval, with algebraic data in
   \(\mathbb Q(\lambda)\). At \(x\) just outside this interval
   one can use the same local formulas. This is a normalized
   multiplicity limit, not a claim that zero limiting density
   precludes an exact frequency level.
3. If \(m_n,M_n\) are the least and greatest length-\(n\)
   frequencies, both
   \[
     B=\liminf_{m\to\infty}m\,m_{2m+1},\qquad
     A=\limsup_{m\to\infty}m\,M_{2m+1}                          \tag{2}
   \]
   are positive, finite, and effectively computable in
   \(\mathbb Q(\lambda)\). In the centered reciprocal metric
   \(d(x,y)=1/(1+\min\{|i|:x_i\ne y_i\})\), with \(d(x,x)=0\),
   the critical Hausdorff and radius-packing measures on Borel
   \(E\subset X\) are \(\mu(E)/A\) and \(\mu(E)/B\),
   respectively, by the pinned linearly recurrent density theorem
   [FE]. This use of the density theorem is not a new outer
   measure argument.
4. If the incidence characteristic polynomial is irreducible
   over \(\mathbb Q\), the **entire** joint accumulation set of
   \((m\,m_{2m+1},m\,M_{2m+1})\) is an effectively computable finite
   union of closed line segments (possibly points) with endpoints
   in \(\mathbb Q(\lambda)^2\). Here irreducibility is not a Pisot
   restriction. This assertion concerns thin joint classes as
   well as the extrema in part 3.

Parts 2–4 concern the symmetric odd windows used in the metric.
The finite table in part 1 covers every positive integer \(n\),
including even \(n\). The arguments apply to the substitution
subshift itself; no arbitrary noninjective coding is asserted
to preserve the method.

## 2. A table from tile offsets

We may replace \(\sigma\) by a power such that every letter image
has length at least two. Primitivity ensures the same subshift:
a factor of some \(\sigma^j(a)\) occurs in a higher iterate of
order divisible by the chosen power, and the reverse inclusion is
immediate. If \(\lambda_0\) is the original eigenvalue, its other
conjugates all have smaller modulus since they are roots of the
primitive incidence characteristic polynomial. Thus
\(\mathbb Q(\lambda_0^v)=\mathbb Q(\lambda_0)\) for any \(v\ge1\):
among the conjugates of \(\lambda_0\) only \(\lambda_0\) can have
\(v\)-th power \(\lambda_0^v\). We use \(M,\lambda\) for the
incidence matrix and eigenvalue after this replacement.

Write \(D_a(k)=|\sigma^k(a)|\) and \(D_{\max}(k)=\max_a D_a(k)\).
Let \(f\) be the positive letter frequency vector, with
\(\mathbf 1^{\mathsf T}f=1\), and let \(\ell\) be the positive
left Perron row normalized by \(\ell f=1\).
Then \(D_a(k)/\lambda^k\to\ell_a\). Uniform positive two-sided
bounds follow already from coordinatewise comparison of
\(\mathbf 1^{\mathsf T}\) with positive multiples of \(\ell\),
followed by multiplication by \(M^k\).

By Mossé recognizability, each point of \(X\) has a unique
centered \(\sigma\)-representation, that is,
\(S^j\sigma(y)\), \(y\in X\), \(0\le j<|\sigma(y_0)|\), where
the origin of \(\sigma(y)\) is the start of \(\sigma(y_0)\).
Existence also follows from minimality because the union of these
finitely many compact tile-offset sets is a nonempty invariant
subshift of \(X\). By compactness the centered input word of
some radius \(R\ge1\) determines the pair \((y_0,j)\), including
the letter and not just the cut. We describe an effective search
for \(R\) below. An effective radius \(R_k\) for determining
the level-\(k\) letter and offset is given by
\[
        R_0=0,\qquad R_{k+1}=R_k+(R+1)D_{\max}(k).
        \tag{3}
\]
Indeed read the central level-\(k\) tile and the \(R\) adjacent
level-\(k\) letters in each direction by applying the level-\(k\)
test at the known starts of these tiles. Each such queried start
has distance at most \((R+1)D_{\max}(k)\); adjacent starts and the
offset are computed as each tile is read. The one-step test on
this parent window determines the level-\((k+1)\) letter and
its offset in parent letters; summing the lengths of the
corresponding preceding level-\(k\) tiles and the within-tile
offset gives the raw offset. This proves (3), and \(R_k=O(\lambda^k)\).

Fix an anchor \(a_*\) and choose positive integers \(K,C\),
effectively, so that
\[
 \begin{split}
 T_k=K D_{a_*}(k)&\ge \max(R_k,D_{\max}(k)),\\
 C\min_aD_a(k)&>T_{k+1}+1 .
 \end{split}                                                   \tag{4}
\]
The positive Perron bounds and geometric sum in (3) suffice for
all \(k\ge0\). These tiers strictly increase since all letter
images expand by at least two. A finite number of lower
lengths can be handled by direct language and measure computation.
The interval for \(x=m/\lambda^k\) has limiting endpoints
\(\alpha=K\ell_{a_*}\), \(\lambda\alpha\).

For length \(n\), let \(m=\lfloor(n-1)/2\rfloor\) and
\(b=n-1-m\), so \(b=m\) or \(b=m+1\). At an origin of type
\((a,j)\) at level \(k\), \(0\le j<D_a(k)\), use as ancestor
context \(u a v\), where \(|u|=|v|=C\) and the word is legal.
Let \(\mathcal G_a\) be the resulting finite context set.
By (4), every needed word is determined by this context and
\(j\). Its left and right required lengths *outside* the
central tile are
\[
               l=m-j,\qquad r=b+j-(D_a(k)-1).
               \tag{5}
\]
Under (4) both are nonnegative and the ancestor contexts
supply more than the needed letters. Candidate centered words
from different \((a,j)\) are distinct by (3). For a pair of
contexts \(s=uav\), \(t=u'av'\) at the same \((a,j)\),
the words agree exactly when
\[
      l\le L_{st}(k):=|\operatorname{lcs}(\sigma^k(u),\sigma^k(u'))|,
      \qquad
      r\le U_{st}(k):=|\operatorname{lcp}(\sigma^k(v),\sigma^k(v'))|.
      \tag{6}
\]
Here lcs takes a suffix and lcp a prefix. The equivalence in
(6) is actual letter equality in the two requested windows,
so its connected components need no closure beyond equality.

Each \(s\in\mathcal G_a\) at the offset \(j\) has mass
\(\lambda^{-k}\mu([s])\). One way to see this is to put the
invariant probability on the level-\(k\) towers: assign base
measure \(\mu\) to each level of the tower over a point with
central letter \(a\), and push it forward by
\((y,j)\mapsto S^j\sigma^k(y)\). The pushforward is invariant
by cancellation across adjacent levels and shift invariance
of the base. Its normalization is
\(\sum_a D_a(k)f_a=\lambda^k\). Hence it is \(\mu\).
Recognizability makes these representations disjoint.
Consequently each class \(E\subset\mathcal G_a\) at offset \(j\)
contributes one distinct word of frequency
\(\lambda^{-k}\sum_{s\in E}\mu([s])\). This gives the fixed
palette \(\mathcal W\), for example by taking all nonempty
subset sums for each \(a\); most such sums need never occur.

Here are finite implementations of the preprocessing. List the
legal pairs by starting with all letters and closing the pair set
under internal pairs and new pairs across one-step images of
already legal adjacent pairs. This stabilizes and is exact by
induction on substitution levels. To list the legal length-\(h\)
words choose \(v\) so that every \(\sigma^v(a)\) has length at
least \(h\); it is enough to scan starts in the first tile of
\(\sigma^v(ab)\) for legal pairs \(ab\). Such windows never need
a third tile, and every actual word has such an ancestor pair.
For each proposed \(R\) compute complete centered windows from
the images of legal \(2R+3\)-letter ancestor words and compare
the letter and offset labels. Failure is exactly a pair of
equal windows with different labels. This search terminates
by recognizability.

The pair frequency vector is equally effective: the induced
pair incidence matrix has column \(ab\) consisting of counts
of new pairs starting in \(\sigma(a)\) and reading into
\(\sigma(b)\) when needed. Its \(v\)-th power gives counts at
starts in \(\sigma^v(a)\); it is primitive because every
fixed legal pair occurs entirely inside \(\sigma^v(a)\)
for every \(a\) and large \(v\). The tower relation makes its
normalized Perron vector the pair frequencies with eigenvalue
\(\lambda\). Both this vector and \(f,\ell\) are computable in
\(\mathbb Q(\lambda)\) by finite linear algebra. For longer
words the same scan of \(\sigma^v(ab)\), weighting a start
by \(\lambda^{-v}\mu([ab])\), gives their exact frequencies.
This is a fixed preprocessing step for the contexts of (6);
its cost is not a function of the later query length \(n\).

## 3. Finite excess states and exact cutoff recurrences

Consider two legal words \(av,av'\) with the same initial
letter \(a\). Let \(P_k=\operatorname{lcp}(\sigma^k(v),\sigma^k(v'))\).
There is a word \(E_k\) with
\[
                   P_{k+1}=\sigma(P_k)E_k .                  \tag{7}
\]
If either remaining tail is empty, \(E_k\) is empty. Otherwise
the first letters after \(P_k\) differ, and their images start
at the same one-step cut immediately after the matched
\(\sigma^{k+1}(a)\sigma(P_k)\) in the two sequences. For all
sufficiently large \(k\), the matched part immediately to
the left of that cut has at least \(R\) letters, due even to
\(\sigma^{k+1}(a)\) alone. If \(|E_k|\ge R+1\), the centered
radius-\(R\) windows at the cut agree, forcing the one-step
parent letters to agree. Their difference is a contradiction,
so \(|E_k|\le R\). This applies to legal finite words by
embedding them in two-sided ancestor points. Reversing
words and every letter image gives the same result for the
suffix cutoffs, with the central letter now used on the
other side. Reversal preserves a radius-\(R\) test, with
the corresponding change of offset.

To make (7) finite-state, keep the first \(H=R+1\) letters
of each remainder after \(P_k\), or all the letters when
there are fewer. Starting at an effective sufficiently large
\(k_0\), apply \(\sigma\) to both stored pieces and strip
their common prefix. A stored piece of length \(H\) has
image of length at least \(2H\); deleting at most \(R\)
leaves at least \(H\). Therefore truncation changes neither
the common excess nor the next stored pieces. If a whole
remainder is empty, the excess is permanently empty and
this is an absorbing state. These deterministic finite
states produce an effectively ultimately periodic sequence
of words \(E_k\). The same holds in the reversed model.
The short contexts in this argument are related to Krieger's
bounded stretch-context states [Kr]; here the shared
central tile supplies the matched side and the states
serve the two distinct comparison directions of (6).

Write \(p_k\) for the Parikh column of \(P_k\) and \(e_k\)
for that of \(E_k\). Then
\[
                    p_{k+1}=M p_k+e_k ,
                    \quad e_k \text{ eventually periodic}.   \tag{8}
\]
This is an exact integer linear recurrence representation
for all the cutoff lengths in (6), taking the coordinate
sum of \(p_k\). A convenient finite matrix form augments
\(p_k\) by the phase indicators of the periodic sequence.
A fixed initial portion can be explicitly stored. The limit
of \(\mathbf 1^{\mathsf T}p_k/\lambda^k\) equals
\[
       \lambda^{-k_0}\ell p_{k_0}
           +\sum_{j\ge k_0}\lambda^{-j-1}\ell e_j,
                                                               \tag{9}
\]
which is computable in \(\mathbb Q(\lambda)\) by summing the
periodic tail geometrically. This follows from the Perron
projection \(f\ell\) and the boundedness of \(e_j\); one
can take the entrywise limit for an initial part and bound
the rest by a geometric series, uniformly in \(k\).
The same formula is the limit of \(\ell p_k/\lambda^k\).
In fact the normalized ordinary lengths converge
exponentially: use any number \(\rho\) strictly between
\(\max(1,\max_{\xi\ne\lambda}|\xi|)\) and \(\lambda\).
The non-Perron part of \(M^i\) is \(O(\rho^i)\), even with
Jordan blocks, so (8) and the geometric remainder in (9)
give error \(O((\rho/\lambda)^k)\).

For a numerical query of length \(n\), the tier can be found
in \(O(\log(2+n))\) steps by computing the required
\(D_{a_*}(k)\). Equation (8) evaluates the constant number
of cutoffs in the same number of steps, with integer
sizes \(O_\sigma(\log(2+n))\) bits. For each \(a\) the
equivalence relation (6) changes in \(j\) only at the
integers \(m-L_{st}(k)\) and
\(D_a(k)+U_{st}(k)-b\), plus the endpoints of the
offset range. On each resulting half-open interval of
offsets, evaluate the finite context partition once, then
add the interval's number of integer offsets for every
class at its weight. Different offsets do not count the
same word. The output frequencies are scaled by
\(\lambda^{-k}\); exact arithmetic in the fixed algebraic
field gives polynomial bit sizes and exact equality of
the frequencies when aggregating the table. All of this
uses no expansion through \(\sigma^k(a)\) during a query.
It proves part 1 including its meaning for even \(n\).

## 4. A continuous multiplicity profile

Use odd windows \(b=m\), with \(x=m/\lambda^k\).
For a fixed letter \(a\) define the limiting partition
at real offset \(z\in[0,\ell_a]\) by the inequalities
\[
          x-z\le \overline L_{st},\qquad
          x+z-\ell_a\le \overline U_{st},                    \tag{10}
\]
where the bars denote (9). Apart from the finitely many
boundary offsets, these comparisons come from actual
partitions as \(k\to\infty\); the transitivity is also
immediate from the ultrametric common-prefix inequalities
at each level and their limits. At endpoints of subintervals
any convention for the partition gives the same integral.
Define \(h_\omega(x)\) as the sum over \(a\) of the
integral over those offsets of the number of classes of
weight \(\omega\).

For each \(x\) the true normalized cutoffs in (6) are
within \(o(1)\) of their limits, and the normalized grid
has step \(\lambda^{-k}\). Exclude offsets within that
error plus \(2\lambda^{-k}\) of the finitely many boundary
lines in (10), including \(0,\ell_a\).
The excluded total length is \(o(1)\) uniformly in \(x\):
all the nonconstant lines have coefficient \(1\) or \(-1\)
in \(z\). Elsewhere the partitions agree. A function
constant on a fixed number of offset intervals has a grid
sum within \(O(\lambda^{-k})\) of its integral. This proves
(1) uniformly. The boundary positions are affine in \(x\)
with slopes \(0,1,-1\). Between the finitely many \(x\)
values where they cross, the lengths of their intervening
intervals are affine. Their order can change only by an
interval vanishing, and the integral changes by at most a
constant times the displacement of the boundaries, so
\(h_\omega\) is continuous. All cutoffs and intersection
abscissae are in the asserted field.

For example the identity
\(\sum_\omega\omega h_\omega(x)=1\) follows from the
exact sum of the masses at every grid length and density
of those lengths in the limiting tier. More generally,
for any fixed real \(q\), within the odd tiers,
\[
   \lambda^{k(q-1)}
      \sum_{w\in\mathcal L_{2m+1}(X)}\mu([w])^q
           = \sum_\omega h_\omega(x)\omega^q+o(1).           \tag{11}
\]
The fixed positive palette justifies this equally for
negative \(q\). No positivity decision for a thin offset
is implied by (1) or (11).

## 5. Exact support of frequency levels at thick length intervals

The histogram in (1) is insufficient for the extremes in (2).
A class of bounded or sublinear multiplicity at every length
in a tier can have zero normalized large-scale density, yet
its mass can be the largest or smallest. We keep the integer
offset constraints until after projecting out the offset.

First there is a useful exact tie rule. Fix one right-hand
reference context \(v\), and take two of its common prefixes
with other contexts at level \(k\). Let \(p_k,p'_k\) be their
Parikh columns. Their words are nested, since both are prefixes
of the same \(\sigma^k(v)\). Suppose their normalized ordinary
lengths have the same limit in (9). Their Perron-weighted
length difference \(d_k=\ell(p_k-p'_k)\) then satisfies
\(d_k/\lambda^k\to0\) and
\(d_{k+1}=\lambda d_k+\ell(e_k-e'_k)\). Thus
\[
             d_k=-\sum_{j\ge k}
                    \lambda^{k-j-1}\ell(e_j-e'_j),            \tag{12}
\]
and \(|d_k|\) is uniformly bounded. By nesting, the entries
of \(p_k-p'_k\) are either all nonnegative or all nonpositive
at each \(k\); hence its \(\ell^1\)-norm is bounded by
\(|d_k|/\min_a\ell_a\). The bounded integer vector
\(p_k-p'_k\), advanced by (8) with a periodic forcing,
has finitely many states together with that phase. It is
effectively eventually periodic, so the **ordinary**
length difference is eventually periodic as well.
The same holds for suffixes with a common reference.
The signs of comparisons with fixed integer shifts are
therefore effectively eventually periodic in ties.
When the leading limits differ, the comparison instead
has the eventual strict sign of their difference.

For clarity on effectivity, eventual signs in the nontied
comparison do not require a general decision algorithm for
linear recurrences. The two prefixes are nested, so their
ordinary difference also has the sign of \(d_k\). From the
recurrence for \(d_k\), the difference between \(d_k\)
and its nonzero leading coefficient times \(\lambda^k\)
is explicitly bounded by the same tail bound used in (12).
When considering the sign after adding a bounded integer
shift, make the leading difference large enough that
\(|d_k|/\max_a\ell_a\) exceeds the size of that shift.
In a tied comparison one can just run the finite-state
system from the onset of its periodic forcing until a
state repeats. All these operations are finite preprocessing.

Now use one representative \(s\) for a candidate class in
\(\mathcal G_a\). For the left side independently, as the
requested length \(l\) varies, its matching set with \(s\)
can change only when \(l\) passes one of the \(L_{st}(k)\);
similarly for the right side. Regard \(s\) as matching itself
without a constraint. Sorting the remaining cutoffs gives
a list of left matching sets and their integer intervals
\([l_0,l_1]\), and a right list \([r_0,r_1]\). The top interval
may be unbounded; the finite ends are cutoff lengths, zero,
or cutoff lengths plus one. Equal cutoffs are grouped.
All comparisons on either list share the same reference,
so by the tie rule there is an effectively chosen common
period and cutoff beyond which the matching sets are fixed
on each phase and the ends are explicit recurrence sequences.
The actual class is the intersection of its two matching
sets. Count it only under its least representative, in a
fixed order of \(\mathcal G_a\). This enumerates finitely
many candidate classes with fixed weights on each phase.

With \(b=m\), the exact projection to \(m\) of a candidate
class requires
\[
 \max\big(0,\ m-l_1,\ D_a(k)-1+r_0-m\big)
       \ \le\
 \min\big(D_a(k)-1,\ m-l_0,\ D_a(k)-1+r_1-m\big).              \tag{13}
\]
An absent bound is simply omitted. Since all displayed
bounds are integers for integer \(m\), (13) is equivalent
to the existence of a valid integer offset, not merely
a real feasibility relaxation. Pairwise comparing the
lower to the upper bounds gives three kinds of inequalities.
With coefficient \(0\) in \(m\), a comparison is between
two cutoffs on the same side and with the same representative
(up to a fixed shift), or is \(0\le D_a(k)-1\).
The same tie rule thus decides all these zero-slope tests
on eventual phases, including offset strips whose width stays
bounded. With coefficient of absolute value \(1\) or \(2\)
there is an upper or lower integer bound for \(m\) obtained
by flooring or ceiling an explicit recurrence sequence
divided by that coefficient. Add \(T_k\le m\le T_{k+1}-1\).
The feasible lengths form one integer interval per surviving
event and tier. Its lower end is a maximum of finitely many
lower bounds, its upper end a minimum of upper bounds.
Both ends, divided by \(\lambda^k\), have limits
\(\underline x,\overline x\in\mathbb Q(\lambda)\) within
that phase, given by maxima and minima of (9) and of the
letter length limits after the same operations. We can discard
\(\underline x>\overline x\) eventually. For
\(\underline x<\overline x\) the integer interval is
nonempty for every sufficiently large \(k\) in that phase,
with scaled support approaching the whole limiting interval.
We call these *thick length intervals*. Those with
\(\underline x=\overline x\) can be left undecided for (2).

There is at least one thick length interval in each
phase: the integer tier has positive limiting width, and
it is covered by the finitely many events, so intervals
of width \(o(\lambda^k)\) alone would not suffice.
Over all thick length intervals, labeled by their fixed
weight \(\omega\), set
\[
       A_*=\max\ \omega\overline x,\qquad
       B_*=\min\ \omega\underline x.                         \tag{14}
\]
Every such endpoint is approached by actual lengths in
its interval, giving \(A_*\le A\) and \(B_*\ge B\).
We show why no undecided thin length event changes these
answers. The maximum and minimum cylinder frequencies
are both nonincreasing as functions of the word length:
for the maximum use that every longer cylinder is contained
in a shorter one; for the minimum extend a word attaining
the shorter minimum to a legal longer word. Take a sequence
approaching \(A\), pass to a fixed phase, and assume
\(m/\lambda^k\to x>0\). Choose \(x'<x\) arbitrarily close
to \(x\), in the same limiting tier, off the finitely many
scaled interval endpoints. If \(x=\alpha\) is the lower
endpoint, instead choose \(x'\) with
\(\lambda x'\) just below \(\lambda\alpha\) in the preceding
tier's scale, avoiding that phase's endpoints.
At \(m'=\lfloor x'\lambda^k\rfloor\), every actual
frequency is from a thick length interval for all large
\(k\), because thin intervals concentrate at the excluded
points. Monotonicity gives
\[
       m'M_{2m'+1}\ \ge\ (m'/m)\,mM_{2m+1}.
\]
The left side has limsup at most \(A_*\), including when
its tier is \(k-1\); the right side tends to
\((x'/x)A\). Letting \(x'\) approach \(x\) gives
\(A_*\ge A\). For \(B\) take a liminf sequence, choose
\(x'>x\) off the endpoints (using the next tier if
\(x=\lambda\alpha\)), and use
\(m'm_{2m'+1}\le(m'/m)\,m m_{2m+1}\).
Its left side has liminf at least \(B_*\), so
\(B_*\le B\). This proves (14) equals (2).
The positive finite palette and tier endpoints give
\(0<B\le A<\infty\). Using the known linearly recurrent
density theorem [FE] now proves part 3. Primitivity and
aperiodicity give linear recurrence, in the usual
upper return-gap convention; the same source also
supplies the uniformly short disjoint returns needed
for that density theorem.

## 6. Exact thin length intervals in an irreducible incidence field

Assume now that the incidence characteristic polynomial is
irreducible. This remains true after replacing \(M\) by any
power, because \(\mathbb Q(\lambda^v)=\mathbb Q(\lambda)\)
and the degree is the full matrix dimension.

Fix a period that includes all recurrence forcing phases.
On a progression of that period \(h\), (8) advances
the Parikh column by \(M^h p+b\), with constant integral
\(b\). Since \(M^h\) has irreducible characteristic polynomial
with a root \(>1\), it has no eigenvalue \(1\).
A rational fixed point of this affine map exists.
Subtracting it makes every such recurrence on a phase
a rational linear functional of powers of \(M^h\)
plus a rational constant. The same representation applies
to tier ends. All residues of the integer numerators
modulo \(2\) are eventually periodic by the finite state
recurrence modulo \(2\). Refine the phases to include
these periods, so that all floors or ceilings in (13)
are effected by fixed rational modifying constants.
This works also for negative numerators.

Two endpoint expressions on a fixed phase can then be
compared by a sequence of the form
\[
                    c+u (M^h)^j v                           \tag{15}
\]
with rational \(c,u,v\), for the refined \(h\).
When its leading coefficient at \((\lambda^h)^j\)
does not vanish, eventual domination is effective by
algebraic root bounds. When that coefficient is zero,
every homogeneous spectral coefficient is zero:
the eigenvalues of \(M^h\) are the distinct conjugates
of \(\lambda^h\), and the rational expression's spectral
coefficients are carried to one another by conjugation.
Thus (15) is the constant \(c\). In particular the full
ordering of all integer endpoint expressions, including
their shifts by one, is effectively constant for each
sufficiently large phase. There is no undecided
zero-width case under this assumption.

Sort the event endpoints after replacing the upper
endpoint of an integer interval by that endpoint plus
one. The consecutive intervals of this common refinement
carry exactly their actual set of frequency labels
\(\lambda^{-k}\omega\) and hence a fixed pair
\((\omega_-,\omega_+)\). Drop the genuinely empty intervals
using the exact eventual ordering. If an interval's scaled
endpoints tend to \(x_0,x_1\), the accumulation contribution
is the closed segment
\(\{x(\omega_-,\omega_+):x_0\le x\le x_1\}\):
its lattice mesh tends to zero for \(x_0<x_1\), and
when \(x_0=x_1\) its eventual nonemptiness supplies that
point. The finite union over phases gives part 4.
For the other incidence spectra part 3 makes no general
assertion of deciding all thin joint intervals.

## 7. A non-Pisot, nonuniform example

Take \(\sigma(a)=aab,\ \sigma(b)=abbbb\). Its incidence
matrix is \(M=\left(\begin{smallmatrix}2&1\\1&4\end{smallmatrix}\right)\),
with roots \(3+\sqrt2,3-\sqrt2\), both greater than \(1\).
It is primitive and aperiodic: its one-letter invariant
frequencies \(f_a=1-\sqrt2/2,\ f_b=\sqrt2/2\) are not
rational. Throughout let \(\lambda=3+\sqrt2\).
The other root rules out the Pisot case, and the
characteristic polynomial is irreducible. The level-one
cuts occur exactly at transitions \(b|a\).
The distance to the previous block symbol and next start
is at most \(5\), and the block length \(3\) or \(5\)
identifies its parent letter. So \(R=5\) suffices.
Writing \(D_a,D_b\) for the level lengths, \(D_b\) is
maximal and \(D_b(k+1)\ge4D_b(k)\); (3) gives
\(R_k\le 2D_b(k)\).
The ratio \(D_b(k)/D_a(k)\) stays between \(1\) and
\(1+\sqrt2\), by the recurrence
\(r\mapsto (1+4r)/(2+r)\).
Thus \(K=2,a_*=b,C=24\) satisfy (4).

For clarity the remaining calculation has entirely explicit
checkable inputs. Pair masses, in order \(aa,ab,ba,bb\),
are
\[
                 \lambda^{-1}(f_a,1,1,3f_b).
\]
There is one \(ba\) at each tile end and no other \(ba\);
counting the other three pairs inside the images gives the
formula. Distinct starting letters first share exactly
the \(a\) after substitution, then differ in the next
letter. On reversal they first share exactly the \(b\).
Thus for distinct right or left contexts whose common
suffix/prefix at level zero has \(u\) letters \(a\) and
\(v\) letters \(b\), the exact level cutoff is
\(uD_a(k)+vD_b(k)+S_a(k)\) on the right and
\(uD_a(k)+vD_b(k)+S_b(k)\) on the left, with
\[
  S_a(k)=\sum_{i<k} D_a(i)=\frac{3D_a(k)-D_b(k)-2}{2},
  \qquad
  S_b(k)=\sum_{i<k} D_b(i)=\frac{D_b(k)-D_a(k)}{2}.
\]
Here left means a common suffix, read from the central
letter backwards. For coincident side contexts all requested
lengths match. The Perron lengths are
\(\ell_a=1/2,\ell_b=(1+\sqrt2)/2\).

The exact routine in `check_nonpisot_critical.py` scans
the 125 legal ancestor contexts of length 49 from level-four
pair images, using these pair masses. For each representative
and its two lists it tests (13), using any expression
\((pD_a(k)+qD_b(k)+c)/2\) ordered by \(p+q(1+\sqrt2)\),
then by \(c\). A leading tie forces both \(p,q\) to match
since \(\sqrt2\) is irrational, so this gives the exact
eventual comparisons required for all same-slope tests.
Among 211 retained thick intervals, totaling ten distinct
weights, the maximizing upper endpoint and minimizing
lower endpoint in (14) give
\[
    A=\frac{9}{28}+\frac{15}{56}\sqrt2,\qquad
    B=\frac17-\frac5{56}\sqrt2.
\]
Inverting, the critical measures of the whole \(X\) are
\[
          \mathcal H_d^1(X)=-8+\frac{20}{3}\sqrt2,\qquad
          \mathcal P_{d,\mathrm{rad}}^1(X)=32+20\sqrt2 .
\]
The other checker independently enumerates full words
from exact pair masses at finite lengths for four systems,
including this one and a model with coincident letter images, and compares those frequency tables
with the offset sweep. It also checks the finite-excess
state transition against expanded prefixes and suffixes.

The fixed-window ancestral frequency relation is classical
[Fr98, Fr99]. The increments here are the compressed,
all-offset table for arbitrary primitive substitutions, its
continuous multiplicity profile, and the separation of thin
offsets from thin length events in the computable critical
measure formulas. The exact joint profile for irreducible
incidence is an additional use of rational conjugacy.

# Critical frequency envelopes in abstract numeration

We use two separate inputs: an ordered regular language for
representing indices, and a synchronized automaton for equality
of variable-length factors of a linearly recurrent word. These
inputs need not come from a positional numeral system. We prove
that their growth must be purely exponential and, in that case,
compute the exact joint frequency envelope on all sufficiently
large numeral-length tiers. The resulting critical Hausdorff
and packing masses are algebraic. A nonuniform application covers
primitive Pisot substitutions through regular Dumont–Thomas
arithmetic. The growth obstruction needs no addition automaton.

## 1. Setting and results

Let \(\mathscr L\subseteq\Sigma^*\) be an infinite regular
language over a finite ordered alphabet. Enumerate its words
first by length and then lexicographically, starting at index
zero. Write \(\operatorname{rep}(i)\) for its \(i\)-th word,
and put
\[
             U_k=\#\{w\in\mathscr L:|w|\le k\}.
\]
There is exactly one representation of each nonnegative integer.
A synchronous tuple is aligned at the right by padding its
representations on the left with a fresh symbol \(\#\).
Extra simultaneous padding is allowed, so there is exactly one
padded representation of an integer of length \(k\) whenever
its original code has length at most \(k\).

Let \(x=x_0x_1\ldots\) be an infinite word on a finite alphabet
generating an aperiodic linearly recurrent subshift \(X\).
In particular every legal word of length \(j\) occurs in every
legal block of length \(Kj\) for some fixed \(K\), and the shift
has no periodic points. We assume that the following relation,
on the left-padded representations of its three arguments,
is regular:
\[
 \mathrm{Eq}(i,l,j)\ \Longleftrightarrow\
      x_{i+t}=x_{l+t}\quad\text{for all }0\le t<j .           \tag{1}
\]
The automaton rejects nonrepresentations on any track. This is
a promise about the supplied equality automaton, not a claim
that equality can be inferred from every automatic presentation
of the letters. If only a minimally padded synchronous language
is supplied, add arbitrary leading simultaneous pads.

Let \(\mu\) be the invariant probability of \(X\); linear
recurrence gives unique ergodicity and uniform factor frequencies
[Du, Proposition 13 and Theorem 15]. Let \(m_j,M_j\) be the
minimum and maximum length-\(j\) factor frequencies. Use the
centered reciprocal prefix metric
\[
     d(x,y)=1/(1+\min\{|i|:x_i\ne y_i\}) \quad (x\ne y)
\]
on the two-sided shift, and \(d(x,x)=0\). Hausdorff measure uses
actual diameters; packing in this paper uses centered balls with
their radius as cost.

**Numeration theorem.** Necessarily the representation language
has pure exponential growth: there are an effectively computable
real algebraic integer \(\beta>1\), a period \(P\), and positive
\(c_0,\ldots,c_{P-1}\in\mathbb Q(\beta)\) with
\[
              U_k\sim c_{k\bmod P}\beta^k .                  \tag{2}
\]
In particular an exponential language with a positive polynomial
growth prefactor, and a purely polynomial-growth language, are
both impossible under (1).

On the promised inputs, a finite decoration of the digit-length
tiers gives the exact pair \((m_j,M_j)\). More precisely some
fixed padding length \(a\) and common period suffice so that for
each sufficiently large \(k\) in each length phase the odd
integers \(j\) with \(|\operatorname{rep}(j)|=k-a\) are partitioned
into finitely many intervals of odd integers. Each interval
carries a fixed positive pair \((c_-,c_+)\in\mathbb Q(\beta)^2\)
and
\[
                        (m_j,M_j)=\beta^{-k}(c_-,c_+).        \tag{3}
\]
Both integer endpoints are given by effectively computable linear
recurrences with integer coefficients on that phase. Their
ratios to \(\beta^k\) converge to explicitly computable elements
of \(\mathbb Q(\beta)\). Empty intervals are omitted. The same
procedure with no parity restriction gives an exact table for
all sufficiently large lengths. Neither the automaton sizes nor
the time to construct them are asserted to be polynomial.

Consequently the joint accumulation set of
\((n\,m_{2n+1},n\,M_{2n+1})\) is a computable finite union of
closed line segments, including possible singletons, with
endpoints over \(\mathbb Q(\beta)\). Its largest second
coordinate \(A\) and smallest first coordinate \(B\) give,
for every Borel \(E\subseteq X\),
\[
            \mathcal H_d^1(E)=\frac{\mu(E)}{A},\qquad
            \mathcal P_{d,\mathrm{rad}}^1(E)=\frac{\mu(E)}{B}. \tag{4}
\]
We use the fixed linearly recurrent cylinder-density theorem
[FE, §2] for this last step. That theorem needs no automata:
short disjoint shifts spread extreme cylinders to positive
measure, and ergodicity and cylinder covers give (4).
The new ingredient is the full frequency envelope in the
nonpositional encoding, together with the growth obstruction.

**Pisot consequence.** The theorem and algorithm apply to the
fixed point of any primitive aperiodic substitution whose
incidence characteristic polynomial is the minimal polynomial
of a Pisot number \(\beta\), in its Dumont–Thomas numeration
system. Here a Pisot number is a real algebraic integer \(>1\)
whose other conjugates have modulus less than one. This includes
genuinely nonuniform substitutions. The input automaton (1)
can be constructed rather than supplied in this application.

## 2. A regular count has a finite palette at its dominant scale

We first recall the relevant finite-matrix growth facts. From
a deterministic automaton for a regular language, deleting
inaccessible or noncoaccessible states, let \(A\) be the
nonnegative integer transition count matrix and \(f\) the
acceptance indicator. For a row \(e\) at the initial state,
the exact length-\(h\) count is \(eA^h f\), and counts of
length at most \(h\) are sums of these. The latter are also
a matrix-power count, for example
\[
        U_h=(e,0)\begin{pmatrix}A&f\\0&1\end{pmatrix}^{h}
                    \binom{f}{1}.
\]
Trim the augmented matrix against its actual initial and
accepting supports if necessary. The largest spectral radius
\(\beta\) of its strongly connected diagonal blocks is at
least one since the language is infinite. The eigenvalues
of modulus \(\beta\) are \(\beta\) times roots of unity:
on every irreducible nonnegative block this is the
Perron–Frobenius periodicity theorem, and block
upper triangular form preserves the eigenvalue list.
Choose \(P\) a common multiple of their periods. On each
residue class modulo \(P\), the exponential-polynomial
expansion thus gives
\[
                 U_h\sim c_{h\bmod P}\beta^h h^d .           \tag{5}
\]
Here \(d\) is the highest polynomial degree with positive
leading coefficient in any residue. Some coefficient is
positive: a block of radius \(\beta\) lies between an
accessible start and an accepting state, so its positive
Perron growth along a subsequence survives the count. The
leading coefficients are nonnegative by count positivity.
Since \(U_h\) is nondecreasing, a bounded delay compares
each residue with that subsequence, showing the same \(d\)
and positive leading coefficients on every residue.
For the infinite language, if \(\beta=1\) then \(d>0\).
All quantities are computable by finite graph operations and
algebraic linear algebra. We give the exact extraction
argument below; applying it to the augmented count matrix
also puts each \(c_r\) in \(\mathbb Q(\beta)\).

Read the automaton for (1) from the end opposite the pads,
by reversing and determinizing, so that padding symbols
come *after* the fixed low part of the \(i,j\) tracks.
Fix \(i,j\) and a common padded length \(k\) at least
the lengths of their codes. Let \(z\) be the row vector
counting all possible strings of length \(k\) on the \(l\)
track by their final state after this first part. Strings
on that track may include the padding symbol; at the
end, invalid padded representations are rejected.
Let \(M\) be the integer count matrix for one further
triple \((\#,d',\#)\), with \(d'\) running through the
alphabet of padded representations, and write \(f'\) for
the acceptance vector. After \(t\) further symbols,
\[
 \frac{zM^t f'}{U_{k+t}}
     =\frac{\#\{0\le l<U_{k+t}:\mathrm{Eq}(i,l,j)\}}{U_{k+t}} .
                                                               \tag{6}
\]
Every eligible \(l\) has exactly one padded string at this
length. In particular the numerator is not an unweighted
sum over multiple padded lengths. Its limit is the
occurrence frequency of the factor at \(i\), by uniform
factor frequencies. This step does not need simultaneous
base-\(\beta\) positional digits or any place-value formula.

We bound powers on the relevant part of \(M\), not on
arbitrary states of the complete equality automaton.
Start with states reached by some legal completely padded
pair \((i,j)\) and arbitrary word of the same length on
the first part of the \(l\) track. This state set is
computable by reachability in the product with the two
track-validity automata, using accepted complete \(i,j\)
tracks and unrestricted \(l\) at the stopping point.
Include their descendants under \(M\), and delete states
from which no accepting state is reachable under \(M\).
Deletion changes no count in (6). If \(s\) is a starting
state from a specific fixed prefix at length \(k\), then
\[
                   0\le(M^tf')_s\le U_{k+t}.
\]
Indeed all its accepted tail strings yield distinct
legally padded \(l\)'s for that fixed input. The same
bound up to a constant and fixed additional index offset
holds for each descendant: choose a fixed tail prefix
reaching it from \(s\), and use nonnegativity.
Finally for each retained state \(q\) choose a tail
of length \(b_q\) leading to acceptance. The number of
length-\(t\) paths to \(q\) is at most the number of
length-\(t+b_q\) accepting paths, by appending that fixed
tail. It follows that all the entries of \(M^t\) on this
retained graph are \(O(\beta^t(1+t)^d)\).
This coaccessibility step excludes even a larger spectral
radius hidden in unproductive branches.

The relevant \(M\) has spectral radius at most \(\beta\).
Enlarge \(P\) to a common multiple of the periods of
any diagonal blocks of \(M\) with radius \(\beta\).
For \(N=\beta^{-P}M^P\) its only possible eigenvalue of
modulus one is then \(1\); its Jordan blocks at \(1\)
have size at most \(d+1\) by the entrywise power bound.
Let \(\Pi\) be the projection onto the generalized
\(1\)-eigenspace along the image of \((N-I)^h\), with
\(h\) at least the matrix dimension. Both complementary
spaces are computed by rational linear algebra over
\(\mathbb Q(\beta)\). Binomial expansion on the first
space and exponential decay on the other give
\[
       v=\lim_{q\to\infty}(Pq)^{-d}\beta^{-Pq}M^{Pq}f'
          =\frac{(N-I)^d\Pi f'}{P^d d!}.
                                                              \tag{7}
\]
When there is no \(1\)-eigenspace the projection is zero.
This formula proves finite exact extraction even for
nonsemisimple growth and does not assume a stochastic
matrix. The vector \(v\) is nonnegative by the directed
counts. The same projection applied to the cumulative
count in (5), also allowing a fixed extra matrix power
for its length residue, proves the claimed field and
effectivity of the \(c_r\).

Combine (5)–(7) using \(t=Pq\). Since \(k\) is fixed
while the limit in \(t\) is taken, \(t^d/(k+t)^d\to1\).
Thus for the length-\(j\) word \(w\) at \(i\),
\[
                  \beta^k\mu([w])=\frac{zv}{c_{k\bmod P}} .
                                                              \tag{8}
\]
The use of one length subsequence is justified by the
ordinary natural frequency, not by an assumption that
arbitrary states have limits on every phase. In particular
every positive \(\beta^k\mu([w])\) is bounded below by
one common positive constant: the least positive
component of \(v\), divided by the largest \(c_r\).
Such a component exists, since legal words have positive
mass. The first-part path counts \(z\) are nonnegative
integers, so they cannot cancel.

## 3. Growth obstruction and exact label automata

For the obstruction take any prefix factor of length \(j\)
and \(i=0\). For all sufficiently large \(j\), set
\(k=|\operatorname{rep}(j)|\), which is also large
enough for the fixed code of zero. From the radix
enumeration
\[
                       U_{k-1}\le j<U_k .
\]
Linear recurrence and aperiodicity give
\(\mu([w])\le 2K/j\) (for instance [FE, §2]).
The left side of (8) is positive and at most
\(O(k^{-d})\) by (5), uniformly over length phases.
This contradicts its positive constant lower bound if
\(d>0\). Thus \(d=0\), and since the language is infinite
we have \(\beta>1\). This obstruction needs only the
automaton for (1) and not the ability to add two indices
inside the representation system. For instance
\(\{0,1\}^*2\{0,1\}^*\), with exactly one symbol \(2\),
has \(n2^{n-1}\) words of length \(n\) and total
\((n-1)2^n+1\) through length \(n\). In that presentation
no aperiodic linearly recurrent word has synchronized
factor equality. This example concerns (1), not a
blanket restriction on which individual letters can be
automatic in a polynomially decorated language.

We now construct (3). Every legal length-\(j\) word has
a representative with start \(i\le Kj\). From (2), a
constant \(a\) can be chosen so that all such indices fit
in \(k=a+|\operatorname{rep}(j)|\) digits for all \(j\ge1\),
absorbing finitely many small tiers. An explicit numeric
\(K\) need not be supplied for the effective algorithm:
one can enumerate \(a\) and test by a regular-language
emptiness test that every pair \((i,j)\), \(j\ge1\), has
an \(\mathrm{Eq}\)-equivalent representative \((i',j)\)
with \(|\operatorname{rep}(i')|\le a+|\operatorname{rep}(j)|\).
Length comparison with this fixed slack is a regular
condition on left-padded tracks. Quantification uses
ordinary regular-language projection and complementation
relative to valid representations; if a longer quantified
track controls the original length, remove any extra
simultaneous leading pads on the surviving tracks.
The existence argument proves termination under the promise.
All factors at starts with code length at most \(k\)
are legal, so there is no harm in keeping the entire
padded roster rather than asking \(i\le Kj\) in automata.

For such a pair, (2), \(j\ge U_{k-a-1}\) for large
tiers and \(\mu([w])\le2K/j\) bound
\(\beta^k\mu([w])\) by a fixed constant. Since (8) is
a nonnegative sum, all coordinates with \(v_s>0\)
have uniformly bounded true first-part counts.
Pick a cap larger than those counts. This cap is
effective even if the recurrence constant was only
promised: enumerate caps \(C\) and test that no valid
final pair (with exactly \(a\) extra pads on the length
track) has saturated count \(C\) in any positive-weight
state. This is a finite automaton test. The existence
bound proves termination. When computing these counts,
give zero weight to states outside the retained tail graph.
Count updates sum nonnegative integer path counts, so
componentwise truncation at \(C\) and retruncation gives
the exact truncated vector at every step. A coordinate
with zero tail weight may still contribute to another
coordinate during first-part counting, which is why
we keep all states of the equality automaton for this
first-part automaton. After it stops, only the positive
weights of (8) matter, and none is truncated on valid
inputs.

Adjoining \(k\bmod P\), there are now finitely many
explicit algebraic labels in (8), determined by a finite
automaton. Project away the start index. For each label,
recognize the set of lengths for which at least one factor
has that label. By regular Boolean operations obtain the
language for each joint minimum–maximum pair, requiring
both labels and excluding smaller or larger ones,
respectively. To restrict to odd lengths it suffices that
arithmetic progressions in genealogical rank are recognizable
in every abstract numeration system [LR, Theorem 4];
no addition automaton is needed here. One can also compute
rank mod two directly from the suffix-count matrices modulo
two, whose powers are eventually periodic.
Remove the fixed \(a\) pads and reverse if necessary to
read the canonical length word in lexicographic order.
Within a single code-length tier the ranks are a consecutive
range of integers. Both \(m_j\) and \(M_j\) are nonincreasing
as \(j\) increases: take prefixes for the maximum and a
legal extension of a minimizing word for the minimum.
Hence each simultaneous label class is an interval of
odd integers (or an interval of consecutive integers
without the parity restriction). This uses monotonicity
of the real frequencies in a tier, not merely regularity of
the numeral language.

## 4. Exact endpoints in rank, not positional value

For any regular language of canonical length words, the
lexicographically least or greatest accepted word of exact
length \(n\), if it exists, has an eventually periodic
finite template on each suitable length phase. Here are
the details that we need. For each \(h\), the set of DFA
states admitting an accepting suffix of length exactly
\(h\) is obtained from the preceding set by one-step
predecessor, so it is eventually periodic in \(h\).
Length feasibility at the start is therefore eventually
periodic. Greedily take the least or greatest usable
digit at each step, using the exact remaining-length
feasibility set. Until a fixed number of final digits
remain, this is deterministic evolution on a finite
state consisting of the DFA state and remaining length
modulo the feasibility period. For a fixed initial
length residue this evolves along an ultimately periodic
path. Refining the length residues by the path period
fixes the terminal short suffix. Thus on each feasible
refined phase the extremal canonical word is exactly
\[
                        u\,v^m\,w                           \tag{9}
\]
for fixed finite words \(u,v,w\), \(v\ne\epsilon\), and
\(m\) growing by one along the phase. This is the
exact-length construction of [FE, §4]; it is not just
the greedy lex endpoint of a space of infinite words.
Take the DFA product with the original numeral automaton
before applying it, so the numeral automaton's state
returns after each repeated copy of \(v\).

For a canonical word \(s=s_1\cdots s_n\), its
genealogical rank is \(U_{n-1}\) plus the number of
accepted words at length \(n\) lexicographically before
it. The latter is a sum over first differing positions:
if the numeral state just before position \(i\) is \(q\),
its contribution is
\[
 \sum_{\substack{d'<s_i\\q'=\delta(q,d')\ \text{defined}}}
                           (A^{\,n-i}f)_{q'},                \tag{10}
\]
with \(A,f\) for the numeral language. This is the
standard rank computation for an abstract numeration
system [LR, §4]. Apply it to (9).
The initial block \(u\) uses fixed rows of powers of
\(A\) at indices affine in \(m\); the final block \(w\)
uses fixed states and fixed exponents. Within successive
copies of \(v\), each position has the same numeral state
on every copy. Therefore their total is a fixed linear
combination of entries of the geometric sum
\[
                 \sum_{h=0}^{m-1} (A^{|v|})^h .
\]
The shorter-words term is also a matrix-power sequence
at affine indices. The upper triangular block matrix
with diagonal blocks \(A^{|v|},I\) and identity off-diagonal
has the displayed sum in its \(m\)-th power.
Cayley–Hamilton now gives an explicit integer-coefficient
linear recurrence for each rank endpoint as a function
of \(m\) (use a product of characteristic polynomials
for sums if needed). This proves exact recurrences for
the endpoints, not just their asymptotic approximations.
All initial values are effectively computed.

On the pure exponential branch, powers of the trim numeral
matrix are \(O(\beta^n)\) entrywise: fixed paths from the
start and to a final state compare each entry with an
appropriate length count bounded by \(U_h\).
After refining by its dominant spectral periods, its
normalized powers on each phase have limits over
\(\mathbb Q(\beta)\), by the same generalized projection
argument, now with \(d=0\). The shorter-words term has
a known limit from (2). The same conclusion for the
geometric sum follows either from its block matrix or
by summing the limiting geometric tail from the last
powers; exponential \(\beta>1\) dominates the additional
eigenvalue \(1\) from the block extension. Thus endpoint
rank divided by \(\beta^k\) has an effectively computable
limit in \(\mathbb Q(\beta)\) on refined phases. Algebraicity
of ultimately periodic abstract representations under
single-limit hypotheses is classical [RS, Proposition 3.1
and Theorem 3.1]; the rank-recurrence argument here also
retains the exact finite endpoints and uses their length
phases even when the original \(U_k/\beta^k\) oscillates.

For an interval of odd \(j\)'s in a tier labeled
\((c_-,c_+)\), \(j/\beta^k\) has spacing \(2/\beta^k\)
between its two rescaled endpoints. Therefore its full
limit interval is the closed interval between the two
endpoint limits (a singleton when they coincide). Since
\(n=(j-1)/2\), multiplying that interval by
\(\tfrac12(c_-,c_+)\) gives exactly its contribution
to the joint limit set. Take the finite union over all
labels and phases. This completes the envelope algorithm
and (4).

## 5. Nonuniform Pisot substitutions and the Tribonacci check

For a primitive substitution prolongable on an initial
letter, the Dumont–Thomas addressing automaton reads
the address of a position in the substitution iterates,
with the current letter as its output. A padded address
of length \(k\) is a path to a letter of the \(k\)-fold
image of the initial letter. Thus the number of legal
padded codes is the length of that image; equivalently,
order the canonical addresses in radix order and pad
with zeros. This identification and its sequence automaton
are in [CDCO, §1.2]. The growth is pure exponential by
primitivity. Theorem 1 of [CDCO] constructs synchronized
addition if the characteristic polynomial is the minimal
polynomial of a Pisot number. Their introductory
FactorEq formula then yields (1) using first-order
automata closure and the letter DFAO. Converting initial
zero pads to a fresh padding symbol on canonical codes
is a regular operation. If needed, pass to a positive
power to get a prolongable letter. This leaves the
language unchanged and the Pisot condition intact: a
Pisot number and any of its positive powers have the
same field, since the dominant conjugate's absolute
value is unique and hence it is the only conjugate that
can map to that power. Each embedding of the smaller
field has the same number of extensions, so the unique
lift of the dominant embedding gives equality of fields.
The other conjugates of the power still have modulus less
than one, and these conjugates and the dominant root are
exactly the eigenvalues of the powered incidence matrix.

For clarity, linear recurrence in this primitive setting
also has a direct proof. At each level the lengths of images
of different letters are within a fixed ratio by primitivity
and Perron growth. Choose the first level at which the
shortest image has length at least \(j\); the longest image
at that level is \(O(j)\) by minimality and the bounded
length of a one-step substitution. Every factor of length
\(j\) lies inside the image of an allowed adjacent pair at
this level. There is a fixed extra substitution power whose
image of each letter contains every allowed pair. Thus every
length-\(j\) factor appears in each block at the enlarged
level, all of length \(O(j)\). Every sufficiently long legal
interval contains one such block, giving linear recurrence
and therefore unique ergodicity [Du, Theorem 15]. This proves the consequence;
we do not assert synchronized addition for other
substitutions or for every regular numeral language.

For the Tribonacci word \(0\mapsto01,\ 1\mapsto02,\
2\mapsto0\), let \(\beta>1\) be the real root of
\(\beta^3=\beta^2+\beta+1\). We calculate the metric
constants independently of compiling the envelope
automata, using the known Arnoux–Rauzy factor frequency
algorithm of Wozny and Zamboni [WZ, §3].
The coding sequence (in their alphabet) is \(123123\ldots\).
Put \(J_s=|w_s|+1\), where \(w_s\) is the \(s\)-th
bispecial word and \(w_0\) is empty. At length \(J_s\)
the three occupied frequency labels in [WZ, (3.6)]
are
\[
              \{\beta^{-s-1},\beta^{-s-2},\beta^{-s-3}\}.
\]
Indeed these are the initial letter frequencies for \(s=0\)
by the incidence eigenvector. Each cyclic step subtracts
the other two from the largest and puts the new value
\(\beta^{-s-4}\) in its place, since
\(\beta^{-s-1}=\beta^{-s-2}+\beta^{-s-3}+\beta^{-s-4}\).
The fourth label has multiplicity zero at \(J_s\) and
positive multiplicity throughout \(J_s<j<J_{s+1}\).
The first three labels all remain occupied there: in
the additive frequency algorithm of [WZ, §3] the only
one with decreasing multiplicity is the selected
largest label. Its starting multiplicity is exactly
\(J_{s+1}-J_s\) by their Lemma 3.5, so it is still
positive at the last length before \(J_{s+1}\).
The minimum and maximum thus have precisely the claimed
two cases; no occurrence count estimate is used at a
thin endpoint.

The differences \(J_{s+1}-J_s=T_s\) have initial values
\(1,2,4\) and satisfy the Tribonacci recurrence. To see
this directly from the same lemma, at each cyclic step
the chosen multiplicity is added to both other
coordinates and it itself stays unchanged. The next
chosen coordinate was last chosen three steps earlier;
its current multiplicity is therefore the sum of the
three previous chosen ones. The initial multiplicities
are \((1,1,1)\). Hence \(J_s=1+\sum_{i<s}T_i\) with
\[
 \sum_{i\ge0}T_i z^i=\frac{1+z+z^2}{1-z-z^2-z^3},
 \qquad
 D=\lim_{s\to\infty}\frac{J_s}{\beta^s}
        =\frac{\beta^4}{(\beta-1)(\beta^2+2\beta+3)}.
\]
The limit uses the dominant simple pole at \(z=1/\beta\).
Modulo two the increments repeat \(1,0,0,1\), so there
are infinitely many odd \(J_s\). The lengths strictly
between \(J_s\) and \(J_{s+1}\) contain odd lengths within
two units of either boundary, and after rescaling
their odd-length mesh tends to zero.

The centered joint accumulation profile is thus the
segment and the isolated endpoint-label contribution
\[
 \left\{\tfrac{y}{2}(\beta^{-4},\beta^{-1})
                :D\le y\le D\beta\right\}
 \quad\cup\quad
 \left\{\tfrac{D}{2}(\beta^{-3},\beta^{-1})\right\}.
\]
The first coordinate is the minimum density, and the
second is the maximum. In particular \(A=D/2\) and
\(B=D/(2\beta^4)\). The total Hausdorff mass is \(2/D\)
and the total radius-packing mass is \(2\beta^4/D\)
in the normalization of §1. The factor-frequency algorithm
is [WZ]'s; only its use for this joint scaled profile
and these metric constants is claimed here.

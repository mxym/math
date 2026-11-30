# Diagram-weighted affine compression of signed interfaces

The [output-weighted certificate](FactorOutputWeightedMessages.md)
uses a nonnegative support adjoint to determine which signed
separator entries matter. Its first implementation builds all
the separator entries. Here one can instead certify a projection
onto a few affine readouts **without** constructing the dense
separator table, provided the source messages admit compact
ordered diagrams. The distinction is essential: the separator
may have unbounded width, but compact source diagrams are a
real restriction.

## 1. Fit and certify affine readouts directly

An algebraic decision diagram stores a function with a common
binary variable order, with integer terminals in this note.
Use the standard reduced form (identify equal nodes and omit
a test with equal children); see [Bahar et al., *Algebraic
Decision Diagrams and their Applications*](https://doi.org/10.1023/A:1008699807402).

Suppose an interface has \(m\) variables \(y\), nonnegative
integer support and support-adjoint functions \(U(y),W(y)\),
and a signed numerator function \(V(y)\) with
\(|V(y)|\le2^a U(y)\). The signed message is \(V/2^a\).
Supply explicit ordered diagrams on the **same** variable
order for those three functions. Let \(L:\mathbb F_2^m
\to\mathbb F_2^k\) be a supplied binary linear readout
(an affine offset just permutes the labels). For every
\(r\in\mathbb F_2^k\), compute
\[
 A_r=\sum_{Ly=r}W(y)U(y),\qquad
 B_r=\sum_{Ly=r}W(y)V(y).
\]
A two-root traversal computes each full vector. At a
variable \(i\) take both respective cofactors, use the
same root twice if it omits that variable, add their
suffix vectors, and translate the one-cofactor indices
by column \(L_i\). At all terminals return the product
in the zero entry. Memoize on (variable index, two
roots). Thus the work for \(A\), for example, is
\(O(m\,s_U s_W\,2^k)\) integer operations if the diagrams
have \(s_U,s_W\) nodes. The corresponding bound for \(B\)
substitutes \(s_V\) for \(s_U\). It is not a loop over
the \(2^m\) input assignments.

For a fixed output grid \(2^{-b}\), set \(c_r/2^b\) to
the nearest grid point to \(B_r/(2^a A_r)\), or zero if
\(A_r=0\). Its absolute value is at most one. The new
signed message is \(U(y)c_{Ly}/2^b\). A diagram for the
grid numerator \(c_{Ly}\) uses at most \(m2^k+2^k\)
nodes, using the running \(k\)-bit partial label as
state. Verify its local contribution to the **physical**
error by
\[
 |\Gamma|\,2^{-M-a-b}
       \sum_y W(y)|\,2^b V(y)-2^aU(y)c_{Ly}\,| ,
\]
where \(\Gamma2^{-M}\) is the physical scale of the
whole contraction. This is exactly the preceding
output-weighted bound, not pointwise uniform error.
A four-root memoized traversal computes the displayed
scalar in time polynomial in \(m\) and the four
diagram sizes. At a common terminal take the absolute
value then multiply by \(W\); at a variable add the
two cofactors, counting both cofactors of any skipped
bit. Unreachable states with \(W=0\) give zero.
The traversal need not materialize a new diagram for
the weighted absolute error. With the elementary bound
on its number of root tuples, all these steps have
polynomial bit complexity when the three input diagrams
have polynomial size, \(k=O(\log m)\), and coefficients
and precision have polynomial bit lengths. This
proves an effective conditional certificate even at
large separator width. It does not find useful readouts
or produce small source diagrams for arbitrary circuits.

## 2. Exact backwards support without dense separators

The support adjoints can themselves use diagrams.
At a bucket \(j\), whose eliminated variable is \(v\)
and separator is \(S_j\), a child \(i\) with scope \(S_i\)
receives the unsigned function
\[
 W_i(x_{S_i})
    =\!\!\sum_{x_{(S_j\cup\{v\})\setminus S_i}}
           W_j(x_{S_j})\,\prod_{\ell\ne i}U_\ell(x_{S_\ell}).
\]
The sum is over both assignments of each declared
variable even when some diagrams ignore it. Prefix and
suffix products avoid division by zero. This is exactly
the reverse derivative of the forward unsigned bucket
recurrence. At final scalar factors the adjoint is
the product of the other scalar envelopes. The replay
checks \(\sum_yW_j(y)U_j(y)=Z\) on every message.
Standard memoized diagram apply and marginalization
give one exact implementation. Combined with Section 1
this yields a signed approximation without requiring a
dense separator table at any stage, though the
intermediate diagrams may still be large.

In the four-width echo comparison, keep the same
factorization and order and intentionally reproduce the
**fixed-grid coordinate-prefix** policy of the preceding
note, not its variable-precision policy. Conditional
moments for candidates use diagram marginalization;
their absolute error uses direct scalar traversal.
The retained coefficient slot counts, physical error
certificates and estimates agree with the dense calculation
of that policy in all four circuits. On the 15-wire echo the
peak number of nodes reachable from a rounded support
/ adjoint / signed root triple is 23,723, but the
arena allocates 1,083,180 nodes in total, including
intermediate and cached nodes. The diagram version is
slower on these sizes; a small final message is not
a bound on the cost of constructing it.

## 3. A full-support 192-bit physical example

Use the [four-Hadamard work echo](FactorConditionalGaussianSigns.md)
with \(m=p+q\) work bits. The independent exposed flags
are \(r=6\) enable bits \(a\), an always-active uniform
word \(x\in\mathbb F_2^p\), and a payload \(z\in\mathbb F_2^q\).
For the first and third internal characters use
\[
       f(a,x,z)=(x,(\prod_i a_i)z).
\]
For the middle phase use \(H(u,v)=h(u)+g(v)\), where
\(h\) is a product of the odd and even parities of \(u\),
and \(g\) is the analogous product of two parities of
\(v\). Take \(p,q\) both even and at least two.
The characters and phase are controlled reversible
Boolean operations. As in the earlier full-support
fixture, the literal Hadamard scale \(2^m\) is paid
exactly by summing the fused first/third path and
enforcing the middle word \((u,v)=f(a,x,z)\).
No postselection is involved.

The weighted middle distribution is independently
uniform in \(u\) and has a point mass \(1-2^{-r}\) at
\(v=0\) plus a \(2^{-r}\) uniform tail in \(v\).
Its support is the **whole** \(m\)-bit cube. Retain the
two parities of \(u\) as the affine readouts, and use
signed ratio \((-1)^{h(u)}\). The exact weighted local
error of dropping \(g\) is \(2^{-r-1}=1/128\), within
the \(0.05\) target after paying the physical scale.
A uniform pointwise test for this coarsening would fail.
The resulting approximate physical return is \(1/2\);
the true return is \((1-2^{-r-1})/2\). The exact bound
is found by the source diagram traversal, whose inputs
are the simple nonnegative weight and the parity state
machine. On \(p=q=96\) the replay does not enumerate
\(2^{192}\) assignments: it allocates 2,930 diagram nodes
in this fit and checks the four coefficient choices
\((+1,+1,+1,-1)\). This remains a constructed example,
not complexity evidence for a generic dense circuit.

## Replay

Run `python3 verify_factor_diagram_affine_messages.py` in
the research directory in normal Python mode. It checks
96 small full contractions against the dense fixed-grid
method, 72 independent explicit affine moment/absolute
error cases, four large constant-readout and four large
two-readout fixtures, and the four six-layer gate
benchmarks. The `--quick` option skips the two larger
six-layer gate benchmarks. The main question is still
how to obtain compact source diagrams and readouts on
general BQP paths, not how to verify a given compact fit.

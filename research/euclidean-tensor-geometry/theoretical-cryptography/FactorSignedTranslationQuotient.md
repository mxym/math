# Signed translation quotients for the complete 15/16 readout

On the frozen 15-wire, 16-bank word, a common physical
[three-bank factorization](FactorTerminalSignedSum.md) ends in a
guarded reflection and a signed Boolean permutation. The signed
permutation contraction has exact translation symmetries, including
an **odd** spectator whose contributions must be subtracted, not
added. It can be evaluated with at most **256 address-function
evaluations** instead of 32,768. The state and amplitude products
are still dense. A separate two-bank shear compiler removes five
explicit Toffoli sweeps from the same complete calculation, but
does not robustly beat a matched grouped detector.

## 1. Signed orbit contraction and an exact maximality check

Write \(P|x\rangle=(-1)^{s(x)}|p(x)\rangle\) for an audited real
symmetric monomial, and \(D(x)=p(x)\oplus x\). A useful binary
subspace \(H\) satisfies, for all \(t\in H\),
\[
 D(x+t)=D(x),\qquad
 s(x+t)=s(x)+\ell(t)\quad\text{for every }x ,
\]
where \(\ell\) is linear. Then \(p\) maps cosets of \(H\) to cosets,
and each coset uses one address rule. For a coset representative
\(x\), calculate
\[
       (-1)^{s(x)}\sum_{t\in H}(-1)^{\ell(t)}
                               v[x+t]\,v[p(x)+t].
\]
If the induced involution pairs two different cosets, calculate the
subsum for just one and double it. If the coset is fixed, count it
once: \(p\) can still translate nontrivially **within** that coset.
Individual internal pairs can then be halved using the true
translation. These statements follow from the original quadratic
form with the coordinate labels partitioned into cosets, and from
the symmetry of \(P\), so they do not assume any symmetry of \(v\).

The largest such \(H\) is exactly computable from signed truth
tables of the displacement bits and the phase. For the Boolean
function \(f\), translating \((-1)^{f(x)}\) multiplies its Walsh
coefficient at \(a\) by \((-1)^{a\cdot t}\). Thus preserving a
displacement bit requires orthogonality to its entire nonzero Walsh
support. Allowing the phase to change by a constant instead
requires orthogonality to differences of two nonzero phase
frequencies. Collect these rows and take their common kernel over
\(\mathbb F_2\). If the actual Boolean maps involve only a bounded
window, only that window's truth tables are needed. This is a
maximality result within this translation-equivariance model, not
a lower bound on all address algorithms.

For the known residual readout \(R' P R'\) use the source after the
true \(R'\), and set
\[
\alpha=x_0+x_1x_{12},\qquad
r=x_{11}+\alpha x_{14},\qquad
f=x_4 r .
\]
All Boolean equations use XOR for addition. The original \(P\)
flips bits \(0,10,12\) with indicators \(x_1 f,x_6,f\);
its sign bit is \(x_7+x_2r\). The exact maximal group is
\[
        H_0=\langle e_3,e_5,e_7,e_8,e_9,e_{10},e_{13}\rangle,
        \qquad \ell(t)=t_7.
\]
The commuting spectator \(x_{10}\) is also a **target**: when the
quotient is fixed and \(x_6=1\), it pairs two internal addresses,
rather than leaving them separately fixed. The maximal group
has 128 members and 256 cosets. A smaller 64-member group
sometimes measures faster despite twice as many addresses.

## 2. Exact two-bank Toffoli transport

Number banks from zero. Before \(R'\), write banks 11 and 12 as
\(C_{11}T_{11}\) and \(C_{12}T_{12}\), their disjoint reflected
and Toffoli parts. Let \(T=T_{12}T_{11}\), in multiplication
order. Moving it to the detector gives
\[
       C_{12}T_{12}C_{11}T_{11}
       =T\,(T_{11}^{-1}C_{12}T_{11})C_{11}.
\]
Consequently we need no explicit state permutations for the five
Toffolis in those two banks, if the two transported reflections,
\(T^{-1}R'T\) and \(T^{-1}PT\) are compiled. There is no
enumerated table of \(2^{15}\) addresses.

The actual \(T_{11}\) flips \(x_4\) by \(x_2x_{12}\) and \(x_{10}\)
by \(x_1x_5\). The two reflected blocks of bank 12 originally
vary \((2,11)\) with guard 7 and \((1,6)\) with guard 8. After
transport their respective first toggle directions are
\(e_2+x_{12}e_4\) and \(e_1+x_5e_{10}\), with the second toggle
unchanged. Each true four-entry signed update still requires only
one orbit pass. \(T_{12}\) flips \(x_9,x_5,x_{12}\) by
\(x_4x_{10},x_0x_3,x_{13}x_{14}\), respectively. For the residual
block \(R'\), evaluate its new anchor as \(T^{-1}x\) from the
old anchor \(x\); after relabeling its two directions become
\[
     e_4+x_{10}e_9,\qquad e_{14}+x_{13}e_{12}+x_2x_{13}e_4
\]
in terms of the old anchor. This follows by applying \(T_{12}\)
then \(T_{11}\) to the four neighbors; no group of unrelated gates is
commuted.

The resulting signed permutation \(T^{-1}PT\) uses
\[
a=x_4+x_2x_{12},~w=x_{12}+x_{13}x_{14},~
r=x_{11}+(x_0+x_1w)x_{14},~ f=ar,~c=x_1x_3 f .
\]
Its flips in positions \(0,4,5,9,10,12\) are
\(x_1 f,x_2 f,c,ax_6,x_6+c,f\), and its sign is still \(x_7+x_2r\).
Its maximal group is now
\[
        H_1=\langle e_5,e_7,e_8,e_9,e_{10}\rangle,\qquad\ell(t)=t_7.
\]
There are 1,024 cosets. The lower translation dimension is part
of the cost of transporting the five gates. The algebra reduces
five explicit swap sweeps (ten full-bank traffic units in the
older proxy), not automatically five passes' worth of time.
A faster 16-member subgroup is also supplied in the timing code.

## 3. Actual precision and complete-call timing

The original 15/16 bias is
\(265563071560977371675/2361183241434822606848\), from the
independent integer Walsh reference. The exact identities above
preserve this rational. The benchmark's state amplitudes are
binary64-exact on the \(2^{-33}\) grid; relabeling cannot change
that bound. Rounding in products and additions at the detector is
bounded independently by \(2^{-37}\) in physical bias. Indeed
the sum of absolute paired products, with their symmetry weights,
is at most \(\|v\|^2\) by Cauchy–Schwarz, and each rounded product's
path to the sum has at most 32,769 roundings. In the code these
paths are shorter still because of the orbit sums. No rounded
reference or omitted norm tail is used. The separate verification
checks all 32,768 carried amplitudes before the dot against the
literal two banks and \(R'\) in the original chart.

One Xeon Platinum 8573C core, Node 24.22.3, 43 rotated measured
calls per method and process after 45 warmups. The same-call
comparison includes plan construction, initial state, every
local update and detector. Times are in ms. All methods below
use a 256 KiB main dense amplitude array, not an RSS measurement.

| Run | Previous detector, ungrouped | Original 64-member group | Original maximal group | Two-bank shear, 16-member group | Shear maximal group |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.183 | 1.084 | 1.104 | 1.068 | 1.135 |
| 2 | 1.229 | 1.114 | 1.090 | 1.081 | 1.147 |
| 3 | 1.170 | 1.079 | 1.097 | 1.081 | 1.095 |

This shows a modest consistent gain against the **ungrouped**
predecessor, not a consistent 10 percent gain or a robust advantage
of the shears over the original grouped reference. Full amplitude
storage and visits remain; fewer address-function evaluations are
not fewer amplitudes. Neither mechanism gives a 15/16 state-space
or general BQP complexity bound.

~~~sh
python -B verify_factor_signed_translation.py
node verify_factor_signed_translation.js --verify
node verify_factor_signed_translation.js --benchmark
~~~

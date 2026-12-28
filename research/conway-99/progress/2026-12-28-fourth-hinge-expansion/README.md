# Edge expansion forces unused square labels in the fourth rank-38 entry

Zhang, Yongxian

Let `D` denote the number of ordinary (unoriented) 016 axes. This is a necessary
condition for both fourth-entry supports, with or without an actual 228; no assumption is made about the remaining pure-red contact Q0.
On each of the 693 graph edges e let r be the number of through axes, u the
number of those axes using exactly two (rather than three) of the twelve
physical square labels at e, and n0 the number of labels used by no full
through-axis square. Let X be the edges with r>0; write n=|X|.

**Claim.** For each edge, u<=n0. More strongly, with h=n0-u on the active
edges, we have

    2 sum_{e in X} h(e) >= (18-2 sqrt(15)) n(693-n)/693.

In particular, if l<=n<=u' are integers then the following purely integral
linear constraint on the same global inventory is valid:

    5544 sum_{e in X} (n0(e)-u(e))
       >= 41 ((693-l-u') n + l u').

Do not include vacant edges' twelve empty labels in the bank on the left.
This is a necessary expansion bound, not a contradiction.

## Distinct wing labels at both ends

For an edge e=xy the 12 neighbors of x other than y and their unique common
neighbor correspond bijectively to the 12 physical square labels: any such z
is not adjacent to y and their other common neighbor supplies the fourth point,
which is an exclusive neighbor on the y side; uniqueness in both directions
gives the bijection. Orient through axes so that x is positive and y negative.
In the native 016 core each through axis contains three additional neighbors of
x. A three-square axis completes all three; a two-square axis completes two
and has a third, private wing tip. These statements hold at both ends. For
the square/edge table and scope see the [complete physical wing inventory](https://github.com/mxym/math/commit/f0fc250be3cc8b68905e53d13e9a0a5a317ac965).

The private tips at one end are all distinct: if another through axis contains
the same tip, the two axes agree at the centre and both tips of a common
two-edge star (the oriented signs are fixed by the centre). These three
agreements cannot be the opposition group of an acute pair: the established
19-type contact catalogue has at most two oppositions at every ordinary angle,
including the zero-angle orientation. Thus they must belong to its agreement
group. For overlap at least three the possibilities in this catalogue are
blue angle-one double opposition, red angle-two single opposition,
red angle-two double opposition, or angle four. The [blue double class](https://github.com/mxym/math/commit/cf237290642ad768c035abe9c514eb442471365d) and [red single class](https://github.com/mxym/math/commit/787c117fe4a8d8b24ad9db36c73544a5ed844ba0)
are impossible. In the double-red class both the
[one missing cross](https://github.com/mxym/math/commit/ea7aad9464fc72f19d88b0d096d295cbbb19f2b0) and the
[two missing crosses](https://github.com/mxym/math/commit/d5494747f6b090bd3fb2ce85d5a062084cb84fe5) are impossible. Its zero-missing-cross case and the angle-four case
both form a full square, including the **same** fourth point (the other common
neighbor of the two tips). In either case both axes complete the label; a
private tip cannot be present. This also forbids a private label of one
through-axis being a full label of another.

Thus precisely 12-n0+u distinct exclusive wing neighbors are used at a given
end, at most twelve. Their incident edges to that end are all active. Among
the twelve exclusive neighboring edges at each end of active e, at most
n0-u are vacant. In the graph T joining physical edges that share a point
but not a triangle, |boundary_T(X)| is therefore at most 2 sum_X h.

## Exact spectral gap of T

Let G be the putative strongly regular graph (99,14,1,2), with adjacency A.
Every edge is in one triangle, every vertex in seven. With ordinary unsigned
incidence matrices B (vertex/edge), C (triangle/edge) and U (vertex/triangle),
one has BB*=14I+A, CC*=3I, UU*=7I+A, BC*=2U, and
T=B*B-C*C-I. Its degree is 24. If Av=t v, put b=B*v,
c=C*U*v. On the span of b,c the action on these two generators has matrix

    [[13+t, 2(7+t)],[-2,-4]],

with characteristic polynomial s^2-(9+t)s-24. For t=3,-4, the two generators
are independent: their Gram determinant, after normalizing v, is
(7+t)(14-t)>0. For t=14 their span is the constant direction on edges.
These are all t: the strongly regular identity A^2=12I-A+2J gives the
two nontrivial eigenvalues 3,-4. On the orthogonal complement to all the
generated spaces, B vanishes, so the Rayleigh quotient of T is at most -1.
Therefore its largest nonconstant eigenvalue is exactly 6+2 sqrt(15).

Apply the Laplacian gap to 1_X-(n/693)1. Its squared norm is
n(693-n)/693 and its Laplacian form counts each edge of the cut once.
This proves the claimed inequality. Finally 18-2 sqrt(15)>41/4
since 31^2>64*15, and n(693-n)-((693-l-u')n+l u')=(n-l)(u'-n)>=0;
these prove the integral chord. `python -IB verify.py` checks all fixed
arithmetic, all integral n, and the overlap cases using a literal contact table.

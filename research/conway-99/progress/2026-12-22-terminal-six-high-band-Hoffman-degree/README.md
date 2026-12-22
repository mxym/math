# A bounded eleven-intersection degree near the top of the terminal six-family interval

Zhang, Yongxian

Use the terminal rank-38 six-family face and its chart coordinates \(H,Q,T,E,B\). On the slice \(H=0,\ Q=1,\ T=E=0,\ B\ge100229\), the four exact shell certificates give
\[
G_{014}=0,\qquad G_{123}\le112,\qquad 88\le G_{222}\le111 .
\]
In particular all counted 22-cocliques are actual and nonnative in the original lattice, because \(H=0\). On the same slice, the [previous exact integer tree](../2026-12-22-terminal-six-exact-tree-100260/README.md) gives \(B\le100260\). Inside that band the two exact 49-term certificates give
\[
G_{022}-3G_{222}\le-\frac{3881524415869211624679589}{2294620325239573123491775}<0,\qquad
G_{022}-4G_{222}\le-\frac{8638809432214669555426525}{91784813009582924939671}.
\]
These are whole-graph shell counts with their usual physical normalization; the neutral shells count both directions. The exact upper bound on \(G_{014}\) is strictly below 2 and this nonzero-neutral shell has even cardinality, so the first displayed bound is indeed zero. No assumption fixing the separate shared-zero flag \(G=0,1\) is made.

There is consequently at least one actual 22-coclique \(C\) with at most **two** actual 22-cocliques meeting it in eleven vertices. For an ordered pair \(C,C'\) meeting in eleven, subtract their indicator functions. The difference is a signed-unit neutral norm-22 field. The two exclusive eleven-site shores are read from the signs. The physical proof in [the eleven-intersection lemma](../2026-12-22-four-pairwise-eleven-cocliques/README.md) shows that the other 77 sites have exactly eleven zero-height sites: the first and second binomial moments are 110 and 44, and the eleven original shared vertices exhaust all the blind sites. The difference field therefore reads those shared vertices too. This is a directed injection, so the total number of directed eleven-intersection pairs is at most \(G_{022}<3G_{222}\). At least one actual block has degree \(\le2\) in this intersection graph; not every block has to.

The conclusion allows that same actual \(C\) to be used as the angle axis in the [partial-lattice calculation](../2026-12-22-rank38-quasi40-nonnative-Hoffman/README.md). It does not rule out any remaining \(B\) by itself.

## Exact replay

Use the public source verifier and the six original upstream inputs listed in the [terminal-six lower-tail envelope](../2026-12-22-terminal-six-low-tail-envelope/README.md), in that verifier's prescribed order: original atlas, station atlas, unrestricted side data, convex side data, stock side data, joint side data. All hashes and coordinate lifts are checked by the original source. The [full private-deck geometry](../2026-12-22-terminal-six-double-private-deck/README.md) supplies the two additional physically justified rows. Then run:

```sh
python3 shell-verify.py OLD ATLAS STATION UNRES CONVEX STOCK JOINT \
    G014hi.json.gz G123hi.json.gz G222.json.gz G222hi.json.gz
python3 verify.py OLD ATLAS STATION UNRES CONVEX STOCK JOINT tradeoffs.json
```

The first replay is standard-library rational arithmetic. The second uses exact python-flint if available, with a standard-library rational RREF fallback. It rebuilds the 156-coordinate projection and the literal stable-atlas \(G_{022}\) coefficient rather than treating an atlas slot as an observed shell count. Nothing numerical is used as a premise.

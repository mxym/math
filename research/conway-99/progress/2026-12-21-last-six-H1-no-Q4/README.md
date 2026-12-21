# Rank38 six-type H=1: Q=4 is excluded

Zhang, Yongxian

Use the scope and native field counts of the complete 137 ledger. In the \(H=1,Q=4\) branch, [the companion H1 exact integer table](H1-integer-ledger.md) gives \(T<1\); hence \(T=E=F=M=Q_{\mathrm{adj}}=0\), \(J_1=0\), and \(Q_0=4\). The exact coefficient identity below excludes this branch with no 337 population cutoff and no hypothesis on their negative triangles.

## Why the remaining unit137s cost at most six positive edges

A true unit137 \(g\) has 13 positive sites \(P\), 24 negatives, charge one and squared norm 37. The established general positive-edge cap is seven. If seven edges occur, put \(w=D_P-3g+\mathbf1\). Its charge is \(13-3-9=1\) and
\[
\|D_P\|^2=21\cdot13+2\cdot13^2-14\cdot7=513,\quad
g\cdot D_P=9\cdot13=117.
\]
Thus \(D_P-3g\) has square 144 and coordinate sum \(-110\); \(w\) has squared norm \(144-220+99=23\). The native condition is preserved. On \(P\) the new label is \(1-d_P\), on old zeros it is \(1-d_P\), and on old negatives it is \(4-d_P\). Each old negative has \(d_P=2+d_N\ge2\) from its station equation, so all new labels are at most two. In particular \(w\) is not a literal station (which has a \(+3\)), and the native123 classification makes it a genuine 123. This is impossible when \(T=0\).

The exact complete ledger gives \(U_{\rm rem}=Y-n-V_*=Y-W-s_Q\) remaining unit137s. The ordinary positive-edge budget uses seven per such field, so when \(T=0\) it admits the extra deficit \(U_{\rm rem}\ge Y-W-Q_0\). This rebate is disjoint from the previously charged edge deficit on the \(n\) singleton-double genuine236 inverse images: the unit137s used to price the auxiliary private flags are only a supply bound in that argument, not an existing deduction from their own edge totals. Thus use the rebate once in each complete positive-edge row.

## Exact replay

The contradiction is a nonnegative combination of 42 physical inequalities plus 97 signed equalities that evaluates to the negative constant on every one of the 143 coordinates. Exactly four general rare-ledger rows and one base survival row take the new rebate. No paired-\(Q\) estimate, no fixed actual Hoffman angle chart and no lower or upper bound on the 337 population is used. Use `verify.py` beside `H1-Q4-empty.json.gz` and the same six public upstream inputs as the H1 ledger. The compressed proof is 6,866 bytes, SHA-256 c9c434513a1422b0f7252569bd3514805d7e1adf67a0c04cc864edfd286915a8. Standard-library exact replay passed. Combined with [the separate \(Q\le4\) proof](../2026-12-21-last-six-H1-no-Q5/README.md) for \(H=1\), this gives \(Q\le3\) on that branch.

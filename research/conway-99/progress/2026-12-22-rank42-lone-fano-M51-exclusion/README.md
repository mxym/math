# A lone Fano line forces exactly 50 Hoffman cocliques on the rank-42 three-type face

Zhang, Yongxian

Assume Seidel rank 42, exactly one eligible neutral 014 line, and selected families contained in \(\{026,125,230\}\). The [public two-endpoint census](../2026-12-22-rank42-one-fano-rich/README.md) gave \(M=50\) or \(51\) eligible 22-cocliques. We exclude **\(M=51\)**. This leaves \(M=50\) and does not address the zero-Fano branch, other rank-42 supports, or the whole graph.

Let \(A,B\) be the two Fano endpoints, \(W=A\cap B\) their 15-point common set, \(F_A=A\setminus B,F_B=B\setminus A\) the signed shores, and \(R\) the 70 other sites. Write \(m=M-2\) for nonendpoint cocliques. Let \(e\) count overlap-one edges on them, \(t_A,t_B\) the Fano-rooted spread triangles through their respective shores, \(t=t_A+t_B\), and \(E_R=e-3t\) the edges whose sole intersection is in \(R\). We use the [physical overlap-one accounting](../2026-12-22-lone-fano-a1-339-inventory/README.md) and the [four-coclique cap per Fano flag](../2026-12-22-fano-flag-at-most-four/README.md).

## The centered Gram bound

After the \(W\) stations and the Fano line are removed from the real eigenspace, the coclique residuals \(w_i\) live in 28 dimensions and have Gram \(7(2I-A_1+(2/7)J)\). Here \(A_1\) is overlap-one adjacency. For \(P=I-J/m\), put \(H=2P-PA_1P\). Its nonzero spectrum equals that of the centered covariance \(T=7^{-1}\sum_i(w_i-\bar w)(w_i-\bar w)^{\mathsf T}\). If \(d_i\) are the degrees in \(A_1\), then
\[
s=\operatorname{tr}H=2(m-1)+2e/m,\qquad
\operatorname{tr}H^2=4(m-1)+8e/m+2e-(2/m)\sum_i d_i^2+4e^2/m^2
\le4(m-1)+8e/m+2e-4e^2/m^2.
\]
The residual Fano station span has dimension 12, and each \(w_i\) projects onto it with squared norm 4 (the [four-per-flag projection](../2026-12-22-fano-flag-at-most-four/README.md)). The trace \(\tau\) of the compression of \(T\) to this span is at most \(4m/7\). The complementary compression has dimension at most 16. The two compression Frobenius squares give a lower bound on \(\operatorname{tr}T^2\), so
\[
\operatorname{tr}T^2\ge\frac{\tau^2}{12}+\frac{(s-\tau)^2}{16}
\ge\frac{(4m/7)^2}{12}+\frac{(s-4m/7)^2}{16}.
\]
The second inequality holds because \(\tau\le4m/7\le12s/28\), below the minimizer of the quadratic. The exact integer scan gives \(e\ge92\) at \(m=48\), \(e\ge99\) at \(m=49\).

## The actual raw 339 demand

For an overlap-one edge \(C,D\) rooted in \(R\) or in \(F_B\), the field \(\mathbf1_C+\mathbf1_D+\mathbf1_A-\mathbf1\) is a genuine 339, zero throughout \(W\), with angles \((-2,5)\) against the two negative endpoint indicators. Its positives are two different sites in \(F_A\) and the unique \(C,D\) overlap, in \(R\) or \(F_B\). The map is injective on unordered edges by the earlier overlap-one proof: fixing the sum of two coclique indicators but replacing both terms would require cross-intersection row sums 23 from two terms each 1 or 8. The \(m\) positive-double literal fields contribute separately. This gives at least \(m+E_R+3t_B\) fields in the \((-2,5)\) stock. Translating by \(-r=-\mathbf1_A+\mathbf1_B\) bijects these two angled raw stocks: \(g\cdot r=7\), \(\|r\|^2=14\), and \(r\) vanishes on \(W\). Hence the \((-2,5)\) demand is at least \(m+E_R+3\max(t_A,t_B)\).

The weighted rooted-triangle counting from the earlier proof gives
\[
4E_R\ge m(t_A+t_B)-F_m(t_A)-F_m(t_B),
\quad F_m(s)=
\begin{cases}
36s & (s\le4),\\
144+(m-24)(s-4)&(4\le s\le8),\\
(m+12)s/2 &(s\ge8).
\end{cases}
\]
Combining with \(E_R\ge e-3(t_A+t_B)\) and \(3(t_A+t_B)\le2m\), the exact scan yields raw demand at least 122 for \(M=50\) and at least 130 for \(M=51\).

## Contradiction at 51 and replay

The [unchanged public two-axis generator](../2026-12-22-rank42-one-fano-rich/README.md) is reused; the adapter adds only the target \(K_{339}(-2,5)\), counting all raw fields at these angles, with no \(W\) restriction. Since \(9\cdot39-11\cdot3^2=252\equiv0\pmod7\), this target is a physical literal count, not divided by eight. Its equality for either axis order follows by the translation above. Twenty-two old nonnegative rows and \(M\ge51\) certify
\[
K_{339}(-2,5)\le170126699/1554857<110<130.
\]
Thus \(M=51\) is impossible. No rich-230 constraint is used in this dual. At \(M\ge50\), the analogous upper bound \(2822133200/19387449\) does not contradict the demand 122.

Run `python verify.py` for the two rational duals and the finite count tests. To rebuild the augmented source, extract the earlier `rank42-one-fano-rich.tar.gz` archive with its public `regenerate.py` and run `python regenerate.py /path/to/earlier/regenerate.py rebuilt.json` using python-flint and SymPy. Then run `python verify.py rebuilt.json /path/to/earlier/chart.json`. All original rows are compared byte-for-byte and no optimizer is used.
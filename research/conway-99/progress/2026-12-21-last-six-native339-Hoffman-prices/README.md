# Native Hoffman and extra 339 inventories on the rank-38 last-six face

Zhang, Yongxian

On the rank-38 face with selected support contained in \(\{016,020,125,127,226,337\}\), let \(H=C222\) count actual original-native Hoffman cocliques and \(L=C339-231-22H\) count native charge-three cost-39 fields beyond the literal triangle stations and Hoffman-plus-station fields. Let \(T=C123-99\) be the nonstation native unit123 count. Then
\[
\boxed{H\le3,\qquad L\ge64}.
\]
All statements are independent of the negative-triangle profiles of the 337 fields. These are necessary inventories, not an exclusion of rank 38 or a construction.

| Condition | Necessary result |
|---|---:|
| No additional condition | \(H\le3,\ L\ge64\) |
| \(H=0\) | \(L\ge75\) |
| \(H\le1\) | \(L\ge69\) |
| \(H=3\) | \(L\ge85\) |
| \(T\le25\) | \(L\ge65\) |
| \(T=0\) | \(L\ge87\) |

## Two prices in the same 138-coordinate system

Let \(I=C028-12T+2E\) count both orientations of native true 028s, with \(E=693\,\mathrm{atom770}\) the number of positive edges over the true native123s, and \(S_{\rm raw}=C236-693\). The two files [edge-prices.md](edge-prices.md) and [station-source.md](station-source.md) give the geometric price
\[
 C042\ \ge\ 140I-6R_u+2310H+10214+284T-106E ,
\]
where \(R_u\) is the positive-edge inventory over **true** native028 marks only. All five physical stocks used here are disjoint: the old opposite-sign nonedge lift, the two Hoffman families (together \(2310H\)), the exact triple-coordinate family (\(8316+152T\)), the signed unit triangle-pair family (at least 1,898), and the new doubly positive-double native123 transfer (\(132T-106E\)). The count of the signed unit triangle pairs is a physical existence count even without a hypothesis on negative triangles; only their interpretation as forbidden difference directions has that additional hypothesis.

The two proved edge prices are \(R_u\le3S_{\rm raw}+3L-54T-3E\) and \(R_u\le3S_{\rm raw}-47T-2E\). Use both to obtain the two nonnegative vectors in the verifier:
\[
\begin{split}
 C042-140I+18S_{\rm raw}+18L-608T+88E-2310H-10214&\ \ge0,\\
 C042-140I+18S_{\rm raw}-566T+94E-2310H-10214&\ \ge0.
\end{split}
\]

## Exact replay

In the [canonical 138-coordinate station atlas](../2026-12-21-rank38-five-support-54/README.md), the two rows above, the usual face absences, the [unit028 floor \(I\ge790\)](../2026-12-21-last-six-native28-unit/README.md), [graph-wide \(G337\ge97150\)](../2026-12-21-rank38-last-six-337-high-joint/README.md), \(G014\le4\) (the original-site Fano-four cap in the absence of 024/230), \(E\ge0\), and \(C236-693\ge0\) (the distinct literal adjacent station pairs) suffice. The remaining rows are the established nonnegative atlas rows. The checker reconstructs \(C042,C236\) by their station bins, using the same raw count normalization as [the \(L=0\) replay](../2026-12-21-last-six-empty339-exclusion/README.md).

Run the standard-library-only replay:
\[
\texttt{python3 verify.py /path/to/rank38-135040-transfer-reduced.json.gz}
\]
Put \(\texttt{atom-index.json.gz}\) next to the matrix, or supply it as a second path. The input hashes are respectively \(\texttt{e1b9bbe6817d7f35c3af9c06ca3fabb59b397ceffc8d4921c28d6915e58f76a5}\) and \(\texttt{451e82aa13bba491dbf673dd2af61c13caaa0e658ac9312c3d59cc3fa9cf3431}\).

Each certificate in [certificate.json](certificate.json) proves its rational bound by verifying all 138 coordinates exactly. The unconditional upper bound on \(H\) is \(36842409353/9358255808<4\). The two exhaustive integral cases give \(L\ge20513332379/323881782>63\) for \(H\le2\), and \(L\ge26777204977/317090564>84\) for \(H\ge3\), implying \(L\ge64\). The certificate for \(H=0\) uses the valid branch row \(-H\ge0\); the one for \(T=0\) uses \(-T\ge0\). None requires a negative-triangle assumption.

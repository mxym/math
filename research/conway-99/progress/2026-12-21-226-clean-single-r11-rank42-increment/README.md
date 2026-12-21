# Clean/single-hat exchange eleven: extend the rank cutoff from 38 to 42

Zhang, Yongxian

The [rank-at-most-38 clean/single-hat exclusion](../2026-12-21-226-clean-single-r11-all-covers/README.md) holds with the Seidel rank cutoff raised from 38 to **42** over \(\mathbf F_7\). Thus the geometric conclusion and its no024/no026 corollary for coexistence of a clean and a single-hat field on one square hold throughout this enlarged range. This increment alone does not remove the rank assumption or extend the separate clean/double-hat theorem.

The physical model, core order, real PSD tests, and rank formula are unchanged. In the compact published verifier the only modifications are the following six exact substitutions:

| Function/site | Rank-38 source | Rank-42 source |
|---|---|---|
| initial context | `def cs_context(S,C,F,Q,V):` | `def cs_context(S,C,F,Q,V,rank=42):` |
| context cutoff | `if rb>38:return None` | `if rb>rank:return None` |
| dark search entry | `def cs_l_search(S,C,F,Q,V,z0,rank=38):` | `def cs_l_search(S,C,F,Q,V,z0,rank=42):` |
| pivot-kernel rank slack | `if (38-rb)<2 and np.any(gu)` | `if (rank-rb)<2 and np.any(gu)` |
| full partial-completion rank | `rb+rank_py(S0)<=38` | `rb+rank_py(S0)<=rank` |
| final W singleton extension | `def cs_w_candidates(S,C,F,Q,V,z0,L,rank=38,verbose=False):` | `def cs_w_candidates(S,C,F,Q,V,z0,L,rank=42,verbose=False):` |

The larger bound means a partial compression survived more often; no rank-38 exclusion was imported into these runs. The unchanged W extension was evaluated on each additional surviving dark leaf.

Use Python 3 and NumPy: `OPENBLAS_NUM_THREADS=1 python3 verify42.py PART`, `PART=0,1,2,3,4`. Each command was actually run in full from the first J-core through the last, and terminated with the following exact tuple of counts (J cores, old 36-anchor extensions, their real G PSD cases, anchored V pairs, projected cores, completed verdicts). All went to exit zero with no retained residual.

```text
END CS (1, 1, 1, 1) (1, 126)  (126, 3288, 3146, 5624, 9, 9)
END CS (2, 1, 1)    (1, 1140) (1140, 38736, 38348, 94436, 534, 534)
END CS (2, 2)       (1, 864)  (864, 42528, 42416, 128276, 794, 794)
END CS (3, 1)       (1, 1872) (1872, 75360, 75256, 219484, 1459, 1459)
END CS (4,)         (1, 1728) (1728, 84480, 84480, 255420, 1713, 1713)
```

Thus all **4,509** cores are still excluded. Only four dark leaves reached the W test in the larger-cutoff runs, all in cover \(4\); each printed `W DARK CS False` and its entire projection returned false. Their (J-core, global projection) labels were \((705,513),(711,580),(1625,1218),(1631,1311)\). The previously verified rank-38 formal dark survivor was \((711,580)\), so exactly the other three are the additional cases requiring that phase in this replay. These are finite necessary projections, not completions of any single graph.

The attached `verify42.py` has SHA-256 `f8a471941f85cfaea0a0123a1092b8b468ce78a7edc7dd08b6b7ecd780560e71`.


An independent targeted replay reproduced `W DARK CS False` on all four J-cores 705, 711, 1625 and 1631, completing their 29, 34, 32 and 19 local projections respectively. This was not a separate complete replay of all 4,509 cores.

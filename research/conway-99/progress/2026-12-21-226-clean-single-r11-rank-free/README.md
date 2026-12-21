# Clean/single-hat \(\boldsymbol{226}\) cannot coexist: rank-free replay of exchange eleven

Zhang, Yongxian

The [physical clean/single-hat exchange-eleven exclusion](../2026-12-21-226-clean-single-r11-all-covers/README.md) holds for every putative \(\operatorname{srg}(99,14,1,2)\), with **no \(\mathbf F_7\) rank bound**. Thus in the absence of true \(024,026\), a clean and a single-negative-hat \(226\) cannot have the same positive pair: the prior common-pair reduction leaves only exchange eleven, and the present replay excludes it. They also cannot occupy opposite diagonals of a single square: reflect the clean field to the opposite diagonal by the prior clean reflection theorem and apply the same-pair result. This is not a rank-free exclusion of clean/double-hat coexistence.

## Exact source change and rank audit

Starting with the [rank-at-most-42 verifier](../2026-12-21-226-clean-single-r11-rank42-increment/README.md), change all three occurrences of `rank=42` to `rank=99` in the function defaults of \(\texttt{cs_context}\), \(\texttt{cs_l_search}\), and \(\texttt{cs_w_candidates}\). The attached \(\texttt{verify_rank_free.py}\) is this source verbatim. In particular, the old rank cutoff has not been imported in a case generator; all five covers begin at their first J-core and execute geometry from scratch.

Here are all uses of this parameter.

* The context tests \(\texttt{rb>rank}\) for its \(41\times41\) compressed matrix, so this cannot reject.
* The dark search condition \(\texttt{(rank-rb)<2}\) cannot hold, since \(\texttt{rb}\le41\). Its second modular check is \(\texttt{rb+rank_py(S0)<=rank}\); the kernel dimension in \(\texttt{S0}\) is \(41-\texttt{rb}\), and there are at most five additional singleton marks. This checked rank is at most \(46\).
* The W-extension tests \(\texttt{r>rank}\) and then, for a singleton, either \(\texttt{r+2>rank}\) or \(\texttt{r+bool(...)>rank}\). Its matrix has order \(43+2=45\) before the singleton, so none of the tests can reject.

Modulo-seven calculations are still present in the file only to evaluate the inequalities above. The real dimension \(44\) used in an exact Gram test is the multiplicity of eigenvalue \(-4\) of the ordinary adjacency matrix, for **any** graph with these parameters; it is not a cutoff on modular rank. The Gram PSD, real-rank, local codegree, dark-footprint and W-link tests are unchanged.

## Full runs

Use Python 3 with NumPy. Run \(\texttt{OPENBLAS_NUM_THREADS=1 python3 verify_rank_free.py PART}\) for each part \(0,1,2,3,4\). The five completed runs had these exact terminal lines, each with exit status zero and no residual.

~~~text
END CS (1, 1, 1, 1) (1, 126)  (126, 3288, 3146, 5624, 9, 9)
END CS (2, 1, 1)    (1, 1140) (1140, 38736, 38348, 94436, 534, 534)
END CS (2, 2)       (1, 864)  (864, 42528, 42416, 128276, 794, 794)
END CS (3, 1)       (1, 1872) (1872, 75360, 75256, 219484, 1459, 1459)
END CS (4,)         (1, 1728) (1728, 84480, 84480, 255420, 1713, 1713)
~~~

A terminal tuple records J-core count, old 36-anchor extensions, real-G survivals at that phase, anchored V pairs, projected cores, and completed verdicts. Across the five covers all **4,509** projected cores are rejected. No additional W-trigger occurs relative to the cutoff-42 replay: the W passes again arise in cover \(4\) at J-core/global-projection labels \((705,513),(711,580),(1625,1218),(1631,1311)\), every one printing `W DARK CS False.` To independently spot-check these four passes without traversing the other J-cores, run for each \(j\in\{705,711,1625,1631\}\)
~~~bash
OPENBLAS_NUM_THREADS=1 python3 verify_rank_free.py 4 1 1000000000 1 "$j" "$j" "$j"
~~~
A restricted run numbers its projections locally. For example, J-core \(1631\) prints its W rejection at local projection \(12\) of \(19\), and closes all \(19\).

The attached source has SHA-256 \(\texttt{5cf220089c395ae05fc1ca9599dfb8340039c8669b7c03290aec8419c099e829}\).

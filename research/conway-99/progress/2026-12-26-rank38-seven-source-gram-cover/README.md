# Seven native 123 fields: exact covering catalogues at centered ranks five and six

Zhang, Yongxian

Rank 38, fourth entry with no genuine 018, 026 or 125, on either no-125 support. Set N=7, the number of actual original native 123 fields of charge +1 (coordinate sum −11, squared norm 23), excluding the ordinary stations. The [published N≥5 zero-illumination/locked-edge theorem](https://github.com/mxym/math/commit/d8af5c47af2f08891b078eee1e92353bba8c3058) makes all seven orthogonal to every 016. All graph stations have strictly positive 016-degree: D≥404 and the [root-deficit propagation](https://github.com/mxym/math/commit/7022c69dddd7f7717e75f0c303fa6478d654668b) give s_p<70. Thus no ordinary station is in this dark centered span.

Let r be the real dimension of the span of the seven centered fields Y+1/9. At the respective bounds r≤7,6,5,4, the complete **necessary catalogue** has 143,742, 1,241, 17, and 0 nonisomorphic seven-field Gram matrices. Each of the two data files includes exactly one representative per class under the indicated cap. No candidate is claimed to be a graph. This reduces the source geometry and is suitable as input to independent physical-site or edge counts.

The proof and finite algorithm are those of the [eight-source Gram cover](https://github.com/mxym/math/commit/cc59653213ca520eae2b041a6c5f525ed0eebf9f), with the following exact change: the list exhausts seven, not eight, physical fields. Whenever an integral charge-one norm-23 sum is forced but is not yet one of the fields already present, extend the list or reject if the seventh place was already used. The same ordinary products −5,2,9, the absence of native 014/Hoffman 022, the positive actual 016 degree, and every integer-translated small-sum test apply. Completeness is by successively adjoining one actual missing field to a closed list. A true configuration never fails any closure test, nor can a real eighth field be forced. Isomorphism checks compare the full ternary code with only permutation-invariant color sorting. Fraction-free elimination tests exact positive semidefiniteness and real rank. No last-step modular screen is needed.

For r≤6, exactly one chart has no high (+9) pair. In 317 cases the graph of high pairs has matching number two and in 923 it has matching number three. Exactly four charts have no low (−5) pair; all four have centered rank six. With the source order of the supplied representatives these are:
```
111111222122211222111
111211222122211222211
111221222122221222211
111222222222221222211
```
In each of the 17 charts at r≤5 the high pairs contain a three-edge matching. Each input line uses the lower triangle i=1,…,6 and j=0,…,i−1; digits 0/1/2 mean −5/2/9.

Reproduction with a standard C++17 compiler, from this directory:
```
c++ -O3 -std=c++17 verify.cpp -o /tmp/conway-seven-grams
/tmp/conway-seven-grams
```
No solver, network, or external catalogue is required. Both data files are checked against freshly generated complete canonical code sets, not trusted as search input.


The independent cold replay passed, both catalogue hashes matched, and the exact 17 canonical codes in `charts5.txt` equal the keys of the [independent strict physical site prices](https://github.com/mxym/math/commit/bdd996f6ff837b6965e907dcaac81c7275ab77f7). Together these give a full exclusion of N=7 at centered rank at most five, not the whole seven-field layer.

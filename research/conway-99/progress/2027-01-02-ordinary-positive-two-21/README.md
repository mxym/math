# No twenty-two coherently acute ordinary fields

Zhang, Yongxian. In an SRG(99,14,1,2), in any modular rank and with any palette, a family of distinct ordinary 016 axes with orientations giving product +2 for every pair has size **at most 21**. In particular each real coherent residue bucket of the rank-42 calculation has size at most 21.

It suffices to consider exactly 22 fields. By the [all-rank physical no-light theorem](../2027-01-02-all-rank-ordinary-no-light-pair/README.md), their signs agree at each occupied site: a repeated sign cell would give either a full heavy square (product of magnitude four) or only the two sites in that cell; without any repeated cell a product +2 requires both positive-product cells and no opposition. For the oriented sum s and multiplicity m we have s(x)=±m(x). Thus Σm=352 and Σm²=22·16+2·22·21=1276. This is the least squared sum for 99 integers of sum 352; it requires 44 threes and 55 fours. In particular all sites are occupied.

Put e(x)=sign(s(x)), h(x)=m(x)−3, and L=Σe. The number L is odd. Since Σs=0, the signed sum on the 55 high sites is −3L, and the signed sum on the 44 low sites is 4L; hence |L|≤11.

For a site x let d count its neighbours with sign opposite to e(x); b and c count the high neighbours with opposite and equal sign respectively. Multiplying the equation As=−4s at x by −e(x) gives
~~~
6d+b−c = 54+4h(x),    0≤b≤d,    0≤c≤14−d.
~~~
Therefore d=8 or 9 at a low site, and d=9 or 10 at a high site. Write u=(A+4I)e/2, so u(x)=e(x)(9−d). Its only nonzeros are e at exceptional low sites and −e at exceptional high sites. As u is orthogonal to s in the minus-four eigenspace, the two exceptional populations are 4t and 3t for an integer t≥0. In particular u·u=7t and e·u=t.

The SRG identity A²=12I−A+2J yields (A+4I)²=7(A+4I)+2J. Taking its quadratic form on e yields
~~~
28t = 14t + 2L².
~~~
As L is odd and |L|≤11, this forces |L|=7 and t=7. But the row sum of A+4I is 18, hence |Σu|=9|L|=63, while u has just 7t=49 nonzero entries of magnitude one. Contradiction.

Run `python3 -IB verify.py` to check the small integer quantities; the proof does not require computation.

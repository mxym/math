# No zero site sees all four positives of a genuine 230

Zhang, Yongxian

For **any** genuine 230 w in any rank, not only those with an actual 016 root, every zero site sees at most three of its four positives P. There is at most one zero site seeing three; if it exists, the four positives are independent, at least two and at most three negatives are isolated in their negative shore, there is at most one degree-three negative, and there is no degree-four negative. Moreover such a three-positive zero must itself be adjacent to at least two of the isolated negatives. This is a necessary condition and does not claim that a three-positive zero occurs.

Write U=P∩N(x), s=|U| at a zero x, and write d_P(p) for positive degree at positive p. At x, (A+4I)w=−4 shows that 4+s neighbours are negative. For each p∈P the number of common neighbours of x and p is 2−[p∈U], and exactly |N_P(p)∩U| of those are positive. Hence the number of incidences between the negative neighbours of x and all four positive points is at most
```
8−s−Σ_{p∈U}d_P(p).
```
Each of those 4+s negative neighbours contributes exactly its own positive degree k to these incidences, and that equals its degree in the negative shore. In particular at least 2s−4+Σ_{p∈U}d_P(p) of the negative neighbours of x must be isolated when this number is positive.

For one w abbreviate the negative degree counts by i_k, the number of positive edges by j, and write z=Σ_{w(x)=0}binom(|N(x)∩P|,2). Use the [whole-negative incidence identity](https://github.com/mxym/math/commit/80f34013c2a1bb9c39027829cb43a9301afbc7e6):
```
i0+i3+3i4=6−3j−z.
```
A four-positive zero gives z≥6, hence i0=0, although the incidence bound requires at least four adjacent isolated negatives. This contradiction proves Z4=0 even for unrooted w. A three-positive zero gives z≥3 while forcing i0≥2. Two such zeros give z≥6, impossible. A single one gives j=0, 2≤i0≤3, i3≤1 and i4=0, as claimed. A related direct consequence useful in the zero-isolate case: if i0=0 and a zero x sees exactly two positives, then neither of those two has a positive partner, all six of its negative neighbours have k=1, and all available x,p codegrees are met by negatives after the known positive contributions. Thus no zero neighbour of x sees any positive.

Run `python3 -IB zero_cap.py [rooted_population.json]`; the optional argument applies these all-field obligations to the complete [single-field population table](https://github.com/mxym/math/commit/1b2bf664be89e4b9047cccfbb0303ac5eef51a0c). Its previous superlist remains correct; this cut only removes rows and does not assert realizability.


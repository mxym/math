# A tight 125 and any other 125 cannot share a clean square at distance 20 with six common positives

Zhang, Yongxian

In an SRG(99,14,1,2), write B(f) for the set of distinct physical positive diagonals of a genuine 125 whose two common neighbors are negative and at least one is isolated on the negative shore. A tight f has exactly two such keys. Suppose f is tight, g is **any** genuine 125, and some Q belongs to both B(f) and B(g). If their positive shores share six vertices, then **the squared distance is not 20**, at every rank. The clean gate of Q may switch between the two sources. The second source is not assumed tight. This does not assert the remaining 020 distances are impossible.

### The neutral field forces its blind, high and signed sites

For a genuine 125, Af=−4f−2, with seven positive and eighteen negative sites. Write I,J for the two signed shores of a prospective F=f−g, a neutral of square 20. It is signed-unit: at any doubled site the norm after subtracting the suitably signed station vector d_x=(3I−A)e_x is at most 20+23−28=15, below the physical charge-one minimum 21 (either sign). Thus |I|=|J|=10 with no crossed opposite signs between f and g. More generally write t for the number of f-positives on I; there are 10−t f-negatives on J, 7−t common positives K and 8+t common negatives M. In our case t=1; write u for the f-only positive, v for the g-only positive, and D=J minus v, the nine f-only negatives. K is independent by the all-rank [common-positive inequality](https://github.com/mxym/math/commit/cc258a4f876ac10a7714dcfbf5b8183433e0068c): for k=6 any internal edge forces squared distance ≤16.

On each shore of F write e for its internal edge count (the counts agree). Each exterior station has equal height z into the two shores. The neutral equation on I,J gives opposite degree 4 plus internal degree; hence the 79 exterior stations have total height 100−4e and total binomial second moment 30−9e−Σ binom(d_same,2), by subtracting the within-shore and opposite-shore witnesses from the 90−e pair budget on I. Consequently, with b the number of exterior blind sites,
```
b + sum_{z>=3} binom(z−1,2) = 9−5e−Σ binom(d_same,2).
```
In particular e<=1. Let T be the sum of z f on exterior stations. Summing Af on I gives
```
T = 20−8t + d_J(D)−d_I(I∩supp(f+)).
```
Here D has size 10−t in the general formula, and the d terms are sums of same-shore degrees. Since z≤2+(z−2)_+ and z≥1−1_blind,
```
T <= 2|K|−|M| + b + sum_{z>=3}(z−2) <=15−3t−5e.
```
For t=1 and e=1, the lower bound 12−1 and upper 7 conflict. Thus e=0 and equality must hold in every term. All blind sites lie in M, every site of height three lies in K, there is no higher height, every K site has height 2 or 3 and each M site height 0 or 1. There are 9−b height-three sites. For an exterior station x of height z, A²=12I−A+2J gives total neighboring exterior heights 20−5z, and exterior degree 14−2z. Consequently
```
# blind neighbors of x = 3z−6 + sum_{exterior neighbors y with z_y>=2}(z_y−1).
```
Each height-three positive therefore sees ≥3 blind sites. The negative graph of tight f is a matching, so every blind negative sees at most three positive vertices of f, necessarily in K. Double counting gives b>=5.

Let a,a' be the numbers of positive edges of f,g: the common six K are independent and each positive shore is a matching, so each count is 0 or 1. Put j=e(M), δ=1_{u adjacent v}, and l=e(D,M)=3+a−j using e(N(f))=3+a. Count edges K to J in two ways. D has 18+l positive neighbors counted with incidences and its u-neighbors number 4−δ. The v-to-K contribution is a'. Thus Σ_K z=14+l+δ+a'=21−b, or **b=4−a−a'+j−δ**.

### Complete named-graph check: the other source is not classified

Use only the [371 possible tight f support boards](https://github.com/mxym/math/commit/a1d999945f4bd822344d43b48acd5a5604e5e785), 18/45/308 at a=0/1/2. On each choose u, a nine-element independent subset D of the f-negative shore, the optional single v-neighbor in K, and b members of M that are blind. Check the heights, b equation, blind height-three requirements and δ=4−deg_D(u). A possible Q must be one of f's actual keys, with its signs outside I,J, and some negative gate x must have g-negative degree deg_M(x)+z_x−1_{x adjacent u}=0. No requirement is placed on which of the two gates is clean in f. These tests leave **47 (f,u,D) heads, 51 named records**.

Add v to the complete signed 25-board. Its adjacency to each common station x is exactly z_x−deg_D(x); it avoids D and meets u iff δ=1. Thus all 26-site adjacencies are fixed. The required common neighbor matrix outside is R=12I+2J−A_26−A_26²; 20 records already have a negative entry. For the remaining 31 enumerate every feasible adjacency mask of a single outside station to the 26 named stations, requiring the f-zero equation and all λ,μ pair budgets. The count into J=D∪{v} distinguishes the nine unknown I sites (height tag 4), and 64 exterior sites (height 1 or 2). There are 6+2b outside height-two sites: the entire H2 has 3+3b members, of which b−3 are in K. The unknown I sites avoid u and all blind sites.

For each named station require the remaining number of neighbors in I minus u: zero at u, z_x−1_{x adjacent u} at a common station, 4−1_{x adjacent u} on J. For both named and exterior-mask stations x, the number of neighbors in the 64-site free height-two class is
```
6−3z_x−sum_{y∈K∪M, y adjacent x}(z_y−1),
```
where z_x=0 for purposes of this formula on I or J. For exterior x it is the exterior-neighbor height sum minus exterior degree, with the known common stations subtracted. For x in I or J the exterior degree is 10 and sum of exterior neighbor heights is 16: evaluate A²1_I at x, subtracting the contributions of J with height four and using the neutral shore relation (or exchange I,J by symmetry). For an unknown individual site the count must be between zero and the available free exterior degree. These are necessary, not sufficient row tests.

The aggregate outside-row constraints are: total 73; all 26 degree sums and 325 unordered pair products (the entries of R); the two outside class populations 9 and 6+2b; and the two named-station marginal vectors just derived. Each candidate board has an explicit integer price on those 406 coordinates. The checker enumerates **118,164 rows** across the 31 boards; each price has minimum zero over its full row list, and its value on the required aggregate lies between **−25 and −2**. There is no feasible completion. The integers are embedded by the actual named source and marking rather than a solver index. A fee for a necessary configuration is not a population of real fields.

Run `node verify.cjs` with no dependencies; no floating-point solver is needed. This closes the six-common-positive portion of 020 at any shared clean key, not smaller positive intersections and not the rank-38 counting problem.
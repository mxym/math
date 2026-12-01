# A local holographic Pfaffian screen for nonlinear diagonal gate tensors

A proposed way to avoid large state-vector and graph-elimination widths is a holographic conversion of a circuit contraction into planar matchgates. This screen concerns **one exact matchgate signature per raw local gate tensor**, allowing an independent invertible complex $2\times2$ basis change on every incident leg. It is not restricted to a Clifford or unitary basis, and it can be tested before checking the network's planarity. It gives both an exact positive recognition criterion for paired supports in monomial charts and an obstruction for a genuine CCZ in **all** product charts.

Let $L(x)$ be a complex Boolean phase with $L(x)\ne0$ for every $x\in\{0,1\}^m$. With fixed pairs of ports $(a_i,b_i)$, its copy-phase tensor is
\[
 T_L=\sum_x L(x)\bigotimes_{i=1}^m |x_i x_i\rangle_{a_i b_i}.
\]
This is the Choi tensor of a diagonal gate, with both copies represented as incident legs of the tensor. A port order is any fixed order of its $2m$ outer ports for the matchgate identities; no assumption is made about which original ports are inputs or outputs. Full Hadamards on individual ports may be absorbed into the allowed basis changes.

## 1. Paired-support matchgates in monomial charts: an exact positive criterion

Use the planar matchgate identities and parity property in [Cai and Gorenstein, Matchgates Revisited](https://theoryofcomputing.org/articles/v010a007/), Theorems 2.1 and 2.2. If the support of two bitstrings $\alpha\oplus\beta$ is $p_1<\cdots<p_k$, the alternating sum of products $T(\alpha\oplus e_{p_i})T(\beta\oplus e_{p_i})$ must vanish. Simultaneously XOR-translating the labels of the signature preserves this identity, since the differing positions and their order do not change. Independent nonzero scalar rescalings of each local bit value also preserve it: each summand is multiplied by the same product of scale factors.

For a tensor with nonzero empty entry and only even support, take $\alpha$ to be the first occupied port of an even set $S$, and $\beta$ to be the rest of $S$. The resulting identity is the Pfaffian recursion at that port. Induction on $|S|$ gives
\[
 T(S)=T(\varnothing)\operatorname{Pf}(M_S),\qquad
 M_{a,b}=T(\{a,b\})/T(\varnothing)\quad(a<b).
\]
For a paired-support tensor, the only nonzero $M_{a,b}$ connect original paired ports. A principal Pfaffian is therefore zero unless the selected set consists of whole pairs; when it does, there is just one contributing matching. Its sign is $(-1)$ to the number of crossing selected chords in the port order: if the endpoints of two chords alternate, their crossing contributes one inversion of the matched-port permutation, whereas nested or disjoint chords contribute even parity.

Consequently a copy-phase tensor is a single matchgate in a prescribed port order under monomial local charts **if and only if**
\[
 L(x)=L(0)\left(\prod_i \lambda_i^{x_i}\right)
           (-1)^{\sum_{i<j:\,(a_i,b_i)\pitchfork(a_j,b_j)}x_i x_j},
 \qquad \lambda_i=L(e_i)/L(0).
\]
Indeed monomial changes just produce an XOR-shifted paired support and independent leg rescalings; both preserve the identities. Conversely the displayed form is precisely the principal-Pfaffian chart of the skew matrix on the paired chords, so it satisfies the identities and hence is a matchgate. For $L(x)=(-1)^{f(x)}$ with an explicit Boolean ANF, the check is polynomial: remove the affine part and compare its remaining monomials to the port crossing graph (computed in $O(m^2)$). No amplitude array or layout search is needed. This is a local test; using it to contract a whole diagram still requires the appropriate compatible connection signatures and planar matchgate contraction conditions.

## 2. When all product charts are forced to be monomial

Suppose $L(x)=(-1)^{f(x)}$ and **every** nonzero translation $s$ makes $f(x+s)+f(x)$ non-affine. This condition also ensures that for each coordinate $i$ the two paired slices of $T_L$ are linearly independent: their ratio in the other coordinates is not constant, so the image of the flattening onto ports $(a_i,b_i)$ is exactly $\operatorname{span}(|00\rangle,|11\rangle)$.

Assume some product of invertible gauges $G_j$ sends $T_L$ to a matchgate for some port order. Its support has one parity, so $T_L$ is an eigenvector of $\bigotimes_j P_j$, where $P_j=G_j^{-1}ZG_j$. Each local $P_j$ is an invertible trace-zero involution. Since the operators on the other ports are invertible, $P_{a_i}\otimes P_{b_i}$ preserves the image of the flattening onto pair $i$. The only product vectors in $\operatorname{span}(|00\rangle,|11\rangle)$ are multiples of these two displayed basis vectors. Applying this fact to the images of $|00\rangle$ and $|11\rangle$ shows that both operators on the pair are monomial and flip the bit together or not at all.

Thus the parity eigenvector equation maps the common paired coordinate $x$ to $x+s$ for one $s$, with a multiplier which factors into one-coordinate factors. It requires $(-1)^{f(x+s)+f(x)}$ to be a product of one-coordinate factors times a constant. For a Boolean sign over the complex numbers this implies every mixed rectangular sign product is $+1$: a separable product in two coordinates cancels in that ratio. Equivalently its Boolean exponent is affine. By the hypothesis $s=0$. Each $P_j$ is then diagonal and, being conjugate to $Z$, is $\pm Z$. Hence every original $G_j$ is monomial as well. This argument allows independently chosen nonunitary gauges, arbitrary nonsingular condition numbers, and any choice of port order; there is no discrete gauge enumeration.

## 3. CCZ and full matching banks fail before contraction

For one CCZ, $f=x_1x_2x_3$, any nonzero $s$ changes the phase by a quadratic with at least one nonzero coefficient: a shifted coordinate gives the term on the other two. The same proof holds for any nonempty product of disjoint complete CCZ triples containing all the coordinates of a fused bank. A nonzero shift picks a triple, and its quadratic derivative term cannot cancel with another disjoint triple. Thus the preceding monomial forcing applies. The criterion in section 1 permits only a quadratic port-crossing sign up to separable weights, but the genuine cubic is not such a sign in any port order.

It follows that **a raw CCZ Choi tensor, or an entire fused disjoint CCZ bank, cannot be one planar-matchgate signature under any independent invertible complex leg bases or port order**. The literal per-tensor holographic route is rejected for the fixed H/CCZ examples simply by their gate tables, before any full state or Pfaffian compiler benchmark. This is different from testing whether a macroscopic physical unitary is fermionic Gaussian under a fixed Clifford encoding: here the candidate changes the basis independently at every port, with no norm or unitarity guarantee. It does not rule out non-product encodings, noninvertible lifts, auxiliary sums of matchgates, fusing across noncommuting banks, or an input/readout-specific cancellation. In particular it is not an approximation bound for the actual physical bias or a P vs BQP claim.

Run **python3 verify_factor_paired_port_pfaffian.py**. For all 720 port orders of the genuine cubic it finds a nonzero exact matchgate identity and independently checks it after a bit translation and random local scalings. It also checks 720 positive crossing-quadratic charts, 20 four-pair controls, and 581 derivative cross-ratio obstructions on one, two and three disjoint triples.

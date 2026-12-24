# The support and edge frames of every actual 020, 022 or 024 splitting family

Zhang, Yongxian. No modular rank, absent marking, or assumption on the number of 016/026/337 is needed. Write M for the adjacency of a hypothetical SRG(99,14,1,2). Its orthogonal projection P onto its 44-dimensional real −4-eigenspace has entries 28/63, −8/63, 1/63 on the diagonal, edges, and distinct nonedges, respectively. Every actual neutral integral field belongs to that space.

Fix an actual unit neutral field q of squared cost s∈{20,22,24}. These low neutral shells contain only signed unit fields. For each of its n physical decompositions q=x_i+y_i into norm-18 fields, put u_i=x_i−q/2. All u_i are perpendicular to q, have squared norm A=18−s/4, and have coordinates of absolute value exactly 1/2 at **each** of the s sites of S=supp(q). Since the claimed pair sums are even in each u_i, a decomposition can be oriented either way. Prove the statements below for n>0; the empty family satisfies every displayed homogeneous inequality too.

Put
```
J=(1/n²) Σ_i,j (u_i·u_j)²,    including i=j and every ordered pair exactly once.
```
The usual dimension-43 Welch price is A²/43, respectively 169/43, 625/172, and 144/43. Here the following **actual** common lower prices hold, without any assumption on the other shells:
```
s=20:  J≥25/4;       s=22,24: J≥63/10.
```
In particular the 022 bound strictly exceeds 25/4; the 024 bound strictly exceeds 4, the squared product for its important (20,28) partners. These are necessary capacity prices, not classifications of any whole graph.

## Exact support projection

Define c_v=P e_v−q_v q/s. These span q-perpendicular inside the −4 space, of dimension 43, and c_v·c_w=P_vw−q_v q_w/s. On this space let I be the identity, S0=Σ_(v∈S)c_v c_vᵀ, l=tr S0=4s/9−1, and T=Σ_i u_i u_iᵀ/n. Thus tr T=A, ⟨T,S0⟩=s/4, and tr T²=J. Let e be the number of edges internal to the positive shore of q. There are e internal negative edges as well: the signed eigen-equation Mq=−4q implies that the opposite-shore degree of any supported site is four plus its own-shore degree; summing on each sign proves the equality. Hence the number of ordered physical edges in S is 4s+8e. The square sum of P on S×S is (s²+1035s+504e)/3969. Projecting out q reduces this by exactly one: on S, P_SS q_S=q_S. In particular
```
b=||S0−(l/43)I||²=(s²+1035s+504e)/3969−1−l²/43;
Y=s/4−A l/43.
```
All b and Y used below are strictly positive. Orthogonal projection in real symmetric matrices onto the span of I and S0 gives
```
T0=(A/43)I+(Y/b)(S0−(l/43)I),        J≥K=A²/43+Y²/b.
```

For p=s/2 vertices on a shore, sum binom(4+a_i,2) over the opposite shore, where a_i are its own-shore degrees. Any two fixed shore vertices have at most two common neighbors, at most one if adjacent. Thus 6p+8e≤Σ binom(4+a_i,2)≤2 binom(p,2)−e, so e≤⌊p(p−7)/9⌋, namely 3,4,6 respectively. When e=0 the above support projection already suffices; do **not** assume the existence of a same-shore edge here.

## Two more measured linear constraints if e>0

Choose one actual edge in each shore. A same-sign q edge must have its two endpoints owned by opposite split components, because both signs of every true 018 have independent shores. For an edge i,j let v=c_i+c_j, g=v²=40/63−4/s, and H=vvᵀ/g. Then ⟨T,H⟩=0. In particular the subgraph induced on each q shore, if any split exists, is bipartite.

Here are exact lower bounds for tr(S0 H), common to either sign. Let D be the sum of the two same-shore degrees at i,j. There are D−2 incidences to other vertices in that shore, all distinct because each shore has no triangles. There are 8+D incidences to the other shore, with c=0 or 1 double incidences because i,j are physical neighbors. Hence 2≤D≤p−7 and p−8−D+c≥0. Put z(h,k)=(2−9k)/63−2h/s; the sign h is +1 on the first shore and −1 on the opposite shore, and k is the number of adjacencies to i,j. The two edge endpoints themselves have c_i·v=c_j·v=g/2. Therefore the following minimum t is a valid lower bound for tr(S0 H):
```
min over D,c  [g²/2 + (p−D)z(1,0)² + (D−2)z(1,1)²
             +(p−8−D+c)z(−1,0)²+(8+D−2c)z(−1,1)²+c z(−1,2)²]/g .
```
There are k∈{0,1,2,3} cross adjacencies between the four endpoints of our two chosen edges. Four would give two common neighbors of an actual edge. Consequently |v₊·v₋|/g≤C=max_(0≤k≤3)|(4−9k)/63+4/s|/g. Put β=A/43+(Y/b)(t−l/43), positive in every case. For Z=T−T0 one has ⟨Z,H₊+H₋⟩≤−2β and ||H₊+H₋||²≤2+2C². Thus
```
J≥K+2β²/(1+C²)  (e>0).
```
The accompanying standard-library Fraction program verifies the bounds over every permitted s,e,D,c,k. For example the worst sharpened cases are e=3,4,6 respectively, with prices above 6.269, 6.314 and 6.330.

## Use the same actual four-source boxes

At a fixed q, two distinct splits have |u_i·u_j|=(c−b)/4 if b≤c are the other two physical axes in their box. Over every nonoriented q on one shelf the common price θ becomes
```
(A²−θ) a_((36−s)/2) + 2Σ_W m_s(W)[((c−b)/4)²−θ] W  ≥  0 .
```
Here m_s is the multiplicity of s among the three axis costs. Sum all native tags without adding a second copy. These rows hold simultaneously on the full physical graph. Combining the 024 row with red degree at most twelve gives n≤123 at any actual 024: its nonred products have absolute value ≤2, the red products have absolute value 4, hence (63/10−4)n²≤(144−4+12·12)n. On a 022 the corresponding crude bound is finite too: (63/10−25/4)n²≤(625/4−25/4+12·14)n. None of the price rows requires either cardinal bound.


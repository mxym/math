# Both shores of a true unit 123 are matchings

**Zhang, Yongxian · 2026-12-22**

Let $H$ be the adjacency matrix of an SRG(99,14,1,2), and let $g$
have six entries +1, seventeen entries −1 and all other entries zero,
with $Hg=-4g-2\mathbf{1}$. This is a true unit 123. Its positive
shore has zero or one edge. Its negative shore has exactly one more
edge than the positive shore, and its edges are vertex-disjoint. If
the positive edge exists, its triangle hat is negative, and reflection
in the two corresponding station fields gives a fixed-point-free
involution on the fields with that positive edge. No rank or absent
marking assumption is needed.

Write $P,N$ for the positive and negative shores. The station field
at $v$ is $D_v=3e_v-He_v$. It has charge one, where charge $q$
means $Hf=-4f-2q\mathbf 1$. The strongly regular equation gives
$\langle D_u,D_v\rangle=23$ for $u=v$, −5 for distinct adjacent
vertices, and 2 otherwise. Also $\langle D_v,f\rangle=7f(v)+2q$.
Every integer field of charge $q$ has sum −11q, by summing the
eigen-equation. For $q\ge0$ its squared norm is at least 11q:
the defect from the bound is $\sum_v f(v)(f(v)+1)$, with
nonnegative terms and at least two per positive entry.

**Positive shore.** If $P$ spans $e$ edges, the charge-four field
$\sum_{p\in P}D_p-2g$ has squared norm $74-14e$. Thus $e\ge3$
is impossible. If $e=2$, at least two of the six positive sites are
isolated in $P$; the field has value +1 at each of those sites.
That would require defect at least four, but its squared norm is
46 and the charge-four floor is 44. Hence $e\le1$.

**Negative shore.** For any negative vertex $v$, its positive
degree is $2+d_N(v)$; for a positive vertex its negative
degree is $6+d_P(v)$. Counting the cross edges from both sides
shows $e(N)=e(P)+1$. A negative triangle is impossible: adjacent
vertices in it would each see at least four of six positives and
therefore share at least two, but adjacent vertices have exactly
one common neighbor. An induced negative path $x-y-z$ on three
vertices is impossible too. The middle vertex sees at least four
positives and each end sees at least three. On each of the edges
$xy,yz$, the two positive sets must intersect in at most one.
Since there are only six positives, these degrees must be exactly
four at the middle and three at both ends, with intersection
one on each edge. The two positives missed by the middle are
therefore seen by both ends. The nonadjacent ends would share
these two vertices and the negative middle, contradicting their
common-neighbor count two. The negative edges are thus a matching.

**Positive-edge hat and reflection.** Suppose $ab$ is the unique
positive edge. The field $g'=D_a+D_b-g$ has charge one and
squared norm $36+23-2(9+9)=23$, with $g'(a)=g'(b)=1$.
The unique common neighbor $z$ of $a,b$ cannot be positive
(the positive shore has just one edge). If it were zero in $g$,
then $g'(z)=-2$. The field $g'+D_z$ would have charge two,
squared norm $23+23+2(-14+2)=22$, and value +1 at $z$, impossible
at the mass floor. Thus $z$ is negative. The only vertex having
value −2 in $D_a+D_b$ is this hat; at every vertex adjacent to
exactly one endpoint there can be no additional positive of $g$.
It follows coordinate by coordinate that $g'$ is unit, and it
has the same positive edge. The reflection squares to the identity.
A fixed point would require $D_a+D_b=2g$, impossible because
there are vertices adjacent to exactly one endpoint and the sum
is −1 there.

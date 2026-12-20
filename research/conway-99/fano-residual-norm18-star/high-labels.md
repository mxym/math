# The exceptional sites avoid the four distinguished signed labels

Use the notation of the [two-edge calculation](README.md).

**Corollary.** If $e=2$, no member of $B$ has a neighbor in $H$.

For $B=\{u,v\}$ put $\alpha=a_u+a_v$. Thus $\alpha$ counts the edges between the two exceptional sites and the four distinguished signed sites. Write $\lambda=\ell_u+\ell_v$ and $\epsilon=[u\sim v]$. The exterior counts give

$$w_u+w_v=10-\lambda+\alpha+2\epsilon.$$

The [bound on shared low contacts](star-five.md) gives $\lambda\le4$. We can read $\alpha$ directly from the signed labels of $u,v$ or by rearranging this identity. Of the 368 signatures, 80 have $\alpha>0$. Of these, 51 have $\lambda=5$ and are already excluded. The remaining 29 constitute three ranges in the generator's order.

| Orbit of the distinguished edges | Signature numbers | Charts on $K$ | Projected covers |
|---|---|---:|---:|
| Disjoint | 39–50 | 2,232 | 94,222 |
| Common endpoint | 187–202 | 11,647 | 10,757 |
| Common endpoint | 232 | 36 | 0 |

The same [cover and label tests](matching-five.md) apply. Each shared low site meets a single $W$, and the unshared low sites meet none. There are 104,979 projected covers. Of these, 102,418 pass the preliminary Hall tests and 101,468 reach the label search. There are **zero** complete assignments. This proves the claim in both orbits.

Consequently every $h\in H$ has exactly $2+k_h$ neighbors in $W$ and $4-k_h$ in $O$. Every low signed site with $k_i=0$ must be a label of at least one member of $B$, since $w_i=k_i-1+|N(i)\cap B|$ at a low site.

## Replay

Generate the signatures and compile the same checker as before. The first command after generation displays the three ranges using the formula for $\alpha$.

~~~sh
python3 signatures.py
awk '$9+$10<5 && $13+$14+$9+$10-10-2*$12>0 {print $1}' signatures.txt
c++ -std=c++17 -O3 extension.cpp -o extension
for flag in '' --reverse; do
  ./extension --range 39 50 $flag
  ./extension --range 187 202 $flag
  ./extension --range 232 232 $flag
done
~~~

The [forward counts](high-labels.txt) and [reverse counts](high-labels-check.txt) agree through the survivor column for all 29 signatures. Their first-stage pair searches visit 716,365 and 629,219 nodes. No assumption on the adjacency of $u,v$ is needed.

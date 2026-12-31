# The first neutral shell with three co-signed high sites

Zhang, Yongxian

Let A be the adjacency matrix of a possible srg(99,14,1,2). Use the integral station-field normalization: a charge-q field has coordinate sum −11q and its squared norm is the ordinary sum of squares. The column d_x=3e_x−A e_x has charge 1 and satisfies d_x·f=7f(x)+2q and d_x·d_y=21[x=y]+2−7A_xy. All statements here hold at every rank and spectrum, except the explicitly stated no-raw-024 clause.

**Threshold and inverse.** If a neutral integral field X has at least three coordinates ≥2, then its norm squared is at least 42. At 42 such *oriented* fields are in bijection with genuine 339 fields b whose three positive sites R are independent. The inverse is X=d_R−b, where d_R is the sum of the three station columns. There are exactly three positive doubles, and no higher positive coordinate. Apply the same statement to −X for negative doubles. This is a characterization of the extremal fields, not an assertion of their existence.

Indeed assume X²≤42. If two of the high sites x,y are adjacent, Y=X−d_x−d_y has mass 22 and squared norm at most 42+36−56=22. Thus equality is necessary and every coordinate of Y is zero or one. At every third high site v its coordinate is X(v)+A_vx+A_vy≥2, impossible. So any three chosen high sites R are independent. Writing a=Σ_{r∈R}(X(r)−2), the field Y=X−d_R has mass 33 and squared norm X²−3−14a. If a>0 this is below 33. Otherwise Y=−1 at all three roots. Since each integer w satisfies w²−w≥0, these three roots alone contribute six to Y²−33, forcing X²≥42. At equality every other coordinate of Y is zero or one, exactly 36 are one, and b=−Y is the required unit charge-three field, positive precisely on R. No further high positive site is possible. Conversely, for any such b, d_R²=81, b²=39 and b·d_R=3(7+6)=39, so X²=42. The roots are recovered from X without a mark; opposite orientations are not silently identified.

**Two-sided equality.** If X and −X both attain three double sites on the same oriented 42-field, let R,S be the respective triples and b,c the two genuine receipts. Then b+c=d_R+d_S. At y∈S we have d_R(y)=−|N(y)∩R| and X(y)=−2, hence |N(y)∩R|=2+[b(y)=−1]. The complementary equation holds on R. Both shores are independent. The missing edges between R and S form a matching; at least two must be missing or two roots would have three common neighbors. There are only two possibilities:
    
| induced graph | edges | outside hitting 0/1/2 of the six roots | b·c |
|---|---:|---:|---:|
| six-cycle | 6 | 39/36/18 | 18 |
| K(3,3) minus a two-edge matching | 7 | 36/44/13 | 11 |

No other site sees three roots: there b+c takes values 0,−1,−2 and equals minus the number seen. For e internal edges the outside two-hits therefore number 30−e−Σ_{r∈R∪S} binom(deg(r),2), by actual pair codegrees. The outside incidences total 84−2e. Finally 2b·c=198−14e−78. This is a necessary structure for two-sided equality, not a construction.

**Application at 038.** Each sign has at most two doubles; no coordinate has magnitude ≥3 (an appropriate single translate has charge of magnitude one and norm at most 19, below the known charge-one minimum 21). Same-sign doubles are independent, by the adjacent-pair translate above. If x=+2 and y=−2 are adjacent, X′=X−d_x+d_y is again neutral of norm 38; x,y become −2,+2. Every positive singleton in N(x) outside N(y), apart from the two marked centers, becomes +2. Thus at most one such singleton exists, and at most one negative singleton in the reversed private neighborhood. If the palette excludes *raw* neutral 024, every pair of opposite doubles must be adjacent: the same translate at a nonedge would have norm 24. In that case if both private singletons exist, they are adjacent to each other, since after switching they are opposite doubles. No assumption of missing 024 is needed for the threshold, the inverse or the private-singleton bound along an already present edge.

Reproduce the arithmetic and finite configuration checks with `python3 -IB verify.py` (standard library). The three-site check enumerates every labelled simple graph, all possible high heights under norm 42, and every even nonnegative neutral norm through 42. Decisions use the literal three marked coordinates and their mass/norm deficits. No lattice search or numerical solver is needed.

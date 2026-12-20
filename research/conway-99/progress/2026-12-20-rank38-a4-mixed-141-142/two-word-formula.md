# Necessary two-word covers for the single-loss mixed A4 chart

The cut is necessary, not a standalone contradiction. The parent README records its use in one fully closed orbit. See the preceding mixed-field construction for the fixed triangle, its 36 near stations and its 60 far vertices. Let h denote an integral −4 eigenfield on the far vertices with sum zero and squared norm 2k; r is its known restriction to the near stations. A physical row x has an actual zero-or-one word c_x of six near-station contacts, known field h_x and eight far neighbors. Write W for near adjacency, Q for the Gram of the 60 words, d_a=∑_u h_u c_ua and L_x=−4h_x−r·c_x. There are no contacts of a far site with the three roots.

For two proposed distinct words x,y, let e be their proposed adjacency and o=c_x·c_y. Their external common far neighbors number 2−e−o. Let n_xa=2−c_xa−(W c_x)_a be the number of far neighbors of x at near station a. Set T(z)=z(z+1)/2. For s=±1, integers t,v and a subset S of stations, the following is a sum of 58 nonnegative integers and cannot be negative:

    k−T(s h_x)−T(s h_y) − s[t(L_x−e h_y)+v(L_y−e h_x)]
    +(8−e)[T(−t)+T(−v)] + tv(2−e−o)
    −∑_{a∈S}{s(d_a−h_x c_xa−h_y c_ya)−t(n_xa−e c_ya)−v(n_ya−e c_xa)}
    +∑_{a<b in S}{Q_ab−c_xa c_xb−c_ya c_yb}.

Indeed expand Σ_{u not x,y} T(s h_u−t[ux]−v[uy]−∑_{a in S} c_ua). The program tests only a short list of t,v and greedily constructs S: it can miss negative witnesses but never relies on the absence of one. An optional cert argument writes i,j,e,s,t,v,Sbitmask for each negative witness, in zero-based labelled physical-word order.

# Triple use of a short 022 side on a true five-site flag is impossible

Zhang, Yongxian.

Same last seven-family scope and literal n9(w,L) convention as 465ff25aa90bfa26ed0a4b71bb473bc768c03202. Then n9(w,L)≤2. Thus nonempty (w,L) bins account once for each use, plus exactly one per doubled bin; the entire surplus is still at most three times the special genuine 339 stock. This is not the claim that every bin is singly occupied.

Suppose three different source pairs share (w,L). Orient the six genuine 020 fields so the unique degree-three corner of the flag is positive; write them f_i,g_i=f_i−w for i=1,2,3 after orienting the common difference w. All f_i·f_j=12, by the two-side theorem in the cited note. Hence their three differences u_ij=f_i−f_j have norm 16. The first two f_1−f_2 and f_1−f_3 have product 8, as computed from their difference u_32 of norm sixteen. The rank-free dot-eight theorem (research/conway-99/progress/2026-12-20-dot-eight-cube/README.md) gives signed indicators b_i on three disjoint eight-sets C_i, each with four positives and four negatives, with u_ij=b_i−b_j. Explicitly on a site of C_i the two f_j for j≠i have the same baseline value e, and f_i=e+b_i. The theorem actually proves the three eight-sets are cubes; only their 4/4 signed sizes are needed below.

For any i≠j, the prior coflag theorem gives |supp(w)∩supp(u_ij)|=8. As supp(u_ij)=C_i∪C_j, let s_i=|C_i∩supp(w)|: the three equalities s_i+s_j=8 give s_1=s_2=s_3=4.

Every site of C_k∩supp(w) is anticomplete to the WHOLE flag. Indeed, choose any rectangle using u_kj, j≠k. At such a site w,u_kj are both +/−1 and the long center p_kj is zero there. By choosing the w and u signs, the four true 020 fields (p_kj±w±u_kj)/2 include both positive and negative occupants at the site. These four *all* have the same fixed nonzero value at each flag vertex. Since both sign shores of each 020 are independent, no one of the five flag vertices is adjacent to the site.

Now fix distinct i,j,k and use their center p_ij=f_i+g_j. Its doubly negative sites K are the three neighbors of the positive corner; its other two flag sites are +2. It has 22 singles, precisely twelve +1 and ten −1. The true339 h_ij=D_K+p_ij has exactly K as its three positives. Thus any positive single of p_ij must see K; without a neighbor in K it would be a fourth positive of h_ij. This is a statement for each individual p_ij, not an aggregated choice.

For clarity, at a site of C_k∩supp(w) the baseline e for f_i,f_j is either 0 or w, since both e and e−w are in {−1,0,1}. The exceptional value f_k=e+b_k and its companion g_k=e+b_k−w must also be in that set, so e+b_k is the OTHER of {0,w}. Hence
* if e=0, b_k=w and p_ij=2e−w=−b_k;
* if e=w, b_k=−w and again p_ij=2e−w=−b_k.

By anticompleteness to K, this nonzero single of p_ij cannot be positive. All four sites of C_k∩supp(w) therefore have b_k=+1, for each k. All four sites of C_k outside w consequently have b_k=−1.

Finally, on any C_i outside w the baseline e must be zero. Otherwise the other two decompositions, say j and k, would themselves have the same nonzero coordinate there in all four of their endpoints (g_j=f_j and g_k=f_k there). The cited theorem says their five sites of joint occupancy are EXACTLY L. But u_ij is nonzero on C_i and every difference vanishes on L. Thus at these four entries f_i=g_i=b_i and all the other fields vanish. For fixed distinct i,j,k, p_ij therefore has value −1 on C_i outside w (b_i), on C_j outside w (b_j), and on C_k inside w (−b_k). These are three disjoint four-sets, twelve negative singles, contradicting its exact ten. No software, family stock optimum, or open template exclusion enters the proof.

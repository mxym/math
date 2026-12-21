# At most three blind-root 337 exchanges globally per independent norm-20 difference

Zhang, Yongxian

Consider an actual signed neutral unit field f=1_S−1_R, with |S|=|R|=10 and both shores independent, in an SRG(99,14,1,2). Count unordered pairs of true 337 fields with the same physical positive pair P={p,q}, difference line ±f, and heights h(p)=h(q)=0. Assume the common neighbors of the two roots are both negative in each 337 under consideration, as is ensured by absence of unit026. **Over all choices of the positive pair, one fixed physical difference line accounts for at most three such exchanges.** No rank, symmetry, maximal-extension or negative-triangle condition is needed. It is not a bound on exchanges with nonzero root height.

We record the [short recovery](2026-12-21-same-positive-337-low-contact-single-use/README.md) for completeness. Let b be the corner negative on S; its mate is b+f, p and q are nonadjacent, and D_x=(3I−A)e_x. The symmetric midpoint c=b−A1_S+3 1_R+1 has charge 4, norm 60 and c(p)=c(q)=2. Thus w=c−D_p−D_q has charge two and squared norm 60+50−2(44)=22. Hence w=−1_K for a 22-site coclique K, and all outsiders have four neighbors in K, by the field equation. It contains both roots and misses both f-shores. Off P,S,R we have
```
          −1_K(x)=b(x)+1−h(x)+η(x),    η(x)=|N(x)∩P| ,
```
where h counts neighbors in either signed shore. Inside the far 20 points of K one has h≤2; their height sum is 4·10 by counting their neighbors in S, so they all have h=2. A far exterior zero of f off K has h≤1. At the private neighbors of each root K vanishes and h=b+2∈{1,2}. At both common root neighbors the assumed b=−1 gives h=2. Thus every exterior height is 0,1,2. The exterior height abundances are 9,40,30: sum h=100 and sum binom(h,2)=2 binom(10,2)−10 binom(4,2)=30, using the independent shores and four opposite neighbors at each signed site.

Write Z,T for the exterior height-0 and height-2 sets. Every actual root x is isolated in Z and has six T neighbors J_x: its 14 neighbors have height 1 or 2 and height sum 20 by A²1_S=(12I−A+2J)1_S. For P={p,q} we have |J_p∩J_q|=2, J(P)=J_p∪J_q has size ten, and
```
              K(P)=P ∪ (T \ J(P)).
```
In particular f and P recover K, then w,c,b and b+f. Each such P gives just one pair. If P and P' share a root, their hole sets meet in at least its six T neighbors, so K(P),K(P') intersect in at least 1+30−10−10+6=17 sites. They are distinct since K(P)∩Z=P. Their indicator difference is a nonzero neutral field of norm at most 10, below the neutral minimum 14. Thus the supported positive pairs form a matching on Z.

One more edge count rules out a matching of size four. Extend the exterior height as h=0 on S∪R, so 2h=(A−4I)1_(S∪R). The SRG identity then gives Ah=20−5h on exterior vertices. Each t∈T has four signed neighbors. Its remaining ten neighbors have height sum ten, whence d_T(t)=d_Z(t). At each z∈Z its fourteen exterior neighbors have height sum twenty, so d_T(z)=6+d_Z(z). Summing yields 2e(T)=54+2e(Z). For any one realizing P, the ten sites of J(P) each see four points of the coclique K(P); in total twelve of these contacts are to the roots. Hence the cut J(P), T\J(P) has 28 edges and e(T)≥28. We conclude e(Z)≥1. A matching of four actual pairs would isolate eight of the nine points of Z, leaving no edge, a contradiction.

For two distinct realizing pairs P,Q there is also an exact small-shell companion. Every root x∈Q has six T-neighbors and no neighbors in P, hence its four neighbors in K(P) all lie in T\J(P). Thus |J_x∩J(P)|=2. The two roots of Q have two common T-neighbors, so |J(Q)∩J(P)| is 2,3 or 4. Consequently K(P),K(Q) intersect in 12,13 or 14 sites and their difference is a physical signed-unit neutral field with shore size 10,9 or 8, respectively. In particular two such distinct positive pairs force an actual field of type 016,018 or 020. This last alternative is not a new contradiction in a branch that already contains a norm-20 field.

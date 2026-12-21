# Union-mass bounds for long co-positive 337 exchanges

Zhang, Yongxian

Let b,b' be two genuine 337s with common positive pair p,q in a graph or fixed maximal seven-extension lacking unit026. In particular p,q are nonadjacent, have two common negatives, and each has a twelve-site exclusive-neighbor deck. All fields and masses below are actual integer graph-coordinate fields; the calculation does not put all pairs in one extension.

Let r be their negative exchange, S the r negatives of b lost from b', R the opposite r sites, and F=b'−b=1_S−1_R. Both exclusive shores have the same internal edge count m, by the neutral eigen-equation. For each exclusive twelve-deck, write its shared-negative count as 4+α or 4+β; put A=α+β. Thus α,β are also the numbers of sites missed by both negative shores in the respective decks. The number of common far negatives is 25−r−A. Each exclusive shore has 4−α contacts with p and 4−β with q, and every exclusive site has at most one contact with p,q. Here D_S=(3I−A_graph)1_S and X=d_p+d_q.

## Two exact fields and their pairing

By the [symmetric common-pair midpoint construction](2026-12-20-conway-337-common-pair-midpoint/README.md), c=b−(A_graph 1_S−3·1_R−1) has charge r−6 and norm 2r²−21r+70−14m. For any integer j put w=c+j·1. Then
```
 a = charge(w) = r−6−9j,
 ||w||² = 2r²−21r+70−14m+99j²−22j(r−6).
```
Equivalently w=b+D_S−3F+(j+1)1. On each of S,R the value of w is j minus its degree on that exclusive shore. On the shared negative shore C=N_b∩N_b′, w(x)=j−h(x), where h(x)=|N(x)∩S|=|N(x)∩R|. At p,q respectively it has values j−2+α,j−2+β.

Every s∈S originally has 2+[s∼p]+[s∼q] old negative neighbors. Summing and removing 2m internal incidences gives Σ_{x∈C}h(x)=2r+8−A−2m. Hence summing w on the union of the two negative shores plus the positive pair gives exactly
```
            (37+r)j−2r−12+2A−2m .
```
A field of charge a has total positive mass at most (||w||²−11a)/2 (each integer's squared magnitude is at least its absolute magnitude). The subset sum above cannot exceed that mass. Take j=2 to obtain the rank-free inequality
```
                10m ≤ 2r²−76r+870−4A .
```
In particular, m≤16,18,19 at r=22,23,24 respectively; the midpoint norm is consequently at least 44,41,56 in these three cases. This rules out the larger edge counts, not the exchanges themselves.

The other field is g=b+b'−X, charge four and norm 94−2r. As w·F=0 (the symmetric midpoint), b·w=4+2r−33j, and w·X=7(2j−4+A)+4a, we get
```
                      g·w=60−44j−7A.
```
In detail b·(A_graph1_S−3·1_R−1)=−2r+33 by the eigenfield equation, giving the stated b·w. The F orthogonality also follows directly from the equal-degree sums on S,R. At j=2 the field h=g+w has
```
          charge(h)=r−20,  ||h||²=2r²−67r+768−14(m+A).
```
Therefore the maximal edge cases satisfy:
* r21,m15: A=0 by the charge-one norm floor 21.
* r22,m16: A=0; A=1 gives the universally impossible charge-two cost 24 and A≥2 is even below the signed-sum floor.
* r23,m18: A=0 by the union inequality, and h is a genuine all-negative **333** by the squared norm 33 matching coordinate sum −33. This neither eliminates r23 nor proves some pair attains m18.
* r24,m19: A=0; A≥1 gives charge-four norm ≤32, below 44.
 
All required norm floors are those of the existing small affine shells. The argument supplies exact local exclusions, not a statement that maximal admissible internal edge counts occur in the aggregated co-positive pair census.
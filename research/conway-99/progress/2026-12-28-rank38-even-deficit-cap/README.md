# Parity removes the last endpoint D = 142

Zhang, Yongxian

Under the [23-source vertex bound](https://github.com/mxym/math/commit/1253a3c1a97111c343101c5bc564f17c737a5489) on the two remaining rank-38 fourth-entry supports, in fact **D ≤ 141**. Here D counts unoriented ordinary 016 axes and m_x counts sources containing x. This step uses no restriction on presence of 228.

Let E be the vertices of even m_x. If G denotes the adjacency matrix, then G·1_E=0 over F₂: one has 1_E=1+Σ_f 1_{supp f}, each signed ordinary field f≡1_{supp f} has Gf=−4f, and G1=14·1. Since Σ_x m_x=16D is even on 99 vertices, |E| is odd and hence nonzero.

Choose x in E. Each of its 14 neighbors is adjacent to an even number of vertices of E, and in particular must see another member besides x. Every other member has at most two common neighbors with x, so 14≤2(|E|−1). Oddness gives |E|≥9. Since m_x≤23, the nonnegative deficit 23−m_x is at least one on E, whence 16D≤2277−9=2268. This gives **D≤141**. In particular at D=141 the total deficit is exactly 21, and |E| must be one of 9,11,13,15,17,19,21; the argument does not rule out these alternatives. Run `python -IB verify.py` to replay the integer consequences.


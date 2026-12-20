# The positive spectral remainder excludes 18 A2 components

Research: Zhang, Yongxian.

Work under the ranked hypothesis and conventions of the point-projection and nonzero-remainder notes. Of the potential cases with 108 signed roots only (a,b)=(0,18) remains before this argument. Its residual mod-seven physical pairing R is represented by vectors z_x in a nondegenerate two-dimensional space of square determinant over F7. In particular it is anisotropic (−1 is nonsquare); in suitable coordinates its quadratic form is x²+y². Its nonzero norms have exactly eight signed vectors each: identify it with the norm from F49. No quotient by signs is taken in this count.

Let P=(4I+A−2J/11)/7 be the real +3 spectral projector. Subtract the orthogonal real projectors P_i onto the 18 A2 spaces and put K=231(P−ΣP_i). This is an integral symmetric matrix, K²=231K, K1=0. Specifically, write m_xy for three times the pairing of the two endpoint rows against the inverse A2 Cartan matrix, summed over components (integer values; identically zero in each nonshared component). Its diagonal is 2q_x, where q_x is the number of active components at site x. Since roots have real Gram seven times Cartan, 231 Σ(P_i)_xy=11m_xy, so
K=132I+33A−6J−11m,     K_xx=126−22q_x,      K_xy≡5 mod 11.
In the original physical Gram G=J−I−2A over F7 the virtual simple-root block is −Cartan/9, pairing to physical sites by their root entries. Hence R=G+3m mod 7, which equals K mod 7, including its diagonal. Thus K_xy reduces to z_x·z_y and z_x²=−q_x mod 7. The projections subtracted are true +3 spaces, not formal characteristic-seven isometries.

For every x, write d=K_xx and L(k)=(k−5)(k+6)/242. On any integer k≡5 mod 11 this is a nonnegative integer: it equals t(t+1)/2 at k=5+11t. From K²=231K and K1=0,
Σ_{y≠x} L(K_xy)=[d(230−d)−30·98]/242.
For q_x=4 or 5 these budgets are respectively 18 and 2. Write N_j for the number of sites with q_x=j.
* For q_x=4 the squared residual norm is 3. Every other site having the **identical signed vector** has K_xy≡3 mod 7, i.e. K_xy≡38 mod 77. The minimum L in that class is 6, attained at 38 and −39. There are at most four sites per such signed vector, at most N_4≤8·4=32.
* For q_x=5 the squared norm is 2, and another identical signed vector gives K_xy≡16 mod 77, of minimum L=1. Hence at most three sites per vector, giving N_5≤8·3=24.

Bessel's inequality already gave q_x≤5. Summing over sites now gives Σ q_x≤3·99+N_4+2N_5≤377. Summing over the 18 supports of size 21 instead gives 378. Contradiction. The signed root count is even: the new upper bound is 106, i.e. at most 53 projective root directions. This does not force a root or exclude rank 38.

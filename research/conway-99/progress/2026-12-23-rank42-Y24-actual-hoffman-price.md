# A price with a host-wise mod-6 residue: tighter M51/Y24 upper bounds

Zhang, Yongxian.

Scope: all no-Fano rank-42 M51/Y24, same notation and normalization as 3040df545778d80852d8c776b5b5c9584549996d. This does not close Y24 or rank 42. Fix any one of the 51 actual Hoffman cocliques and write c=−1_C. K[a,k,d] is the number of positive-charge fields of charge a, cost k and raw dot product d with c, native or averaged over eight signed phases exactly as in 3040df5. h=K[1,23,11] and l=K[1,23,−3]−22 refer only to genuine fields (the 22 contained stations D_x have angle −3); q=K[2,22,8]. These three counts are ordinary integers.

Define the nonnegative local price
p_C=6K[3,35,12]+3K[2,32,1]+17K[4,44,16]+42K[3,33,5]+8K[4,50,2]+4K[4,50,9].
The exact fixed-host angular equations imply
    p_C = 18346−36W−37t+84q−18(h−l).                 (1)
In particular p_C is an integer even when its separate summands are eighths. Modulo 6 it equals 4−t. Thus p_C≥4−t for EVERY host (0≤t≤4).

Verifier: python verify.py rank42-one-fano-rich.tar.gz (Python+SymPy; exact rational row membership with the same authenticated source archive as 3040df5). It folds addition of c via (a,k,d)→(a+2n,k+22n²+2nd,d+22n) followed by the usual charge-nine shift, and uses (d−4a) divisible by 7, Cauchy (9d−22a)²≤154(9k−11a²). The congruence holds for anisotropic b too because this c is native; alternatively 9 dot minus 11 charge-product is the discriminant pairing and a native residue pairs trivially. A norm22 neutral field has positive/negative mass ≤11 each (each unit of total absolute mass costs at least 1), so |c·b|≤11 and thus ≤7 if divisible by 7. Cost22/charge2 is exactly the negative indicator of a true maximal coclique, with mutual overlap 1,8 or self 22. The anchor self bin is 1. For the primitive 44D weights, the physical test direction is the centered c+(2/9)1 with squared length 154/9: after the same scaling the polynomial uses ip=9d−22a and product 2772h. In the 48D companion after embedding, use 9√7 times the centered c in the physical test, squared norm 9702, with auxiliary test 3H. The signed ordinary averages, positive-charge doubling, even-degree harmonic laws and public folded shell census are otherwise unchanged. No rounding or SDP evidence is used in (1).

Write averages over the 51 choices of C as an overbar. T=51·average(q)/2, H=Σh and L=Σl. With T1=656+3t+E, R=2(W−360−3t)−E the known nonnegative residual inventories obey R≥0, T1−T≥0, and 3R+H−L≥0 (858e3c5b and strengthened low-flag inverse). Rearranging 17 times the average of (1) gives the exact identity
    308298−500W−797t = 17·average(p_C)+38R+56(T1−T)+6(3R+H−L).
Therefore 500W+797t+17(4−t)≤308298. As W≡t mod 2, five upper bounds W≤616,613,612,611,610 follow. The t=1 residue is essential: merely dropping all the positive rows would leave W=615 with slack 1, yet every host pays at least 51 in this scaling. Combined with the independently replayed lower bounds in 3040df5 the five intervals are [556,616],[557,613],[558,612],[559,611],[558,610]. Actual realizability is still unknown.

Independent replay on the pinned public source: 437 auxiliary rows, 117 physical angular atoms, exact span rank 107. All five stated integer bounds reproduced.

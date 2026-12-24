# Rank 38: a real orthogonal-pair ceiling for mixed 020/024 boxes

Zhang, Yongxian. This concerns the face (G_{016}=G_{026}=B=0), not all ranks or all of rank 38. The raw shell populations (G) count both signs. Let (T=T_0+T_1) be the number of physical mixed boxes from 8f7b2863ca716b0e7acec7b99475dd96496e2a73. Those boxes inject into unordered typed pairs (one unoriented true 020, one unoriented true 024), perpendicular over the **reals**. On this face (T\ge11437), and (T\ge157806) if (T_0=0). We prove (G_{018}\ge7230), upgraded to (7252) if (T_0=0).

## Orthogonal source inventory

Work in the native six-dimensional minus quadratic space over F7. For a totally isotropic line (vector two-space) H, use the sector counts from the 84-line theorem (3542e3881037be8b1a91bf3b42c10a8f62100815 and 15bf69bcfa301f7b12a7e89325ae09be132bafa4). Write (a=a_H\ge84) for the true unoriented 018 population perpendicular to H, (f=f_H\le4) for the unoriented Fano population. In its anisotropic plane (H^\perp/H), S denotes the four unoriented 020 counts, U the combined 022/333 variables, and V the combined 024/335 variables (charged populations with the exact normalization of the cited rows). Therefore V dominates the true 024 population. The four projective S representatives are (0,3),(1,1),(1,6),(3,0); the four V representatives are (0,1),(1,0),(2,2),(2,5), in this order. Perpendicular S and V sectors are uniquely paired; reorder (t=(V_1,V_3,V_2,V_0)) with zero-based indices. Set (O_H=\sum S_i t_i).

For a real orthogonal pair, the two residues are nonisotropic of norms 6 and 3, hence independent. Their span has Gram determinant 4 modulo 7, so its orthogonal complement is a split four-space (the ambient determinant is square). Its hyperbolic quadric has two reguli of 8 generators. Thus every physical orthogonal pair is counted at 16 distinct H and (16T\le\sum_H O_H). The upper bound permits nonzero real multiples of 7 in addition to zeros; it is not asserted to be sharp.

## Opposite-sector moments

Put (s=\sum S_i,u=\sum U_i,v=\sum t_i,d=a-84). The unaveraged harmonic equations imply
$
7s+2u+v=W=28+16d-56f.
$
With groups (A=(0,3)) and (B=(1,2)), (S_A-S_B=5k, t_A-t_B=17k) for an integer k. In each group let (x=S_i-S_j, z=t_i-t_j). Then (3x+5z=7w), where (w=U_2+U_3-U_0-U_1) for A and (w=U_0+U_2-U_1-U_3) for B. The accompanying certificate checks these are rational row combinations of the actual 160 equations, including their constants, not extra symmetry assumptions.

In particular
$
 O_H=(sv+85k^2)/4+(x_Az_A+x_Bz_B)/2.
$
For an integer upper bound relax to independent (w)'s with (|w|\le u, w\equiv u\pmod2). Enumerate all nonnegative (s,u,v) with weight W; exchange the two groups in this relaxation to take (k\ge0). For each group (x\equiv S_{group}\pmod2,z\equiv t_{group}\pmod2); flip (x,z,w) together to take (x\ge0). For fixed x the greatest admissible z suffices; admissible z have a single class modulo 14. Maximizing also over the five possible f, the certified upper bounds for (d=0,1,\ldots,16) are

    4,16,49,75,95,180,220,260,375,435,495,555,740,820,900,1105,1205.

For arbitrary d, we also have (O_H\le\eta W^2, \eta=49/3104). Indeed (k^2\le\min(s^2/25,v^2/289)); if (xz>0), then (|z|\le7u/5), and in all cases the sum of the two contrast products divided by 2 is at most (7us/10). For (s>0), put (r=v/s,w=u/s). The quotient is at most
$
 {r/4+\min(17/20,5r^2/68)+7w/10\over(7+r+2w)^2}.
$
For (r\ge17/5) this decreases with r: the derivative has sign of (1/5-r-18w/5). On the complementary interval the r-derivative has sign of (7/4-9w/10+(35/34-1/4+5w/17)r), an increasing affine function. Hence the maximum over r occurs at 0 or (17/5). The two maxima over (w\ge0) are (1/80) and (49/3104) respectively, obtained at (w=7/2) and (12/35). If (s=0), (O_H=0).

## From every line to the same whole graph

Write (G_{018}/2=3612+m); each 018 is perpendicular to exactly 400 maximal isotropic lines and there are 17200 in all. Thus (\sum_H d_H=400m). A fixed H meets (8\cdot49=392) other lines. For a fixed 018 perpendicular to H, each of its 8 points lies on 7 other eligible lines. Otherwise its perpendicular hyperplane meets H at exactly one point, lying on 8 eligible lines. Hence (\sum_{H'\sim H}d_{H'}=48d_H+8m). The still-unseen lines contribute (392m-49d_H\ge0); so (0\le d_H\le8m).

For m=0 the cap 4 gives (T\le4300). For (m=1,2), use the cap table C:
$
 T\le 4300+25m\max_{1\le d\le 8m}(C(d)-4)/d.
$
The integer bounds are 5459 and 8053, both below 11437. For all (m\ge1), the continuous substitute bounds the same expression by
$
 T\le4300+{25\over8}\{\eta(28+128m)^2-4\}.
$
In fact ((\eta(28+16d)^2-4)/d) is convex in d; its maximum on [1,8m] is at 8m, by comparing the two endpoints (already the latter is greater for m=1). This ceiling at (m=13) is less than 157806. This establishes the claimed population floors. For larger m the ceiling does not by itself exclude the face. No graph existence or nonexistence is claimed.

Replay with Python (standard library only) using the project’s published `2026-12-24-rank38-018-84lines.py` as the one argument to the accompanying script.

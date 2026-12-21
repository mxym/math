# Last-six sign overlaps in the native N12 raw040 stock

Zhang, Yongxian

Continue the [N12 040 counting argument](2026-12-21-native-N12-disjoint-040-stock.md). Write \(F\) for its distinct unit135 sources, \(D\) for those with two N12 inverses, and \(\mathcal W=\{f-d_x:f\in F,\ f_x=1\}\), where \(|\mathcal W|=12F\). On the last-six face, whenever \(|\mathcal W\cup(-\mathcal W)|\) is added to the old 040 stocks we keep the triangle-freeness and other hypotheses of the preceding count. The sign-overlap statements below need no triangle-free assumption.

## The only possible block intersection

Suppose an oriented \(w\in\mathcal W\cap(-\mathcal W)\) gives the two sources \(f,f'\). The preceding argument proves \(f'=d_x+d_y-f\) at an isolated positive edge \(xy\). Fix any one actual N12 inverse \(C\) of \(f\) and any actual N12 inverse \(C'\) of \(f'\). Name the edge so that \(x\in C\) and \(y\notin C\); the center \(y\) is an old positive root of \(b=f-1_C\). Write \(b'=f'-1_{C'}\). We have
\[
 b+b'=d_x+d_y-1_C-1_{C'} .
\]
For any actual native Hoffman block \(E\), \(d_v(E)=3\) for \(v\in E\) and \(-4\) otherwise. The last-six fixed-block [angle calculation](2026-12-21-hoffman-fixed-native-n12-general-extra/README.md) restricts \(b(E)\) to \(-12,-5,2\), and at \(-12\) the block contains no positive while at \(2\) it contains both positives and no negative. Indeed the congruence restricts the candidates to \(-19,-12,-5,2\); the missing raw121 excludes \(-19\) by adding \(1_E\), and the missing raw026 excludes a positive double in the cost-35 translate, which would occur if the \(-12\) block contained an old positive.

On \(C\), using \(b(C)=-12\) and \(d_x(C)+d_y(C)=-1\), the equation gives \(b'(C)=-11-|C\cap C'|\). The value \(-19\) (eight common sites) and the equal-block value \(-33\) are impossible. Therefore \(|C\cap C'|=1\). On \(C'\), now using \(b'(C')=-12\), the same equation gives \(b(C')=-19+7|\{x,y\}\cap C'|\). One of the two endpoints must lie in \(C'\); this yields \(b(C')=-12\). Since \(y\) is a positive of \(b\), it cannot be that endpoint. Thus
\[
 C\cap C'=\{x\},\qquad y\notin C' .
\]
These conclusions hold for every choice of inverse on either side.

A two-inverse source \(f\) has eight common positive sites, all isolated, and its four other positives are split two in each private shore. An isolated positive edge necessarily joins the two private shores. Applying the sign rule with the two inverse blocks of \(f\) would then require any one inverse block of \(f'\) to contain **both** ends of the edge, impossible by independence. Thus no two-inverse source suffers a sign collision. A one-inverse source has at most two isolated positive edges, each yielding at most two oriented flags. Therefore
\[
 |\mathcal W\cup(-\mathcal W)|\ge24F-4(F-D)=20F+4D.
\]

## Actual four-spread

Suppose an actual native four-spread with core \(C_1,\ldots,C_4\) and root \(r\) exists. No sign overlap has both sources coming from core blocks: if it did, \(C,C'\) would be two different core members and the edge would be \(ry\) by the intersection rule. The site \(y\), adjacent to \(r\), belongs to no core member. It is a positive in both \(b,b'\) (both \(f,f'\) retain the edge endpoints and \(y\) is outside both inverse blocks). For a third core member \(E\),
\[
 b(E)+b'(E)=3-4-1-1=-3.
\]
Among the three permitted angles this forces \(-5+2\), hence one of \(b,b'\) would have both positives in \(E\). Their shared positive \(y\) outside \(E\) rules this out.

Let \(F_c\) be the number of sources with a core inverse; it is exactly \(\sum_{i=1}^4 M_{C_i}\) because two core blocks meet in one. The entire stock from these sources and its negative consists of \(24F_c\) distinct vectors. More generally the overlap is an involution on the ordered flags \((f,x)\): each \(f-d_x\in-\mathcal W\) pairs with the unique flag realizing its negative. The two flags are distinct since the vector is nonzero. Each involution pair contains at least one flag with source outside \(F_c\). There are at most four such flags per source, so globally the sign loss is at most \(8(F-F_c)\). Without assuming \(L=0\),
\[
 |\mathcal W\cup(-\mathcal W)|\ge\max(20F+4D,\ 16F+8F_c).
\]

If **also \(L=0\)**, every native block contains \(r\), by the [native spread theorem](2026-12-21-native339-empty-Hoffman-four-six/README.md). Thus a possible sign-overlap edge must have its common leaf at \(r\), and a one-inverse source has at most one such isolated edge. Each source now contributes at most two overlap flags, giving sign loss at most \(2(F-D)\) in total and at most \(4(F-F_c)\) by the ordered-flag involution. Thus in this narrower case
\[
 |\mathcal W\cup(-\mathcal W)|\ge\max(22F+2D,\ 20F+4F_c).
\]
These prices replace \(20F\) in the disjoint-union count. For example with \(L=0\) and an actual spread one always has \(F_c\ge 50408\). The four-spread's previously counted extra unit vectors remain disjoint, since all vectors in this new stock have a double. No upper bound on \(G040\) or graph exclusion is inferred.

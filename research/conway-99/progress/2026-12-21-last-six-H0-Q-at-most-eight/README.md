# The surviving H=0 terminal six-type face has at most eight Q fields

Zhang, Yongxian

Stay on the rank-38 six-type face {016,020,125,127,226,337}, with arbitrary negative-triangle counts. Assume H=0 (now the only remaining H branch on this face), and use the actual nonnegative integers T=C123−99 and Q=#native339 with one negative double. The following two independent 143-coordinate row combinations give
\[
 T+\frac{66244721655145574133771357060}{82216765978502169012436846699}(Q-9)
 \ \le\ \frac{75353645958716029654871524144}{82216765978502169012436846699}<1
\]
on the whole branch, and
\[
T=0\quad\Longrightarrow\quad
Q\le\frac{4215086924499063432451765653}{470163630893850375318747550}<9.
\]
The coefficient of Q in the first row is positive. If \(Q\ge9\) then the first row implies \(T<1\), hence \(T=0\); the second is contradictory. Thus \(Q\le8\), **without** a G337 threshold and without using the previous \(Q\le10\) bound. The first row additionally gives \(T\le2\) at \(Q=7\), and \(T\le1\) at \(Q=8\).

The numerical discovery was anchored at Q=9. The published identity explicitly removes this anchor: the checker never counts Q−9 as an equality, moves its coefficient to the target, and verifies all 143 original coordinates. The first row uses the earlier joint nonsaturation, marked K, and failed-pair bounds. The second row is only in the T=0 subbranch, where E=F=M=J1=Qadj=0 and the published T0 unit-six budget and stronger zero-slot rows apply. It does not use any fixed-q rare bound, the newer crossed-one-sided lemma, or the new 042 debit.

For the standard-library replay, place `H0-Q8-high-tail.json.gz` next to `verify.py` and use the same six pinned public files as for the [H0 envelope](../2026-12-21-last-six-H0-99190-101302/README.md). The two exact identities use respectively 47 positive / 92 signed terms and 42 positive / 96 signed terms (after omitting the purely formal Q anchor). Both replayed locally. Compressed size and SHA-256:

    13787 9db80c963b3828b4f1e5b43f3a3b312bf4a1ff13c99fa77daad3a49cbdb9609c

Both conclusions are conditional on the terminal rank-38 six-type face. There is no claim of nonexistence for H=0 or for the general problem.

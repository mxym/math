# No five native true 123 fields on either no-125 fourth-entry support

Zhang, Yongxian.

**Result.** In rank 38, assume no true 018, 026 or 125. Both supports under this hypothesis are included. Then the native true 123 population N is at most four. The result is a full exclusion of N=5, not a proof of nonexistence of the Conway graph.

Suppose N=5. By the [physical endgame](https://github.com/mxym/math/commit/406fa14cf123ae4ef306521af9035d1a729fb8cf), exactly two remaining possibilities need consideration. If the unoriented true 016 population D=388, there are at least 11 unoriented true Fanos and any native Y is perpendicular to at most one. If D=389, there are at least 9 Fanos and none is perpendicular to any of the five native Ys. Every nonorthogonal native-Y/Fano product is ±7 by the actual [Fano restriction table](https://github.com/mxym/math/commit/38fba4c345cf3974f4b6dbca6aaf2f6ebfc97044). All native Ys are orthogonal to the real 016 span and have independent positive shores. Every point supports some real 016: in the notation of the [two-shell theorem](https://github.com/mxym/math/commit/d8af5c47af2f08891b078eee1e92353bba8c3058), S=6930−16D≥11s_x, s_x=70−d_x. Since D≥387, S≤738<770, whereas d_x=0 would require S≥770. No nonzero native neutral vector has norm 14 in rank 38 (the native norm-14 Fano shelf is empty). Here native means the original integral class, and all literal station vectors d_x are native.

## A physical injection, not just an orbit count

For each pair consisting of a native true Y and a nonorthogonal unoriented Fano, orient the Fano F uniquely so Y·F=7. Output Z=Y−F. It has charge one and squared norm 23+14−14=23, and it is nonnative since Y is native but a Fano is not. We claim it is a genuine signed-unit 123. Its nonnative class already rules out a literal station. The [full ordinary shell classification](../2026-12-22-123-ordinary-edge-stock/README.md) says the only remaining nonunit case is Z=d_p+F′, for a signed Fano F′ with F′(p)=−1. Thus Y=d_p+F+F′. Taking its product with F gives F′·F=−7(1+F(p)); F′=−F would make Y=d_p, and F′=F is incompatible with this equation. For distinct Fanos the absolute products are only 0,1,2,4; hence F′·F=0. By the physical [orthogonal intersection table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md), there is exactly one common negative p and one common positive q. More explicitly F(p)=−1 by the dot identity, and F′(p)=−1. At q the sum F+F′ equals 2. Thus q must be adjacent to p to keep Y unit; but then Y(p)=Y(q)=+1, giving a positive edge. This contradiction uses the actual second Fano and independence of the positive Y shore, not merely the numerical shell cost.

**No duplicate outputs.** Suppose Z=Y1−F1=Y2−F2. For equal oriented Fanos the inputs are already equal. Opposite orientations on one line are impossible since ||Y1−2F1||²=51, not 23. For distinct lines, F1·Z=−7, so F1·F2=F1·Y2+7 is a multiple of seven by the native-Y/Fano integrality. The same small Fano product table forces F1·F2=0. Consequently v=F1−F2=Y1−Y2 is a native neutral 028 with a +2 at a site x (the appropriate opposite-sign cell is nonempty by the same four-cell table). Then Z′=d_x−v is native of charge one and norm 23+28−28=23. It cannot be a station: the squared norms of station differences are 0,42,56, not 28. It cannot be another nonunit, because the raw 123 classification would give a nonzero native Fano by subtraction of a station. Thus Z′ is one of the five true native 123s. Each of Z′,Y1,Y2 is perpendicular to the real 016 span, hence so is d_x=v+Z′. But d_x·f=7 f(x) for neutral f, contrary to existence of an actual 016 through x. This proves injectivity on all the counted pairs, without using an estimate for orthogonal Fano triples.

## Exhausting the actual target inventory

Write U=G123−99−7G014 for the number of all genuine positive-charge 123 fields. The subtraction follows from the [ordinary-shell classification](../2026-12-22-123-ordinary-edge-stock/README.md): G014 counts both signs, and each such Fano has seven negative pivot stations. The image lies in the nonnative population U−5.

| D | Exact original 221 upper bound on U | Maximum nonnative supply | Required different outputs |
|---|---:|---:|---:|
| 388 | 867833/45336 | 14 | 5·(11−1)=50 |
| 389 | 1314017/45336 | 23 | 5·9=45 |

Both contradictions are strict. The two original-coordinate prices use the whole fourth/no-125 entry with N=5, E=0, D fixed. The physical injection is separate from those prices. For exact standard-library replay use the original source files and hash-pinned parent as in [the N=6 proof](https://github.com/mxym/math/commit/512a386358ed44d1fd13eacbd8fdc5478e168c7e):
```
python verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py
```


Independent cold replay of the original 221 coordinates reproduced both exact upper prices. The separate physical injection and its positive-double exception were also reviewed independently; all target counts are actual unit fields. Thus both no-125 supports now require N≤4.

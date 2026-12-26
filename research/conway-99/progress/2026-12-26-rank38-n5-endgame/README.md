# Five native 123s: D=390 excluded, and the two tight orthogonality quotas

Zhang, Yongxian. On the two rank-38 no-125 fourth-entry supports, let N=5 be the actual native 123 stock. Write D for the unoriented 016 stock, L for the number of unoriented true Fano lines. The [zero-illumination/edge theorem](https://github.com/mxym/math/commit/d8af5c47af2f08891b078eee1e92353bba8c3058) makes all five native 123s perpendicular to real 016 and independent on their positive shore. The [two-common-tip price](https://github.com/mxym/math/commit/52bd19e980cbc13d8e53f972a8324f7bfa10691c) and [preceding endpoint closure](https://github.com/mxym/math/commit/bda5cbd09e6234c612ee7b33d8ab84af10b3bbe2) left D=388,389,390.

For any one of those five Y let L0(Y) be the number of physical Fano lines perpendicular to Y. The companion computation on the same two-common-tip coloring gives
```
1000000 D + 130200 L + 744792 L0(Y) <= 390861061.
```
Use the [full Fano extension](https://github.com/mxym/math/commit/c80ed22f26d59c6873e2dae3a09c1e9e505ef9af) of the two-common-tip price; the earlier D≤390 proof alone does not contain the Fano coefficients.

The original 221-coordinate stock, with only N=5, E=0 and the specified D held fixed, gives these **unoriented** Fano prices; in every line all 221 rational residuals vanish:

| D | Exact lower bound L | Rounded | L0(Y) needed for contradiction | integer contradiction gap (scaled by one million) |
|---|---:|---:|---:|---:|
|388|30703/2800|11|2|60723|
|389|23927/2800|9|1|55531|
|390|17151/2800|7|0|50339|

Thus D=390 is completely excluded without any Fano orthogonality assumption. On D=389 **each** of the five native Ys is nonorthogonal to **every** actual Fano. On D=388 each Y omits at most one Fano. All products in the complement are ±7, since zero is the only other compatible Fano product for a native Y. These are necessary conditions; this argument alone does not exclude D=388 or D=389.

For exact standard-library verification use the same hash-pinned inputs as the [N=6 paper](https://github.com/mxym/math/commit/512a386358ed44d1fd13eacbd8fdc5478e168c7e):
```
python verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py
```


All three original-coordinate prices and the physical Fano extension independently replayed exactly, with the stated strict gaps. Consequently only D=388 and D=389 remain on N=5.

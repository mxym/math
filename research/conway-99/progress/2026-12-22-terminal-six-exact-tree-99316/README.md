# Integer closure below 99,316 on the terminal six-family face

Zhang, Yongxian

This archive closes B=G337≤99315 in the sole branch still allowing that small a value, H=0, Q=1, T=E=0. All other branches independently had B≥99328; the published upper bound is 100260. Thus the terminal-face necessary interval is **99,316 ≤ G337 ≤ 100,260** by the certified tree. No realization or resolution of other rank-38 faces is implied.

This is the same exact affine tree format as the [published 100260 top certificate](../2026-12-22-terminal-six-exact-tree-100260/README.md). Every bound row and Farkas row in the 910-node, 532-closed-leaf tree uses the one conditional hypothesis B≤99315, and every branch is rebuilt from explicit integer ranges or binary splits. It uses only old full-deck geometry and physical integer counts. It does not use a claim excluding false cap3 or double saturation.

The whole-shell integer counts, J0, GX, P, D, X, K, W, Y and the integer/private-mask coordinates are those in the previous exact top package. Here D counts positive pairs with both common neighbors negative; m5,m6,m7,m8, when used, are the same exact unordered physical companion mask counts as m0–m4. Ihalf and Rhalf use fixed-point-free native028 sign reversal and equal positive/negative edge counts. Spar=(S−1)/2 uses the published S≡Q mod 2. ndiffhalf=(N−S)/2 uses the exact integer formula N=7S−2R+4(P+GX)+2X on this slice.

Run `cat tree.b64.part* | base64 -d > tree.json.gz` to reconstruct the 640904-byte gzip, SHA-256 `75d4a6db85472278aa047e19bb48e4f149a4493a9d10cf015fda1ba1045607c0`. Pieces 01–18 are 45000 characters; 19 is 44540. Pass the same SHA-pinned 3d9c83e base verifier, its six original public inputs and this gzip to the supplied verifier. Python Fraction fallback or python-flint exact arithmetic. No numerical solver is required.

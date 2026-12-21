# Excluding the last three integers of the old terminal-six G337 interval

Zhang, Yongxian

On the rank-38 terminal six-family face, [the public lower-tail package](../2026-12-22-terminal-six-low-tail-envelope/README.md) proves `H=0,` `0<=Q<=4` and `99291<=G337<=100367.` Its only branch above 100273 is `Q=1,T=E=0.` In that branch, adding just the temporary hypothesis `G337>=100365` gives the two strict bounds `263<J0<264.` The number J0 counts genuine native 339 with their three positive singles independent, hence is an integer. Thus the revised full-face bound is `99291<=G337<=100364.` This is not an existence or nonexistence claim for rank 38 or for the graph.

No new geometric or signed-angle row enters these two duals, and there is no `GX=1` assumption. The remaining maxima from the old exact six-family package are:

| Q | T=E=0 | E=0,T>=1 | E=2 |
|---:|---:|---:|---:|
| 0 | 100073 | 99969 | excluded |
| 1 | superseded here | 100273 | 100107 |
| 2 | 100243 | 100127 | 99961 |
| 3 | 100101 | 99984 | excluded |
| 4 | 99966 | excluded | excluded |

E=4 and higher Q/H were already excluded. The old lower bound remains unchanged.

Replay with Python standard library only, passing the original public lower-tail `verify.py`, its same six pinned source archives, and this package's `H0-top-integer.json.gz`, in that order. The old verifier code is digest-pinned and only its case-row construction prefix is loaded. This gzip consists of the two exact positive-inequality/signed-equality multipliers. Gzip 14536 bytes; SHA-256 `11707d667dae1f1aabefd3bf7fe5fb4b7a76d7c0227b8743555c0b94d0679e7a`.

# 81 previously unresolved rank42 A2 e000 delta0 keys excluded

Scope: the balanced e=(0,0,0), delta=0 A2 box only. The independently replayed first screen left 347 of 5,165 normalized necessary far graphs. This package covers **43 exact sign-flip orbits, 81 distinct keys**, all members of that previous residual set. Thus these two independently replayed layers alone exclude 4,899 of 5,165 (at most 266 remain). Separate physical completion exclusions are not included in this package. No whole-box or rank exclusion is claimed.

The four JSON files contain compressed fixed integer certificates, not discovered or estimated graph instances. For each representative, a price first excludes every solution with a positive integral multiplicity in any discarded row, before all necessary active-private group multisets are generated. Every surviving single-chart case is excluded by a sparse integer price: nonnegative on all columns and strictly negative on the required total, with nonnegative multipliers on upper-bound rows. The sign-flip representative is generated using the exact label symmetry, and the earlier residual key set is retained for membership and deduplication. No solver invocation occurs.

Independent replay regenerated every chart and checked all 43 orbits, the 81 distinct keys, each compressed certificate's SHA256, and subset membership in the 347 survivors from the original complete 5,165-key screen. All exited successfully.

## Reproduction

From a checkout of this repository, extract the exact previously published case2 source without executing the earlier bundle:

```sh
git show 6c5024cce6cf6af038950798a2965fb9d45eafed:research/conway-99/progress/2026-12-22-rank42-A2-balanced-screen-and-first-hard-key.py | python3 -c 'import ast,sys,base64,gzip; t=ast.parse(sys.stdin.read()); a=next(n for n in t.body if isinstance(n,ast.Assign) and getattr(n.targets[0],"id",None)==sys.argv[1]); s=max((v.value for v in ast.walk(a.value) if isinstance(v,ast.Constant) and isinstance(v.value,str)),key=len); sys.stdout.buffer.write(gzip.decompress(base64.b64decode(s)))' BASE_B64 > case2.py
CONWAY_CASE2="$PWD/case2.py" OPENBLAS_NUM_THREADS=1 python3 research/conway-99/progress/2026-12-22-rank42-A2-e000-81-exact-coupons/verify.py
```

The verifier requires NumPy and SciPy sparse and verifies the exact pinned source SHA256 fa37403552c617148cc14cb3751f7ba67c8b1a4b072307e45f418d4f10f21af7. The final line reports 43 orbits and 81 previously unresolved keys.

For the separate e222 first physical core certificate, extract the previously published case0.py in exactly the same way from d14cde4d0bc632d67126f26a1b92e7896c8bbc08:research/conway-99/progress/2026-12-22-rank42-A2-e222-delta1-176-cores.py using the assignment BASE_BYTES, and set CONWAY_CASE0 when running [its verifier](../2026-12-22-rank42-A2-e222-first-core-exact.py). That result leaves at most 175 named cores in 144 far graphs.

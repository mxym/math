# Coverage addendum to FivePairs

The original archive and its SHA-256 are unchanged. In `05-FivePairs/strip.py`, line 8 can use `range(4*f,(dmax+3*f)//6+1)` instead of `range(4*f,dmax//6+1)`. Indeed $3b\le d_{\max}$ and $b=3i+2j+k-f$ imply $6j\le d_{\max}+3f$.

For the original four values of $m$, the only extra tuple passing the preliminary $b$ conditions is $m=6$, $n=32$, $d_{\max}=56$, $f=2$, $i=k=0$, $j=10$. It has $b=18$, $N=2$, $h+q+e\le2$ and $t\ge18$. Consequently $F=(t-N)_+\ge16$ full roots are forced, while $q\le2<2(n-19)=26$ makes a full root impossible by the FivePairs full-root test (§4, item 3). No admissible row is lost.

The independently rerun [corrected script](strip-corrected.py) has SHA-256 `d2db813969e9b80dfc648e6c7cac905ee6369331ff34d2e015f40337b4053536`. It leaves the 412 coarse profiles, 12 final rows and the complete printed output unchanged. To repeat it after verifying the original archive, run `python3 -B strip-corrected.py`. The original conclusions and native replays are unchanged.

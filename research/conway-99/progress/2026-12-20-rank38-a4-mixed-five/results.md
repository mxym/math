# Completed five-per-shore mixed exclusions

- **B13/f971 (orbit weight 4)**. 146,468 one-shore lists on each sign; 80 common surplus bins; 601,965,820 Cartesian pairs within bins before the unary screen. The unary screen retains 65,268 lists on each sign, or 126,101,224 bin-compatible pairs. The full-positive-current route tests 115,486 admissible positive internal graphs and gets 322 negative candidates after the joint mask-domain sieve, all rejected by the actual degrees. For the deficient-positive-current route, 99,692 capacity-compatible pairs precede the edge-constraint solver; 98,298 pass elementary forced-literal propagation. Eighty mod-7 systems are consistent; the exact 92 binary free-column assignments give no full binary matrix (68 systems have dimension zero, 12 have dimension one). All 80 groups completed, stop=0. No assumptions on neutral-site completion were needed.

## All five complete canonical directions

All five are excluded for **every** allowed internal edge count. The “post-unary bins” column counts the union of positive and negative profile keys (some bins may be empty on one side); it need not equal either single-shore bin count. Raw pairs are counted independently by the dot product of the unfiltered positive and negative surplus histograms. The full-rank negative survivor count refers to trials of a negative support with a particular positive internal graph and with a possible mask for each of its words, before jointly enforcing the five degrees. The deficient-positive fallback columns are after the physical capacity test. Labels are from the previous mixed orbit atlas.

|B / f|old orbit weight|lists per sign|raw bin-compatible pairs|single-shore survivors per sign|post-unary bins|bin-compatible pairs after unary|positive inner graphs|negative five-sets surviving mask existence|deficient positive pairs|consistent F7 systems|binary free assignments|joint valid|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|13-49|8|768947|117477106|248433|39156|18600269|261439|25|5348|23|28|0|
|13-824|4|201936|1145775408|94796|80|271262570|173130|766|122258|914|1174|0|
|13-971|4|146468|601965820|65268|80|126101224|115486|322|99692|80|92|0|
|27-147|4|949626|222175184|298747|36232|32612931|368036|18|5480|18|30|0|
|27-440|4|113464|326749560|52046|80|72937034|93826|236|24472|402|546|0|

Hence this batch removes five of the 491 remaining mixed orbits and 24 labelled directions (486 orbits and 5,654 labelled directions remain at this checkpoint). The graph problem and the rest of rank 38 remain open.

The program below uses no stopping budget; the stricter 50-neutral-site check is never invoked in these five completed exclusions. No bits obtained from an approximate or floating-point solution are used. The full-run counters are included below.

```text
13-49
ANCHOR pos=183285 lowPairs=5348 graphs=261439 candpairs=25 qcap=25 prescribed=0 signed=0 ok50=0
GROUPS done=39156 range=0:2147483647 emax=3 unary=248433/248433 raw=18600269
REPLAY pos=768947 neg=768947 profiles=39156 joined=0 capacity=0 mod7=23 binaryLeaves=28 binary=0 full=0 stop=0 free logic=4822 0:18 1:5
ZEROS tests=0 few=0 capacity=0 lower-rank=0 passed=0

13-824
ANCHOR pos=94796 lowPairs=122258 graphs=173130 candpairs=766 qcap=766 prescribed=0 signed=0 ok50=0
GROUPS done=80 range=0:2147483647 emax=3 unary=94796/94796 raw=271262570
REPLAY pos=201936 neg=201936 profiles=80 joined=0 capacity=0 mod7=914 binaryLeaves=1174 binary=0 full=0 stop=0 free logic=120990 0:746 1:130 2:34 3:4
ZEROS tests=0 few=0 capacity=0 lower-rank=0 passed=0

13-971
ANCHOR pos=65268 lowPairs=99692 graphs=115486 candpairs=322 qcap=322 prescribed=0 signed=0 ok50=0
GROUPS done=80 range=0:2147483647 emax=3 unary=65268/65268 raw=126101224
REPLAY pos=146468 neg=146468 profiles=80 joined=0 capacity=0 mod7=80 binaryLeaves=92 binary=0 full=0 stop=0 free logic=98298 0:68 1:12
ZEROS tests=0 few=0 capacity=0 lower-rank=0 passed=0

27-147
ANCHOR pos=267649 lowPairs=5480 graphs=368036 candpairs=18 qcap=18 prescribed=0 signed=0 ok50=0
GROUPS done=36232 range=0:2147483647 emax=3 unary=298747/298747 raw=32612931
REPLAY pos=949626 neg=949626 profiles=36232 joined=0 capacity=0 mod7=18 binaryLeaves=30 binary=0 full=0 stop=0 free logic=4344 0:10 1:6 2:2
ZEROS tests=0 few=0 capacity=0 lower-rank=0 passed=0

27-440
ANCHOR pos=52046 lowPairs=24472 graphs=93826 candpairs=236 qcap=236 prescribed=0 signed=0 ok50=0
GROUPS done=80 range=0:2147483647 emax=3 unary=52046/52046 raw=72937034
REPLAY pos=113464 neg=113464 profiles=80 joined=0 capacity=0 mod7=402 binaryLeaves=546 binary=0 full=0 stop=0 free logic=24176 0:294 1:90 2:18
ZEROS tests=0 few=0 capacity=0 lower-rank=0 passed=0

```

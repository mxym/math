# Second exact tranche: 20 of 32 exchange-twelve 127 cores excluded

Zhang, Yongxian

Use without change the unpruned 19-cell coupled outer-mask construction and verifier described in [the first tranche](README.md). Five additional zero-based source core IDs 20,21,25,26,28 now have verified pure-integer certificates. This gives **20 of 32** excluded, with the following twelve still not excluded:
```
10,11,12,16,17,18,22,23,27,29,30,31
```
In particular at least 10,11,12,17,18,23,29,30,31 are feasible in the current continuous coupled projection. This is not a graph realization or an exclusion of all same-positive unit127 differences with squared norm 24.

The included `q127_coupled_next.py` is the original integer certificate bank for these five cases. Run `python3 -B verify_127_coupled_mask.py` to check the combined nine coupled masks, and `python3 -B verify_127_outer_mask.py` for the first eleven. A complete replay regenerated every unpruned allowed column and verified negative margins of 3,445, 9,014, 8,235, 7,681, and 6,093 on IDs 20, 21, 25, 26, and 28 respectively.

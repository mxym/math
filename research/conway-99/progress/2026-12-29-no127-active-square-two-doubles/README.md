# At least 157 active clean squares must contain two double-121 edges

Zhang, Yongxian

In the rank-38 entrance with genuine 018 and no genuine 026 or 127, there are at least **157 distinct active clean-226 squares with at least two double-121 edges**, and at least **469 flags consisting of an active square and an unordered pair of its double edges**. This is a necessary configuration, not a nonexistence result.

As in the [other direction of the incidence count](https://github.com/mxym/math/commit/59aa7055d7fc84d974ebd59b0071e3187c7754e4), let g count actual positive-charge 121 fields, G count actual positive-charge 226 fields, and d count physical edges with two centered 121 directions. There are exactly G/2 active squares, at most eight per edge, and d≥g/2−693. Thus the number I of square/double-edge incidences is at least 2G−8(693−d)≥4g+2G−11088. These counts involve actual squares, not distinct roots counted as squares.

Our original-221 certificate under the same hypotheses gives the exact new price

    4g+3G/2 ≥ 30298529093426586423515727273300475554 / 2621687523800836635189418865031923 > 11556.

Its left side is integral, so I−G/2≥11557−11088=469. For each actual square S set r(S) to its number of double edges. Then I−G/2=Σ(r(S)−1)≤3 · #{S:r(S)≥2}, giving at least 157 different squares. Also Σ binom(r(S),2)≥469. Number the edges cyclically: the pairs of marked edges are precisely adjacent pairs {i,i+1} and the two opposite pairs {0,2}, {1,3}. Nothing here requires a positive lower bound on either type separately. The flag keeps its square: we do not claim every underlying edge pair is different after forgetting the square.

To verify, run `python3 -IB verify.py` from this directory in a full checkout, or supply the same five original cone inputs as in the linked certificate. It checks all rational coordinates, integer rounding and the complete local count for the sixteen binary C4 markings.

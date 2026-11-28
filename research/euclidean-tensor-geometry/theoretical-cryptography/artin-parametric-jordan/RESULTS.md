# Exact finite replays

```text
15 support panels, 697 slope calls and 83 formal root branches; nonsplit exceptional tagging PASS
121 local rank certificates, 22 tensor Jordan profiles, genuine nonreal rank drop PASS
```

The first checker uses exact Gaussian rational arithmetic to
recover the interpolation product from visible scalar projections,
tracks its formal branches through polynomial degree up to three,
and compares with original distinct trajectories. It also groups
both signs of a nonsplit exceptional parameter by a shared marker.

The second independently represents Gaussian rational matrices by
real blocks, computes local maximal determinant certificates on
integer grids, and checks ranks at real and nonreal evaluations.
It compares nilpotent tensor sums against sums of individually
standardized Jordan factors. In particular multiplication by
(x+t y) on the local algebra with (x^2=y^2=w), (xy=0) and
(w(x,y,w)=0) changes from block sizes (3,1) to (2,2) at t=±i.
The scripts are finite witnesses and not production implementations
of the two dependent implicit-algebra algorithms.

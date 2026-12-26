# A two-tip vertex deficit inequality and 17,538 different physical 016/028 contacts on the X=0 face

Zhang, Yongxian

Continue the [octad incidence theorem](https://github.com/mxym/math/commit/6b28b7a3dd05222c2d314ff9dec7821cc5882bc0) with its notation. In particular, for a matching octad O the number of true 016s having exactly two singleton contacts on O is at least 188-S_O/2+L_O, with S_O=sum_{x in O}s_x and L_O=sum_{E in O}ell_E. Each such 016 gives at least one angle seven on one of the three native 028 grid splits. On X=0, the [integral price](https://github.com/mxym/math/commit/d56283a688617e15f36e00ccde1bfaff0a3a9fcb) gives S=sum s_v=6930-16D<=98. We first show that O cannot concentrate this whole deficit.

**Two-tip lemma.** In the neighborhood of any vertex with deficit s, the family of uncovered transversal triples is a simple three-uniform family of 4s blocks. At a tip u its degree is 3 ell_vu, because there are 60 possible triples through u, and each real 016 block through u uses three. For two selected tips i,j put K=ell_vi+ell_vj and let a be the number of uncovered triples through both. Their total degrees satisfy 3K<=4s+a, since each such triple was counted twice. Each of those a triples has a *different* third tip; each of these third tips has positive degree divisible by three. Consequently 12s-3K>=3a. Combining gives K<=2s. The same bound holds for one or zero marked tips. This is purely integral and does not require i,j to be mates.

Now any vertex outside a matching octad sees at most two of its points. Hence the total deficit on crossing edges is <=2(S-S_O) by the two-tip lemma. Counting from inside gives the same total as 4S_O-2L_O: the sum of tip deficits there is 4s_v and the only internal edges are precisely the four matching edges. Therefore 3S_O<=S+L_O. Every octad must pay at least
  ceil(188-S/6+5L_O/6) >= 172
different 016s with two singletons. This count is still per octad.

**Remove duplication across octads.** Let n be the number of actual octads. There are 3n unoriented split incidences. At least 331 distinct directions on these incidences have exactly two matched edges in each shore, by the [X=0 octad price](https://github.com/mxym/math/commit/065d394840c0f7c74688e42911f243338db1de66); they are all single-grid, since different grids use disjoint positive edge pairs. Every other direction has at most two grids. With the [unrestricted raw 028 cap of 460](https://github.com/mxym/math/commit/a0ddb3617ea9b784437b19318712e1453538da37), we have 111<=n<=196: the total number of incidence slots cannot exceed 331+2(460-331)=589. The number d of double-grid axes is at most floor((3n-331)/2).

Each double-grid axis has e>=4 edges per shore, and both its shores are matchings: the four already occupied edges per shore are isolated and there is room for at most one other edge. Thus the [independent-triple price for the whole 7-angle stock](https://github.com/mxym/math/commit/39ed33f26e2254a8bd51f19eaa8596ea7e44284e) gives N7(w)<=(728-24e)/5<=126. For every octad and every 016 having two singleton contacts, mark just one available 028 split with angle seven. Different 016s do not collide on that octad. For any double-grid axis at most 126 marked physical pairs can repeat between its two octads; no single-grid pair repeats. Hence the physical number is at least
  max(86n,172n-126 floor((3n-331)/2)).
The smallest value for integer 111<=n<=196 is **17538**, at n=195. Exact reproduction:
```python
print(min((max(86*n,172*n-126*((3*n-331)//2)), n) for n in range(111,197)))
# (17538, 195)
```
All these are distinct unordered physical pairs of one actual 016 and one original 028 at absolute product seven (the two norms distinguish the constituents). The original 028s are grid directions, hence each has at least two edges per shore. This forces actual contacts, not nonexistence.
Independent arithmetic evaluation of all 86 integer values confirms the minimum 17,538 at n=195.

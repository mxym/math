# A negative-double cap opens a productive native 339 path

Zhang, Yongxian

Use actual native eigenfields in an SRG(99,14,1,2). Suppose \(g\) is a true native 236 with positive graph \(3K_2\sqcup K_1\); all three matched edges have negative caps. Let \(X\) be the six matched positive sites, \(q\) its old positive isolate and \(v=D_X-g\). Assume \(v\) has six or seven positive singles (the three original matching edges and optionally one isolated positive), and only negative doubles as defects. These are the nonliteral saturation profiles; the only zero-sharing case needed here permits at most one old zero with two old positive neighbors, one of which is \(q\). In particular an old zero cannot see two members of \(X\). Alternatively both these profile conditions may be taken explicitly as hypotheses.

For each negative double \(x\) of \(v\) which is the physical cap of a matched positive edge, there is an injective transport to an oriented productive path of a native 339, marked at an outer positive \(x\) and at a private zero link edge there. The output is either true \(J_0\) (three independent positives) or \(Q_0\) (two independent positive singles and one negative double). A private zero link edge at a positive \(x\) is a pair of adjacent zero neighbors of \(x\) which both miss every other positive site of the field. A productive path is an induced \(+1,0,+1\) path \(T\) for which \(D_T-w'\) is a true neutral 028.

## Forward map

The old site \(x\) is negative in \(g\) and sees three sites of \(X\), since \(v(x)=1-d_X(x)=-2\). Being a cap uses two contacts on one matching edge. Its other contact is on a second edge; write that edge \(mt\), where \(m\) sees \(x\), and call the uniquely missed edge \(E\). Let \(U,V\) be the endpoints of the capped edge. Thus \(X\setminus E=\{U,V,m,t\}\). Define
\[
 w'=v-D_E+d_x=D_{\{U,V,m,t\}}-g+d_x.
\]
Here \(v\) has charge four and norm 60, its edge endpoints are \(+1\), and \(x\) misses \(E\). Thus \(\|v-D_E\|^2=60+36-2(15+15)=36\), with charge two and value \(-2\) at \(x\). Adding \(d_x\) gives charge three and norm \(36+23+2(-14+4)=39\). At \(x,t,m,U,V\) the entries of \(w'\) are \(+1,+1,0,0,0\), respectively. The two visible positive sites \(x,t\) miss one another.

Any other positive comes from the optional isolated old \(v\)-positive, a \(v\)-zero adjacent to \(E\), or the old negative cap on \(E\). The optional isolate misses all of \(X\). A \(v\)-zero adjacent to \(E\) is an old \(g\)-negative seeing exactly one old \(X\) site: an old \(g\)-zero adjacent to \(X\) was not \(v\)-zero. The old cap, if yielding a \(+1\), is \(v=-1\), and as old \(g\)-negative it sees exactly two \(X\) sites, precisely \(E\). These possible other positives therefore miss the four old \(X\setminus E\) sites, and survive as positive only if they miss \(x\). (The other old negative double, if any, cannot become positive because the edge shift adds at most two.) Any third positive is therefore independent of \(x,t\). The defect budget \(\|w'\|^2+\sum w'=6\) and the two visible positive singles force exactly either two positive singles and one negative double, or three positive singles with no doubles. In both types \(U,V\) are adjacent private zero neighbors of \(x\).

Finally, the displayed productive path \(T=x,m,t\) satisfies
\[
 D_T-w'=g-D_{\{U,V\}},
\]
the negative of the true 028 obtained by reflecting the good positive edge \(UV\) of \(g\). At a fixed marked path and pair \(U,V\), recover \(g=D_{\{U,V,m,t\}}+d_x-w'\), then \(v\), its double \(x\), and its uniquely missed edge from this field. The recovery is shared across both input profiles, with no double use.

## Capacity and a second readback

At true \(J_0\), \(x\) has four zero neighbors. On deleting \(m\), the remaining three zero slots contain at most one link edge because \(N(x)\) is a matching. At \(Q_0\), \(x\) has at most five zero neighbors: the other positive is nonadjacent, the field equation needs negative weighted degree ten, and there is at most one negative double. After deleting \(m\) there are at most two link edges. If \(P\) and \(P_{Q_0}\) count unordered productive paths, respectively, the number of bad-cap flags in the stated source union is at most \(2P+4P_{Q_0}\). The sharper direct inventory only keeps paths with an outer private zero link pair. There is no numerical bound on this population asserted here.

For the true \(J_0\) output one may also read the mark from a zero-cap edge. Reflect its triangle \(\{x,U,V\}\): \(F=D_{\{x,U,V\}}-w'\) has charge zero, norm 28, and is true. An outside vertex touches at most one vertex of this triangle, and the other two old positives miss the entire triangle. The positive edge \(UV\) in \(F\) is isolated and has cap \(x\) at zero. The triangle and \(w'\) are recoverable from the marked edge. Thus at most two bad-cap flags use each such physical (genuine native 028, isolated zero-capped edge) flag; the inverse still requires one of the at most two productive paths with outer endpoint \(x\).

If \(v\) has two negative doubles both missing the same edge, the output for the cap double still has a negative double at the second site (the two doubles cannot be adjacent here, which would put a \(-3\) in \(w'\) despite the two displayed positives). It is then in \(Q_0\), not \(J_0\).

## Why this prices rather than ignores the bad caps

Let \(A,B,L\) be the six-positive, seven-positive and literal/octad saturated input populations. Let \(b\) count the negative-double cap flags in the first two profiles. Reflecting away a positive matched edge in \(v\) ordinarily gives a true 236 and an isolated positive cap. A double that is a cap can invalidate this flag at its capped edge and at its missed edge only. A six-positive \(v\) contributes at least \(3-2b(v)\) such flags. For a seven-positive \(v\) without a bad cap, the additional isolated old \(v\)-positive can meet a newly positive cap for at most one reversed edge: it was an old degree-one negative of \(g\), and each such cap is an old negative. Thus it contributes at least two. The same lower bound with debit \(2b(v)\) holds when its unique double caps an edge. Literal 460 contributes four isolated-positive-cap flags per octad, which equals the number of literal saturated inputs. The six- and seven-positive \(v\)'s recover their input from their three matching edges. Flags recover \(v\) by adding back the displayed edge, so adding across disjoint profiles is valid. The resulting lower demand is \(3A+2B+L-2b\), subject to the profile hypotheses and not a claim that the debit is small enough to close a branch.

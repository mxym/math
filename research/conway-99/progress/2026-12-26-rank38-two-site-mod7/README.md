# A second station-pair residue on the entire fourth no-125 face

Zhang, Yongxian

In the two rank-38 fourth-branch supports with no genuine 125 (and hence no genuine 018 or 026, with native Hoffman absent), set D=G016/2, L=G014/2, U=G123−99−14L, g=G121, h=G222−2L, b=G226, e=G020/2, z=G333, v=G228. Let C=C028/2, N and E the total and positive-edge genuine native 123 fields, J the number of their positively capped negative edges, I=98406 a1023 and Q=8316 a3084. On the full two-support domain, without fixing N,D,L,E:
```
1 − U + 4g + 3h + b + 2e + z ≡ 0  (mod 7).
```
This is a genuinely different linear condition than reduction of the previously proved scalar C042/2 mod-49 cut. The latter alone already gives b≡D+3e−z−2v modulo 7. One may impose both simultaneously; they are not independent modulus-49 constraints.

Proof. The raw native atom a150 is the ordered nonedge chart [0,'C',[-7,105,1,3]] and a59 is [0,'C',[-8,114,1,2]]. The graph has 99·84=8316 ordered nonedges. Multiplying each average by 8316 counts physical pairs of a labelled nonedge and its native field attaining the stated descriptor, and gives an integer. The station-translation normalization is a bijection on fields and does not alter its count. In particular B=8316(a150−a59) is an integer. In the ordered coordinates (1,N,D,L,E,U,g,C,I,Q,h,b,e,z,v,J), the exact coefficients of 7B are
```
(-26040582,-297801,45318,89796,-32515,-1014,5022,58310,-32130,-32515,816,1602,3666,384,-1869,385).
```
The checker verifies the 221-coordinate residual belongs to the rational span of the published universal physical equalities, including the completed source triple profiles. It deliberately discards Dfield,Nfield,Edata,LF,saturated and uses no inequalities or fixed values of these parameters. Negate the coefficients and reduce modulo 7.

Replay: `python verify.py FOUR-LAYER-PROOF no024 fourthstrong H0 nine n4six ordinary123-full native123-colors` using the same seven proof directories as [the general 17-price replay](https://github.com/mxym/math/commit/99c1a9ae5742304ae144ec8875d9b4803bb11e34), with its directory as the extra first argument. The original atlas, hashes and all signed rows are reloaded. This is an arithmetic restriction on candidates, not an existence or nonexistence conclusion.

# A signed Fano cannot cross the three positive sides of a matched cube frame in three opposite pairs

Zhang, Yongxian

In any graph with the Conway parameters, fix a genuine signed matched frame of three 8-station cubes, with four positive and four negative sites in each cube. There exists **no genuine signed 014 (Fano)** meeting the frame in one positive and one negative Fano point on each *positive cube side* and no other point. Both Fano signs are included. The conclusion does not require a common outer root, a 337, a rank, or any shell absence.

Consequently, for each fixed physical frame, frame sign and common exterior root, the actual common-slot triangles of three pairwise half-distance-eight 337s have **no centroid pair at half-distance seven**, even when neither their four-neighbor slots nor their secondary positive triples are required to agree. The previous [Fano exchange/prism theorem](https://github.com/mxym/math/commit/8006ecfe8d6e9764ead8ae310e282bd0c2bf80e4) says every such exchange must change all three secondary positives. Its difference on the frame would be precisely the forbidden six-point pattern. If two centers on a common signed frame have different exterior roots, the same signed-mass argument still forces **unchanged secondary triples** for any Fano exchange; the unchanged case with differing roots is *not* closed by the prism theorem. None of these assertions excludes all common-slot triangles or the entire graph.

## Genuine geometry before enumeration

Write U for the 24 frame sites and X,Y for its three positive and three negative Fano sites, respectively. The 14-point Fano has independent shores of seven points supporting a symmetric 2-(7,4,2) design. Every other site is in its independent 15-point blind set W (no Fano neighbors) or meets one point on each shore and three in W. Fano sites have no blind neighbors. See the [Fano and signed mass identities](https://github.com/mxym/math/commit/1678e956f042a4fe8ccd210bef0ba7e4f192006c). In particular, for every neutral field h, the identity ∑_W h=3∑_F h applies here with F the unsigned 14-support: it follows by pairing h's minus-four equation with the unsigned Fano indicator, whose neighbor row is 4 on F, 0 on W, and 2 elsewhere (and ∑h=0). Indeed −4∑_F h=4∑_F h+2(−∑_F h−∑_W h). At each negative cube side all four sites meet X or Y, since each misses just one positive site and their two selected sites are different. Thus B=W∩U is in the positive sides and avoids X,Y. Apply the identity to the real neutral h=w_i−w_j, the difference of the signed cube indicators of cubes i,j. Since each cube contributes two to ∑_F w_i, all three positive sides have the same number m of B points. Only m=0,1,2 are possible. The m=2 alternative is impossible: the six B exhaust half the 12 positive sites, whose induced sign-preserving matchings are 2-regular. Independence of B forces every positive site outside B to have both neighbors in B, contrary to X being Fano sites. The remaining m cases are not assumed to be realized.

The [matched cube normalization](https://github.com/mxym/math/commit/25855e5a5449b64ff3b59edb84ee64b0866b9bcf) provides a covering list of 232 labelled 24-site cores. On each core every exterior point has one of these masks: (i) one positive neighbor in each cube, none negative; (ii) sign reversal of (i); or (iii) on each cube either no neighbor or exactly one neighbor of each sign. This follows from the [genuine cube shadows](https://github.com/mxym/math/commit/8e615505ef386c1183023387f31f865aee34a131): there is at most one neighbor per side and the signed difference of its positive and negative degrees is independent of the cube. We use these as necessary masks only. Full codegrees in the whole graph are 1 on an edge and 2 off an edge.

## Exact covering on 32 sites

Loop over unordered X,Y (Fano reversal is free), one site per positive cube side, both independent. Put B on the three sides as above; B misses X,Y and their neighbors and is independent. For each cube site i the number of required neighbors among the four *new* positive Fano sites is
```
(0 on X or B, 4 on Y, 1 elsewhere) − |N_U(i)∩X|.
```
On each negative cube side only the unique site missing that cube's x_i has a positive remainder: every other site already meets x_i. Use the external frame masks to partition all required multiplicities into four unlabeled masks (allow repetitions and empty masks). Enforce remaining positive codegrees among a new site's neighbors and at most one common site on its incident edges; enforce that two Fano positives have no common neighbor outside the Fano negative shore, also for a previous positive on X. Repeat with signs exchanged. The four positive and four negative masks plus the six sites X,Y specify the first three rows and columns of the 7-by-7 Fano incidence matrix. Fill the lower 4-by-4 freely, requiring each full positive row has four entries and each pair intersects in two. Check the codegree upper bound on all pairs of the resulting 32-site graph G. Cube/Fano interior incidences are known, not arbitrary incidences being suppressed.

| m | (X,Y,B) | both mask partitions exist | pairs of partitions | completed Fano fills | 32-site boards | a required row has no column | integer-price contradictions |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 16128 | 391 | 17749 | 832 | 76 | 68 | 8 |
| 1 | 128 | 118 | 61234 | 2404 | 34 | 34 | 0 |

For each board enumerate a superset of all possible 32-site neighbor masks of the remaining 67 sites, each flagged as blind or visible. Their 24-site part is one of the above frame masks. A blind mask misses F and B; a visible mask has exactly one Fano neighbor of each sign. If two selected neighbors have no remaining common-neighbor place, or a selected neighbor already shares two neighbors with this putative adjacent site, discard the mask. Then require:
- total 67; total blind 15−|B|;
- the number selecting i is 14−deg_G(i);
- the number of blind sites selecting i is 3 on a site outside F∪B and 0 on F∪B, minus the number of its already present B neighbors;
- for each pair i,j with remaining positive codegree, the number of masks containing both is 2−A_ij−|N_G(i)∩N_G(j)|.

These are necessary equalities for nonnegative counts, including if the exterior graph has additional restrictions. In 102 boards some positive right-hand side has no possible column. For the remaining eight, the checker supplies an integer row price depending only on the actual adjacency and X,Y,B, verifies its dot product on **every** enumerated column is nonnegative and on the right side is negative. No numeric solver, randomization, or downloaded certificates are used in replay. The compressed payload is just JSON lists of signed integer row coefficients, keyed by board hash. Reproduce with Python 3.10+ and `python3 -I verify.py`.

```python
from itertools import product,permutations,combinations
from collections import Counter
A4=list(permutations(range(4))); c4=(1,2,3,0); Id=(0,1,2,3)
def comp(a,b):return tuple(a[j] for j in b)
def inv(a):return tuple(a.index(i) for i in Id)
def conj(a,g):return comp(comp(g,a),inv(g))
c4s={conj(c4,g) for g in A4};Z4=[g for g in A4 if conj(c4,g)==c4]
def pars():
 for sc,pp,pm in product(c4s,A4,A4):
  sec=comp(inv(sc),comp(pm,comp(c4,inv(pp))))
  if sec not in c4s:continue
  if min(tuple(conj(i,g) for i in (sc,pp,pm))for g in Z4)!=(sc,pp,pm):continue
  yield (sc,pp,pm)
def board(par):
 sc,pp,pm=par;adj=[0]*24
 def add(i,j):adj[i]|=1<<j;adj[j]|=1<<i
 for i,ss in enumerate([Id,c4,sc]):
  for a,b in product(Id,repeat=2):
   if ss[a]!=b:add(8*i+a,8*i+4+b)
 for i,j,k in ((0,1,(Id,Id)),(0,2,(Id,Id)),(1,2,(pp,pm))):
  for sign in Id[:2]:
   for u,v in enumerate(k[sign]):add(8*i+4*sign+u,8*j+4*sign+v)
 return adj

C=lambda n:n.bit_count()
PC=sum(15<<(8*i)for i in range(3));CC=PC<<4;ALL=(1<<24)-1
def bits(s):
 while s:
  b=s&-s;yield b.bit_length()-1;s-=b
def cover(par,take):
 a=board(par);paircap=lambda i,j:2-((a[i]>>j)&1)-C(a[i]&a[j])
 opts={}
 def masks(x,y,B):
  # binary+x in 3 cubeshore sites. Need cover residues to F+, exactly 4 exterior sites. Core true F- sites need four, each zero singles one.
  req=[(0 if (x|B)>>i&1 else 4 if y>>i&1 else 1)-C(gr&x)for i,gr in enumerate(a)]
  if any(v<0 or v>4 for v in req):return []
  ms=[]
  for cube in range(3):
   e8=8*cube;P=[i for i in range(e8,e8+4)if req[i]>0]
   neg=[i for i in range(e8+4,e8+8)if req[i]>0];assert len(neg)==1
   ms.append((P,neg[0]))
  raws=set()
  for zz in product(*(list([0])+[(1<<i)|(1<<n)for i in p]for p,n in ms)):raws.add(sum(zz))
  raws.add(sum(1<<n for p,n in ms))
  for zz in product(*(p for p,n in ms)):raws.add(sum(1<<i for i in zz))
  def good(s):
   if any(C(a[i]&s)>1 for i in bits(s))or any(paircap(i,j)<=0 for i,j in combinations(bits(s),2)):return False
   # remote same Fano pair and every core F+ use 2 common negatives exclusively. 
   if any(a[i]&s&~y for i in bits(x)):return False
   return True
  raw=sorted(s for s in raws if good(s));rs=set(raw)
  r0=sum(1<<i for i,n in enumerate(req)if n)
  r1=sum(1<<i for i,n in enumerate(req)if n>1);r2=sum(1<<i for i,n in enumerate(req)if n>2);r3=sum(1<<i for i,n in enumerate(req)if n>3)
  out=[]
  def rec(base,c0,c1,c2,c3,pre):
   n=4-len(pre)
   if n==1:
    if c1 or c2 or c3 or c0 not in rs or c0<base:return
    if any((s&c0&~y)or C(s&c0)>2 for s in pre):return
    out.append((*pre,c0));return
   allreq=(c0,c1,c2,c3)[n-1]
   for s in raw:
    if s<base or s&~c0 or allreq&~s :continue
    if any((s&t&~y)or C(s&t)>2 for t in pre):continue
    rec(s,c0&(~s|c1),c1&(~s|c2),c2&(~s|c3),c3&~s,(*pre,s))
  rec(0,r0,r1,r2,r3,())
  return out
 ct=Counter();XPlist=[(x,sum(1<<(8*i+j)for i,j in enumerate(x)))for x in product(Id,repeat=3)]
 for (xp,x),(yp,y) in combinations(XPlist,2):
  if x&y or any(a[i]&x for i in bits(x))or any(a[i]&y for i in bits(y)):continue
  if any(C(w&x)>1 or C(w&y)>1 for i,w in enumerate(a)if not((x|y)>>i&1)):continue
  for bs in ([0],[[j for j in range(8*i,8*i+4)if not((x|y)>>j&1)and not a[j]&(x|y)]for i in range(3)]):
   if bs==[0]:Bs=[0]
   else:Bs=[sum(1<<v for v in q)for q in product(*bs)]
   for B in Bs:
    if any(a[i]&B for i in bits(B)):continue
    ct[0,C(B)//3]+=1
    plus=masks(x,y,B);minus=masks(y,x,B)
    if not(plus and minus):continue
    ct[1,C(B)//3]+=1;ct[2,C(B)//3]+=len(plus)*len(minus)
    if take and (len(plus)*len(minus)):
     yield (par,x,y,B,plus,minus)
 yield ct

def fills(a,x,y,plus,minus):
 xx=list(bits(x));yy=list(bits(y))
 t0=[sum(1<<j for j,u in enumerate(yy)if a[ix]>>u&1) for ix in xx]
 t0=[p+sum(1<<(3+j)for j,q in enumerate(minus)if (q>>ix)&1)for p,ix in zip(t0,xx)]
 if any(C(p)!=4 for p in t0)or any(C(p&q)!=2 for p,q in combinations(t0,2)):return
 s0=[sum(1<<j for j,u in enumerate(yy)if p>>u&1)for p in plus]
 options=[[p|(m<<3)for m in range(16)if C(p)+C(m)==4 and all(C((p|(m<<3))&u)==2 for u in t0)]for p in s0]
 for S in product(*options):
  if any(C(p&q)!=2 for p,q in combinations(S,2)):continue
  aa=a[:]+[0]*8
  for j,s in enumerate((*plus,*minus)):
   aa[24+j]=s
   for i in bits(s):aa[i]|=1<<(24+j)
  for j,p in enumerate(S):
   for i in bits(p>>3):aa[24+j]|=1<<(28+i);aa[28+i]|=1<<(24+j)
  yield aa
from functools import lru_cache
import hashlib,base64,json,zlib
PR=json.loads(zlib.decompress(base64.b85decode("c-pO)OLE;h4u<!Vv0Oy}BuMsFQg@)|Cc1j>jVI5s<J?R#v0#bPAwl575B~SZ4M#ur^E{xHQSltLUt_ON?MJ=&=;uYFFwgVp;~1sQ(zq2yoUJ!}+K>PI{8_eE|Ji=R24%{XwvRUCTI1R_kiWcrRF-Rx>xk==QBB_lF^U@U9*`PM?%0Ppjh=?SZExx8`lE>P2q_+6%{wiA3TNCQ3Zs_oL*K4)1G^gXQ>agxOb2v2EO&GjJZu@g#H(F?5Nt#rn-1vubzPWz3s@fvc~uuO`i6FuSwqz)Q@%b>4HT#8=cc^HI+a;B==!}WZ`s(n>3t~T-)@HdGO<~-bvNqPe9+j~98~5uhPkzbhd}%ZHd>v=x){K+*=Y41xFyg0XQ(Wz+5*A6WTR@$XSMknp^ATe*TSdJFb($ixwtEVVYAIspW2MXt2R=dY9o4$cg4AG49K5Ux7sc9q8Snw!xl7$EeK`#A48{uvVMy~)Bv;DBc#(&Vl6E3fQ`~%0kmjA_HSX|x?P7~3FAs}ZTVr6H;NhEXNEL3f3!S?wde3U(-K$NWOcP*FKQIIAscDWX4wGD5GUCtqlCss)lpRBVYSef=m3j<Ds8ivCW;Uynqf%X`xP^1WpBaeN3x@7@p?Mey_xr#_)a|g&-UY}<Dm24-h?B^Q^ivS?hD3_SH&{gO;_oo(Y&#r&#c_%oFE+Obw95C8-`#6Z6@<OJ(|<Q#%D%blqWs>&bRdN5FJ4#34ik_<o_5jGKg?M#EsuWgleEdycrb9jcpOC3K82V#fL>|*Eq9X9JzHPcWzYQa$$mTW7f#d$)01n?~&#a6i|8uyduCJX_Rv$c{o7VH~iknR3=<$P5~vzfPtDBTk(Z}5d>&%aD?nzzSqt9#MLqcIAPQw)0+HyvUtyF+I(kf@avW22`kjKS_YMs$r9|gT>`?$V+s1qZT9qpNM8svDE%_SlcbjR{z=RnmW__AE}6_V$*wu?&!%HT9OY%GMv9?g(DGI)N%sh9i2#nmfIRY6@5@^E##*PiC9UpN#<-AJ@C7Rlt%N8cyoN}X_6VPefWk&vDp6esR;mGczz_yk34NCc^KA`&8%wd*za>cA<8|*}33Bqod_O$PbItpjqtJzof$=#A`&D_Az3nHL9nMF9HgCZQj_0}R(dqeD6#}L~{J(Ehh$Z}t|CJ+k$&vXLDE=rv@{%Jn=wo%10w69v-c^Vjzp4;;sSpE+iVp)x%YFZ%LU<-UzKRbFsZk@-HIFQ*$IRf>IH5mikC}Qv#fEDI$+1)x7CEXcQdfA+ieo}^jF2ko7)l7aJ2BG1U=+7{kcz;mpq>dPwIwt#^hHf+poP?p#I0!$AO5T6pct*L^f5hQ)>9dYHyuxr#i}}N%SXzPnUIr=^13WEqGS*Rf}%ca5LFi+6x>$~Iqp%bk1JISnpmDuXbfE9A_B=#sXXywrNQB1ffpXu;*b+WJ(NwZ7G<?ILbsg)4vCNvmI{iXB*_9(Sy%!Wifb}cp<>K5s`#A|!~oZh1X*wha<>d3<1a$wdG0#rT}nMq*7gPH*k?Uqzjoa3QO4O?y`|_}$G!J5kNG@L1-{PfobzwV5DOekgDhc<A}uMxUn%0oc%#VbWfn!8E5E16ONIobH5r^D{6>)_LxLYI0&`?EnhdFLGDKqEWk^XG0wF`X7j3P_AxG$4j&S0_SpZ9hKq?bV(SiXN)g_@pvK64!b<oOO8rv6rvUCZ*pfCdoZOIcCDx4yNb1=KK*Zd!;OIF)4LZH})*&MW%|EW(x6qEp~p}_0!OO8m6M0L*G&?W^!smxF+Sdt9=i$I|e7!nFS+Y|Gm=@WmZA>djm^-0CmcJP}piLPVyBrW@u7OH|jX_XKr<YFs*W2$6^7WtqrVgwgS+Lp?r2P1kSA_+5{Fp@sOh$MrgkCO%J;zy!|$^uD-$QP1?^+%Gp^&-jh0AAxf&wKQvJS=Jij%Pe=)OPHZ+g+bi{C>B_yR<QM%|rf^r9wN|8yYLoQHdd{E=1MUOY?uNz}l7}q(N!8c2V-%4eRZaybz89o$$CHnt13*&C|}Em<QJVIXX<4<J0Cz*Ih2AaYLI3NAJf&$2?%j-rq$hY^M{yPEe8@R?D9qzZoqjT+)D?xwTqZ?PBwD!XGwc5`U6NINmS7y^UVZ)=ya>-ZHmC<ll`CcN8?YyWm;taoyvP$@XVR{(l4O7WmA5FWbFeAdM;H=uP7}g1>DVeQ-97F#k%^*aOa#<<R_U>MwMS6mDC_I#243obIsdtB;8$N>F7NFYm+CP5T8S$XISbPpO$1B|DALT{=Uf;9F?=v5NY|K@E9&p(4-yp$_TUXvVn`<|uS%0Om;xV5$w3dqHG@eQZQ|^_MC9)``@cx?A6GDMC!(*%TMMth?kqJfgsOJe%t<P7&^6tHgPfo)E?9QIDFZk!)4a;7pmYoQFp){jjItGYJbNPK848(MZKt^8nBehQ=pA*AYGCY9+zz6}Hf@$l!GfnYN_>?MYuo_o6bQxM&qG*(Q3qm?3+qByLMxX*vSPR_$mVnJJOIjwzD8$`O|A4}I!HH5uKrPb_Z@W03ccgpPaP5PDwE&ca^m_q+}~sPT1(&cm`Z2&@mBLhgE<c-~F=S7{;3Elp&7_-cZYZ}3rH_^|!W=I$Gf2iYKgmU^Ek(!SMrxN0@zG4-c|>xGZ@2eHSAkJQyQIuw&Rd2sD~V6V6#a@dQlN<afc&tG|Qr8`tCJJunD6f(ay-`nBeF;(b&W#1AXo@}3b$2hxgj)Rht^zGmZ%0deyS~BbaUi`o<$r5yWJE_KB8^`4#sQ7k%-R44y%fpaB5?}$1HWMi8`+cz}53C#`wzJg}O_t_~ChJ*kpl7Rf0lxb!NfXI#<s_^B;3)q=oR+ZAPC3r2N6JZ@DK-i6ph~*Ok=>)~e5^r=Jf%~q=c8qLJ{Qgokz*;`lQ;8)7l)rl&CKH}H$pnDlk2zBX<Vn%b)8OkN31c1Q}r1}2@@a4aRAl-VyF1O{{uJ%Mg;")))
used=set()
@lru_cache(maxsize=1)
def mask24(P):
 a=board(P);r={(i,j):2-((a[i]>>j)&1)-C(a[i]&a[j])for i,j in combinations(range(24),2)}
 pp=[0,*[1<<i|1<<(j+4)for i,j in product(Id,repeat=2)]]
 ms=[]
 for tp in (pp,[1<<i for i in Id],[1<<(i+4)for i in Id]):
  for i,j,k in product(tp,repeat=3):
   s=i|j<<8|k<<16;li=list(bits(s))
   if any(C(a[l]&s)>1 for l in li)or any(r[y,z]<=0 for y,z in combinations(li,2)):continue
   ms.append(s)
 return ms
def test(P,G,x,y,B):
 n=32; F=x|y|(255<<24);rem={(i,j):2-(G[i]>>j&1)-C(G[i]&G[j])for i,j in combinations(range(n),2)}
 assert min(rem.values())>=0
 forb=[sum(1<<j for j in range(n)if j!=i and not rem[min(i,j),max(i,j)])for i in range(n)]
 idx={v:66+k for k,v in enumerate(ij for ij,r in rem.items()if r)}
 rhs=[67,15-C(B),*[14-C(g)for g in G],*[3*int(not((B|F)>>i&1))-C(G[i]&B)for i in range(n)],*[rem[v]for v in idx]];assert min(rhs)>=0
 key=hashlib.sha256(repr((tuple(G),x,y,B)).encode()).hexdigest()
 price=dict(PR.get(key,[]));hits=set();nc=0;seen=set()
 for s in mask24(P):
  dx=C(s&x);dy=C(s&y)
  if max(dx,dy)>1:continue
  for w in (0,1):
   if w and s&(x|y|B):continue
   pk=(0,)if w or dx else tuple(1<<i for i in range(24,28))
   mk=(0,)if w or dy else tuple(1<<i for i in range(28,32))
   for p,m in product(pk,mk):
    ss=s|p|m;li=list(bits(ss))
    if any(forb[i]&ss or C(G[i]&ss)>1 for i in li):continue
    row=[0,*([1] if w else []),*[2+i for i in li],*([34+i for i in li] if w else []),*[idx[ij]for ij in combinations(li,2)]]
    hits.update(row);nc+=1
    if price:assert sum(price.get(v,0)for v in row)>=0
 assert nc
 if any(b and i not in hits for i,b in enumerate(rhs)):return 'empty'
 assert price and sum(p*rhs[i]for i,p in price.items())<0
 used.add(key);return 'price'
def main():
 O=Counter();P=list(pars());assert len(P)==232
 for pp in P:
  a=board(pp)
  for it in cover(pp,True):
   if isinstance(it,Counter):O.update(it);continue
   par,x,y,B,pl,mi=it;k=C(B)//3
   for plus,minus in product(pl,mi):
    for G in fills(a,x,y,plus,minus):
     O['fano',k]+=1
     if any(C(G[i]&G[j])>2-((G[i]>>j)&1)for i,j in combinations(range(32),2)):continue
     O['physical',k]+=1;O[test(par,G,x,y,B),k]+=1
 for j,t in enumerate([(0,1,2,'fano','physical','empty','price')]*2):
  a=[O[k,j]for k in t];assert a==([16128,391,17749,832,76,68,8],[128,118,61234,2404,34,34,0])[j];print(j,*a)
 assert used==set(PR) and len(used)==8
 print("PASS: all 110 actual 32-site extension boards are impossible")
if __name__=='__main__':main()

```

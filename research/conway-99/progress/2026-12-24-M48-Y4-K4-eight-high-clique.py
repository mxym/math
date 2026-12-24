from itertools import product,combinations,combinations_with_replacement
from collections import Counter,defaultdict
from functools import cache
pairs=list(combinations(range(4),2))
def occ(b,k):return b>>k&1
def info(z):
 h,L,p,S,Q,X,Z,O=z;i=sum(S)+p;l=4-L.bit_count();return h,l,i,p,54-7*(2*l+i+p),Q.bit_count()
@cache
def named():
 Z=[]
 for h,L,p in product((0,2),range(16),range(2)):
  l=4-L.bit_count()
  for S in product(range(4),repeat=4):
   i=sum(S)+p;sc=54-7*(2*l+i+p)
   if sc not in (-2,5,12,19) or sc==19 and h!=0 or sc==-2 and (h,l)!=(0,4):continue
   o=i+(4 if h==0 else -3)
   if not 0<=o<=22-i:continue
   for Q in range(64):
    if any(occ(L,k)*occ(L,j)and not 3<=i-S[k]-S[j]+occ(Q,ki)<=4 for ki,(k,j)in enumerate(pairs)):continue
    X=tuple((8 if occ(L,k)else 1)-i+S[k]-sum(occ(Q,t)for t,jk in enumerate(pairs)if k in jk)for k in range(4))
    if min(X)<0 or max(X)>9:continue
    z=22-i-o-Q.bit_count()-sum(X)
    if 0<=z<=20 and (not p or z<=12):Z.append((h,L,p,S,Q,X,z,o))
 return Z

from fractions import Fraction as F
from math import lcm
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mv(A,x):return [dot(r,x)for r in A]
def inv(M):
 n=len(M);A=[[F(t)for t in r]+[F(i==j)for j in range(n)]for i,r in enumerate(M)]
 for i in range(n):
  d=A[i][i];assert d>0;A[i]=[v/d for v in A[i]]
  for j in range(n):
   if j!=i and A[j][i]:
    t=A[j][i];A[j]=[q-t*v for q,v in zip(A[j],A[i])]
 return [z[n:]for z in A]
def gram(e):
 T=[set(range(4))]+[set(range(4))-{j}for j in range(4)for t in range(3)]+[set(x)for x in pairs]
 A=[[0]*25 for i in range(25)]
 def put(i,j,x):A[i][j]=A[j][i]=x
 for j,h in enumerate([-9,1,2,2,2,2]+[1]*19):put(0,j,-11*h)
 put(1,1,37)
 for j in range(4):
  put(1,2+j,-10)
  for k in range(j,4):put(2+j,2+k,22 if j==k else 8)
 for i,t in enumerate(T):
  put(1,6+i,9 if i<13 else 2)
  for j in range(4):put(2+j,6+i,4-7*(j in t))
  for j in range(i,len(T)):
   if i==j:v=23
   elif t&T[j]:v=2
   else:
    U=t if 0 in t else T[j];v=2-7*occ(e,next(x for x in U if x)-1)
   put(i+6,j+6,v)
 return A
def vector(z):
 h,L,p,S,Q,X,Z,O=z
 return [-22,4 if not h else -3,*[8 if occ(L,j)else 1 for j in range(4)],4-7*p,*[4-F(7*k,3)for k in S for _ in range(3)],*[4-7*occ(Q,j)for j in range(6)]]
import json,zlib,base64,itertools
def eper(e,perm):
 def oldbit(i,j):
  p={i,j};q=p if 0 in p else set(range(4))-p
  return occ(e,next(v for v in q if v)-1)
 return sum(oldbit(perm[0],perm[j])<<(j-1) for j in (1,2,3))
def transform(z,pm):
 h,L,p,S,Q,X,E,O=z
 return h,sum(occ(L,j)<<i for i,j in enumerate(pm)),p,tuple(S[j]for j in pm),sum(occ(Q,pairs.index(tuple(sorted((pm[k],pm[l])))))<<i for i,(k,l)in enumerate(pairs)),tuple(X[j]for j in pm),E,O
def orbits(e):
 perms=[pm for pm in itertools.permutations(range(4)) if eper(e,pm)==e]
 return sorted({min(transform(z,pm)for pm in perms)for z in named()if z[1].bit_count()==3})
def constructs(e,pp):
 p0,S,Q,XX,Z,OO=pp[2:];stk=[p0,*[int(t<k)for k in S for t in range(3)],*[occ(Q,k)for k in range(6)]];D=[*XX,Z,OO];size=[9,9,9,9,20,24]
 cats=[[0]]
 for j,s in enumerate(S):
  st=1+3*j;cats.extend(g for g in [list(range(st,st+s)),list(range(st+s,st+3))]if g)
 cats+=[[k]for k in range(13,19)]
 ng=len(cats);ids=lambda a:next(i for i,g in enumerate(cats)if a in g);ix=[ids(i)for i in range(19)]
 edge=[[]for k in range(19)];pn=[[0]*6 for k in range(19)];pn[0]=[0,0,0,0,8,6]
 for j in range(4):
  for k in range(3):a=1+3*j+k;pn[a][j]=4;pn[a][4:]=[4,6]
 for k,P in enumerate(pairs):
  opp=set(range(4))-set(P);pos=P if 0 in P else opp;ee=occ(e,next(v for v in pos if v)-1);a=13+k
  if ee:edge[a]=[13+pairs.index(tuple(sorted(opp)))]
  for v in opp:pn[a][v]=4-ee
  pn[a][4:]=[4+ee,2]
 Bn=[[sum(b in cats[j]for b in edge[a])for j in range(ng)]for a in range(19)]
 A=[[sum(1 for a in g for b in edge[a]if b in h)for h in cats]for g in cats]
 pairv=[(g,h)for h in range(ng)for g in range(h+1)]
 tar=[v for j,sz in enumerate(size)for v in [sz,*[sum(pn[a][j]for a in g)for g in cats],D[j]]]
 tar += [12*(g==h)*len(cats[g])+2*len(cats[g])*len(cats[h])-A[g][h]-sum(row[g]*row[h]for row in Bn) for g,h in pairv]
 tar += [sum(4-4*stk[a]for a in G)-sum(r[k]*v for r,v in zip(Bn,stk))for k,G in enumerate(cats)]
 return ng,cats,stk,edge,D,size,ix,pairv,tar
def columns(i,j,cats,stk,D,size,ix):
 own=j if j<4 else None;groups=[sorted(set(ix[1+3*k:4+3*k]))for k in range(4)];H=[stk[g[0]]for g in cats];ng=len(cats)
 def choices():
  if own is not None:
   ok=set(groups[own])|{ix[13+k]for k,pair in enumerate(pairs)if own not in pair}
   yield from product(*[range(len(g)+1)if r in ok else [0]for r,g in enumerate(cats)])
  else:
   for t in product(*[range(len(g)+1)for g in cats[:-6]]):
    d=sum(t)
    if j==4 and not(1<=d<=4 and(d!=1 or t[0]))or j==5 and not 2<=d<=4:continue
    for q in product((0,1),repeat=6):yield (*t,*q)
 for t in choices():
  d=sum(t[:-6])
  if own is not None and d>2:continue
  ns=[4*(own!=l)-d+sum(t[b]for b in groups[l])-sum(t[-6+k]for k,ab in enumerate(pairs)if l in ab)for l in range(4)]
  oo=d+(-2 if j==5 else 2);ee=14-d-sum(t[-6:])-sum(ns)-oo;deg=ns+[ee,oo]
  if min(deg)<0:continue
  hits=dot(t,H)
  for m in (0,1):
   if m and (hits or not D[j]):continue
   lo=sum(max(0,n-(size[k]-D[k]-(j==k)*(1-m)))for k,n in enumerate(deg))
   hi=sum(min(n,D[k]-(j==k)*m)for k,n in enumerate(deg))
   if lo<=4*(1-m)-hits<=hi:yield t,m
def cert1(e,i,z,price):
 ng,cats,stk,edge,D,size,ix,pairv,tar=constructs(e,z);yy=dict(price);o=6*(ng+2);o2=o+len(pairv)
 L=[[yy.get((ng+2)*j+r,0)for r in range(ng+2)]for j in range(6)]
 W=[[g,h,yy[o+k]]for k,(g,h)in enumerate(pairv)if yy.get(o+k)];c=[yy.get(o2+j,0)for j in range(ng)]
 assert all(0<=k<len(tar)for k in yy)
 rhs=sum(tar[k]*v for k,v in yy.items());maxc=None;ncol=0
 for j,rr in enumerate(L):
  for t,m in columns(i,j,cats,stk,D,size,ix):
   val=rr[0]+sum(b*v for b,v in zip(t,rr[1:-1])if b)+m*(rr[-1]+dot(c,t))+sum(y*t[g]*t[h]for g,h,y in W);maxc=val if maxc is None or maxc<val else maxc;ncol+=1
 assert ncol and rhs>80*max(0,maxc),(e,i,rhs,maxc)
 return ncol
def row2(e,i,z,price):
 ng,cats,stk,edge,D,sz,ix,pairv,_=constructs(e,z);G=[len(g)for g in cats];N=6+ng
 pn=[[0]*6 for _ in range(19)];pn[0][4:]=[8,6]
 for j in range(4):
  for k in range(3):
   a=1+3*j+k;pn[a][j]=4;pn[a][4:]=[4,6]
 for k,p in enumerate(pairs):
  a=13+k;d=len(edge[a]);other=set(range(4))-set(p)
  for j in other:pn[a][j]=4-d
  pn[a][4:]=[4+d,2]
 J=[[(j==ix[b])for j in range(ng)]for b in range(19)]
 Bn=[[sum(ix[b]==j for b in adj)for j in range(ng)]for adj in edge]
 AA=[[sum(Bn[a][h]for a in cats[g])for h in range(ng)]for g in range(ng)]
 p1=[(g,h)for h in range(6)for g in range(h+1)]
 tar=sz+G+D+[sum(pn[a][j]for a in cg)for j in range(6)for cg in cats]+[12*(g==h)*G[g]+2*G[g]*G[h]-AA[g][h]for g,h in pairv]+[2*G[g]*D[k]for g in range(ng)for k in range(6)]+[2*D[g]*D[h]+12*(g==h)*D[g]for g,h in p1]+[0]*(36+6*ng)
 Y=dict(price);assert all(0<=k<len(tar)for k in Y);rv=[Y.get(k,0)for k in range(len(tar))]
 it=iter(rv);take=lambda n:[next(it)for _ in range(n)]
 c0=take(6+ng);cm=take(6);cp=[take(ng)for j in range(6)];c2=take(len(pairv));c1=[take(6)for g in range(ng)];cV=take(len(p1));at=[take(6)for k in range(6)];ac=[take(6)for g in range(ng)];assert not list(it)
 qweights=[(g,h,a)for (g,h),a in zip(pairv,c2)if a];Hgroup=[stk[g[0]]for g in cats]
 @cache
 def small(lo,hi,r):
  def gen(k,left):
   if k==5:
    if lo[k]<=left<=hi[k]:yield (left,)
   else:
    for b in range(max(lo[k],left-sum(hi[k+1:])),min(hi[k],left-sum(lo[k+1:]))+1):
     for t in gen(k+1,left-b):yield (b,*t)
  return tuple(gen(0,r))
 @cache
 def qu(v):return sum(p*v[g]*v[h]for (g,h),p in zip(p1,cV))
 M=None;nc=0;sgrp=[sorted(set(ix[1+3*j:4+3*j]))for j in range(4)]
 for j in range(6+ng):
  if j<6:col=columns(i,j,cats,stk,D,sz,ix)
  else:
   a=cats[j-6][0];col=[(tuple(Bn[a]),stk[a])]
  for t,m in col:
   if j<6:
    d=sum(t[:-6]);s=[sum(t[u]for u in sgrp[k])for k in range(4)]
    xx=[4*(j!=k)-d+s[k]-sum(t[-6+a]for a,p in enumerate(pairs)if k in p)for k in range(4)]
    oo=d+(-2 if j==5 else 2);deg=xx+[14-d-sum(t[-6:])-sum(xx)-oo,oo]
   else:deg=pn[cats[j-6][0]]
   hit=dot(t,Hgroup);left=4*(1-m)-hit
   lo=tuple(max(0,v-(sz[k]-D[k]-(j==k)*(1-m)))for k,v in enumerate(deg));hi=tuple(min(v,D[k]-(j==k)*m)for k,v in enumerate(deg))
   cs=small(lo,hi,left);nc+=len(cs)
   if not cs:continue
   ct=c0[j]+sum(q*t[g]*t[h]for g,h,q in qweights)
   non=[(g,n)for g,n in enumerate(t)if n]
   if j<6:ct+=dot(cp[j],t)+m*(cm[j]-dot(at[j],deg)+sum((c1[g][j]-ac[g][j])*n for g,n in non))
   lin=[sum(c1[g][k]*n for g,n in non)+(at[k][j]if j<6 else ac[j-6][k])for k in range(6)]
   for v in cs:
    vv=ct+dot(lin,v)+qu(v)
    if M is None or M<vv:M=vv
 val=dot(rv,tar)-99*max(0,M)
 assert val>0,(e,i,val,nc);return nc,val


def bins(e):
 K=[[3*(i==j)for j in range(19)]+[0]*6 for i in range(19)];K[0][23:]=[-8,-6]
 for j in range(4):
  for a in range(1+3*j,4+3*j):K[a][19+j]=-4;K[a][23:]=[-4,-6]
 for t,P in enumerate(pairs):
  C=set(range(4))-set(P);q=P if 0 in P else C;bit=occ(e,next(i for i in q if i)-1);a=13+t
  K[a][13+pairs.index(tuple(sorted(C)))]=-bit
  for j in C:K[a][19+j]=bit-4
  K[a][23:]=[-4-bit,-2]
 return K

import lzma
P1={};P2={};P3={}
for bb in ["{Wp48S^xk9=GL@E0stWa761SMbT8$j;5Rr5(_H{9p1?x^dKh1T36{9M;BrdvwPim$1b{K-8ZFUk`$P=(t+#;R@d`dUhnGI;l>(RuO1~tGFHfI%DG8_OkT(GU^&m#a^>2{7?3M}!@b>3qupetoMX#50T5HyMKRM}-uNk=<TGBNnZT;U#o(GBXq4wmk#OQ3%jV$b}kPtAlEo#d32K(|DB6bfd4PrqQ*_kDSHenqxFgza3Ka&q?-xB5)NA3DFihnef?brjQgJ;Q9&)<4WXd^}#JqEVBeCxfX92f<wJ7vS=*o0EOBk1ZagSKb#3BE54;a6Z|i-Ru=INo#g=GZ`<OYsx5iDw0>y0tjrBMVIKHbOt0;wPLYO&gUO9g~mCSlp}w{!h0{%#>?GRB*%EGO}f{^pc6Z;BQ<|8YmhtjEw4FZwbW1!02J%V(3!EZv-l`s@`}}m{cm&tk=-M+nIx~k%BGiff9?NP55iV9_VD#ZVH119n#FytGy`GD8OffUv%SaDjmA0@cj}J%qt2LR6LCfmUGs@!xFPFgGat~VL|iNe?m3Gq)l<$)alYJCY{+}_6qYjohNKD<dJM2`joK(zyRrlM?}Knwa#7Q5P0OY%7zR)d=H_pg<U6`Z6XHWXwi&(HfSbZbvq{@49=J=&9!a&(_h5%cXUQ2q%mY+oREoh?K|1jjnX{I@}T|M|I{-SQ7`A7({HgBDdTPu1Gp;IB2lVisj}Kgqjo%`5F-cpfC?#&%h$gKQWUD&>BGA13*2?5r)iJ68R*4N+e9>T3%0V&1no(0q4XYB0|2Z@-Y^sggv}IY^D{QK$(cdrK%}GJhio&VSDijSn9zjcV#7xdXL5GR*#4yduaBSr@6aF~6wqp^$}mrG0bHU$5Tk)4^o>P<XEE(vahZx1d)EgPoS6xWksoUt9ubosTQ@qWing0DOEd7GYBTQs=}%A&l!rN@9NY_X9c&pNpV|J@4se%UJTU)q#k^y@d-W2tD491VC^nnX#9}ZrU4XkM(_uq|5Q+Bt!(<qya(khA>p*Rw`eYvB=tk$%!tMvS6BHaV(a6ZFRwk{rynDzGtD(%z5(`$wt<dX7S10l#$FsZ68pz?FfUqn%9!nKb<{@mBsj<&-0MKdNdsn)W)|U7C*jelQ!ExwdLW*WR`W4Y|n(J`EwN_=6(jy!#nx`Ur#4=<liM;Gs{J46+yx`?4Gp^YuPPd_B>iR3AS#QYPfpDvVU)+dBWdpNi60O0tqm8t(QCj(gx(V7zIhCWYskJM#)w;7|peWkjVUy7;RlzRMB`PQ|W0GkuMKOH-0nFmB)M3DUgX2YAiL??8RCQ>2$q%+xH>hQxA};_gB_l#lHy!`ZY1RhhaR&i6VA@a=q>r3$MhJmyac-B+rGUf@ENN~FiQ1)}gDYv7D~5V0S@lDy32OYqQf7Q6R%-;@TeBzM!8{x%o}-N15Q0j`(1vl5Vr98O?1;21bi{<o8C(k0Ppf@98A%;W?>2{qkqc`acjw-6yEgoz3Em1HBUuTJRnpqha-Rw=h3P3I<$ut(Tdjlm!c#hHmciVx>|+(Ez2S8q7u^h<sVABepVJjHZOPJrBxZN4Y7W-7!S}IgvCwX%qzGGj^ouIZTE9LW)qsBvcpF~Oy7RgGL&LDG>~fRTw0Z0m=+@obR8<2e@5EyC6|Cj#z_*z?4FjI$j-*kOG}mW`@2~c8W}GaugN6Cnhh{-(6^9E*rl7zm!Mx)47U>t+orJWhm_(k%ilhQ9TdB#qQk*&#{z$+LV7C`OgJwd50@~yww&VFF$T%WV{`f2b-WuD4geTM&RJU_lb@MGUBba+x4|D<=Ha+#gC(*qm9Za;ROPd<2h<V~#&^frHkY#|w<tIcbzS~dH7y;m=tT(Z=D31UM=CU=#cai&!I_&UTDsNynufPWLb7Yj+^}{x@{wZAM;R@nhYV$j$!JZ*1I%3nha=N!*vD5{kB<9`g>K<vVSVyV-v5H@fMU`tHgO~FCmuQeivU7IU1+!1;3Og0=Ko`KYMe6!mE@#PiA&*ufp)8?z)q8&9w$q9p*6=BLRU3Mw3KEZ_5E6iz^o%{{@Dkw_YD72uuI=kG2BKlOYCdQn#b)u2ss>$jvIbNYczdp+CmcHc&r2Jhd`2=obUX^7vHB|1(%|_iD60f`NTzm-CRGs4QCxR;KaXX2B!Oo6LoT0u{vz3h*C*V12!@EblEdH|qSm?3I^^e2p`w&9(Z^ymfpjwJ86I4F`P1T$S_+RcKYAGaExmVuWOKLNE_0?YB&=MN6CImY0W0vQ2^AFJ!JyGc8;C3@Fj--9Jfr8$MTK>Iet{|0e&FV7Bv#I*sC!^jJ=^Z;QFamMegubYOxdgmp?#LkUJ;v$`p>0!<g&ts)D;g8uJ#+dk-#Zx+3y>MzgZj72L_j>xpoNQZR3PqP-LZ$mHNf+69BASJhuX(hWtA-1J2SXx!ZeJ`$8jYT|%#ZTI>vj-i^D|j{UcJX%5npH7j(2%;oiGYwv;$#n`oJl)F?r{J1imUFgRs_NyTo?acB-s^LA}^J5-Lm-M36N;NEr^!9MysAWPnHS526*-TvOQe@m0=@SE4(H;q#!#*!mVk&nJg>)_M+k_$OjQ)(H0~KfK*pHmh0tJDU<sL{l_3GMERuUNyrKFUu#9qsm1B}b#U&@F{@57mpIyl%J$@0J17$6TBR(U%tx0*F><nXqz%N%Z%O#?aAh3t8$-1`Teup(?l=h#$oXlrRZ85z#r>|{q+z&GS=hwx7|o%SyrAnKl+llN7JWX&;SooCH?=QRGZy^Im8oBR{37<7aK*yJS4`1dWgSaUe9;Qx2g=A#fQyX+Q=`>?&99AJ!Y;)l@p)xJu#6T?Hl<NnuzZ*!JACa=;svGd4<*T(HoFo4@n{#)8phd$#cElIV+pPmWIA#nYU`^8sX>ZFsTz`s~fgl`mu>Fd@}P4Ke>V4ZvKY$+Mz7V^LFW3P9`>~3Wkg|6$j`+`4JKS!Ky<(B#*IT6}N1l87&G!b)XoCsi7wimcUr+x-~``)>k&nK|HibVj?wa95u@drwYn=t)Tk7LCKF7`s>Q&nv)Z$<1RCsO|`Cwp)}Z1RVSLq9@!PDiI#iMxJQKtK`y12i#Wa=gkDKnij>MyTkH=^OVs0|m+qlFPMOJN7wFQQqtb!rp8z)1&Zhz<%JL6HoP=#xWLOSXuXG>>Q=>q@<;ad}(!g8$i{`Pk5=SbsERvBtvV;4+49&`y=}$W-yFm=@4>cur!BSCHtz2_kY(zL|`6g`o&RtA&HYvgfs`<E!?rgB_5m|AQkE><ZG;T#q|=qIb4QBnqzd=&;Z2&KbIT21%>aC=XesVUqek^)nwJZd001lk1Z?yl<ilUB#5Bg1!O!qcB}hf!c8O<+6gsPqWsOmorjY75Y9=PZxM0RmkphCfK!;m2+$uEmnVgmmDMS?*4YK7UC|$;E8}d=TAue;cK_HRi<G@Q7EO^^z|El@C$Mhu*~@n8iL^ou(Pw85%emoN7GZ)dku9m~OtE(7)9Z#~{)!Lr9++g$J#<=+Zo)V4*$Hq}3M4TE*)jN%cGiDC6olQ6b6~!L-K;8LCW3KU?vMZgnE`I%Q&X9^00Hk6xo!XeLV|RzvBYQl0ssI200dcD","{Wp48S^xk9=GL@E0stWa761SMbT8$j;8uzXhFt(Hp1?y9dKg$_IVLiYb3-<tP6mBwbXlQBUgpbxUY{ss3t+fw;l>*b&=0!TlLz+9Q4Bw}+YO<&5s0uU+jwrG4_F9vKV<zI>jysyk3?(P>4NI-xoxc%kLBU8X$i7*eLzsGh-g?<hQ7ueS;)uNLBau@Y1%liGtShHJ6{}!u~6j|8sNJ@sjK9+nHuFln&#JxaAiGP?I~~mMo(D=E41V*W|h*I(Lf6es5b^JUai1zi;;o^+Bg)<wz2~L3w1E^>Bqn0aL*SvyUAHNkI<}@A%&8^Qy!k*>RH9BC~Smw%M}?Wi1mc2X@fUYYwsv4z`b}^!iS;wy(06k=I|IlSz-vrr#ZD)WgrJ7Scyc^abnLhJcB4m8*BHI!C0}x%&18R9ZvlZ2SM#rW~@sule=BCw?yPhiUps5GSOQnjtBh&QYk>kC4_bsYe!Az)PXuxJKM~pCRXIK;S*7~31GMH0Ik#JekYw#h=PM!8qbZoq9d?9aE(!Pc~4KBSmT(`uTSZ`luV3n*!a+#eviX_r%ShBlKOF_J0^EZvrX|?#kB2%S2<s^w~TvQ2X@zAZrKI9uhooe<9;^w3iZ;4f=+$26QD>7-_UV43Sx*o+<SI6?W}b6PRU_Mqt^A!ZGJ2lSG*SuE;<>ZNXvb&Q#M5_5Tfq<L+Ez^482KP)=>jIrARq-g7LNXU>gREF!~QZRvJL%c6_8>_uXK?^55l((*=FS1#FZ!**35i{Zn)*^}?o5_3Hq~UyEqGCJ(x68o$alTa*nb`4vl}{(Insb>w%0D}ME2S|EZG%&v=e&$5n!NA}gAEm(HO?1A)!W_6%0AzSr4lq&pm#iB5Vcu|aYB2e1(P~IPoz<QU-$XF?4eJ@&nJ@YEuFaS7Zh)&GFn>Dj0`<r}nM{6TY=HfQDbnn^!+l|t&ME^(Ic|j`8`yUa(FCW7K!{^9Y`u2s!$Z?V9$ihg4!Yz9eeEd6BV7UJqY6m@XT&CVFg!oanMzi`fwEbG1E!@2XDT%$B3KFBd(Oausb1Xhg^<m%Tb=X8HNASf*S+f*`9lC4erOmE?w(52ow8?h>_z^;*CW3x~Rq|_s8_i5@wTZK9_dQ{_j)RqC*6wYj26lmG8!nKC>@~`lZpGcD39MnvU@=Mby!)M5kZc`VM$pv!>|xxkdNha&zI45rae+&7K&}+E1aaky%aeo1+PFy76vE7NDeC{_1%s;FOM6O0a>DN!9)g)zf~cH}?{lu@xTD0K?xgv@=4;r0))9Py-LJuz3p;`1$t8Ggsmgl)R+vG_Wz;fE!ay!b#c)+GDYysW2{VX^Ib+sZlWCyL9yZ@aFzSyMwwvO+<$Ve=C`S=tQwyDKgo-f{pzi5=H)419c$PEc2dgy)O;Kd*s78}w;0NCP$&1t|7ShY)4J#V4!4%A&bfymVJT3;c#cWuIz+FMeP}l&oBr+sFya6`J*;d=rHesuj4s-#hyF@b8%N5LcL?}ahU%?(NlM~=>`(aNk-{^`pD?k<fK+V|sIP-<IbV}3Nd-T#~H=GcXO+1MoFZnQY$-@6rM&+OpM^u|#aA?sl0>PMhyqy-}3>vDIs}ZGQPC|Pkm)HH0(ipCG*Lym*I=8W`HCYm2$nCd#E_8OYzxg!`0gEx)wHR%P#K^bzK{#8yKrNrdJ$;fEp*RnVd4IaXQ=MYBIAsVN-<@*1eI!!9P9Q9@^n&uFlkGV+3hG`=x4Pq1RJvK#!c#(2>RTXqnf3#nBCL{e0rY6C?GMTS2dc}d<0z*$LiU7g^IiEFx-ii|ks5|cik7cor)^ZtgZ^TKs7~{8Gpm5%V=cm7_OrEbt|s(P6U8%Cpaz+%#c@=Y;J;=3a3;hn`Lr|6qk|yb_p*;&ht}=bm^gPDPY{r%cZzW}5&e}#RxRm9kcTkdUl0${3$*IQClpk-Wk<+ImGqQahNtk5?$=-IB%O(}pqTjF5`goJ-OT#2w9m8hl+yh?c$0*O$1Y9`;#fAQzb1)P>&?z<B`t5oaW2fCPvnp{BEv76BK&kS;U|>g`MMfi86sZxdLr_M>5`{r?3Wm-pju_ay<nXZd?}as4XZ)AAy__LU8_$bZ$y||q-0+@<JrW$+p`c6Wqns)1<&tV4+nEr<1ybZnx}qiFqGH{l98h$Ibp-GA$A0lB#9j?p69=%W!gq`N}6M%6sYJWT6Eib9)#A>GRDBE8yoU1ymmHwtMEeb;QbYm_iaYt;!-Fd85yI*Q~a}Cy`xiJ^n9=baHb8><vnpg%2~|lgo-(_x(w@(srLc0Uu8@@N!zVLNaeRakWPyprpZgNbJ4v}2$*v0Jm707gpLD=6);Wz-W7qGG*%Zi1G%H5uaM9IU;X9*K(J~2NzIhjHJ=gzmk&0tjIy^BVC`N(yV^m4l0Lq(zl35)5g5X=9|&hRY2K4l`G$4LnH<XR7<?d*pz&z6uF_)O%}6_2eZuTJ(OD5?-MSp`c>_2hY;9og#&5m}9=!ESkh<k3o_KlEjF!$5wqpS1x=xu5;V#(kuYPEh&$~xXQ4E*L&6-hg$CtE=33wZ)xp%FN0S)4=X6B#uLGNq+Q^~{Q#n48Z6mOw62Wa)?s8>rJMFvz88gbN3W^5d4*@pY3C*X5~g4J0vAtC1Rl@5V%FWX1YnCB_VOfN{Yr>;w^933W%<B#Zz$6zjc(+ME9mW*^fQ(Xg;y%OdFsC#2SDpOSlh6f?+wwN)gff)?TV&8Hwre4zNn9buwpI()-*#Pnr8PPh`M>rqL-(8;x6q&cNYDXea82MJAQXpX9HU#GHhS8XU_^n~?^oof+lH-|q`=E6?mOn@J*vk+CIQ60UB=OJAya5u>7`8Ie28(Y;tpdYKKv9TfYrJGT5#w>^f&RUIhqZ*J7pxV<;w_b|E-GGJ>|-czdq<r_H{U+m4Hdhl*OmFtJpD3!Gptt5JTQe&%>TlBsppPbae_ygO@@4?jH1r$-a(_oh45sYCr&Pf*fV{f+9-Tc#Yc$8C<HrQM#4GIW)=1-09OC|lb)metAeKB>Y1h*@uIB3WZA0ZjO6^!{D?3y5h)h4tRo=p-~*VZkUK>PrbdDt=WYaaT<!p&Q{|3F9Gq1VymJP757sxQDS9z5SQi+5i`cJ=-zK-dnTE)Cj)HpGs^|Yq^xgL}b)chl59Xo0M=eIJ`5PUQ4;p;gr2{6ja(qr4K^S(5bprC}4sjA838~YLORb?fN4fZS$xUMfJz&S_qniPMaAuj<|DMGq$hhD{f|7aiTuNz48$Ty3b-PW<<lSsu^cC>*PPfE};M6mY6prT+c}*jPHfV|dl|O)PpEvBuv`;5O@7w$Q4j^BVq^;wc+Mu2z;?#QpWU{(VRHh<Di}X*<S^^JptK7VsjaT$ReKF=wlHo%qM0XI(8Or+NNw;Nj@=?VGXFK0{d5^T|4Q<2I6V3u)aHs}Nl9tXNpZR%Uv0X-@l4#z`(b$zgdefGD%=ey6Jd;)G&J5!K00000-6}y@vciUV00E*Ei>(0wg0f=GvBYQl0ssI200dcD","{Wp48S^xk9=GL@E0stWa761SMbT8$j;GR+u_+0=kp1?yfdKgs?HYJ-)*UMF4$JAd{@e)DG<n=FRzi_t_XX*ru=egw8od8?n`hVE)W32UABhT#^D}PZdpmQ?`Jm1)br55?+(#*f_+@xT$!CYfi#~Ppe!aktg`mpu+490C8=cL942pg&>rNz6&I;<@X0R?VQnDfT~DAP=hPSA&S!&{27HVxEg+t5)+>uw7(87CIlg{wfZ{1AL`FOeK+z2kxDFImt2%;c#{UScg|CKTUf>q@Q_av|dIlffge*S~C$XUincT|Zjqj|NR!or$}w!?<e9y~bZ|Y1RDUx3*WXvr0Ks1Q{X2dU*%hsa8NvTtR`7-D>idUs5P9-IZMX4-_<I-`cnF$j;h4rU(HJl`}7r_ZPZeQdQ7#XgZZN-*C))=#~`Rn5FVyl>XRBc7;c;vXb(+*yJoJ@X)uOEQrzmb`9(u20~dF*?>EyK7|0e=c`d9ZJjJ;w6j)^9k0;N&A%+T&YY8gD0v-qyK``E*q8^vcySH38~2QUD&bshUYYSfuI?)0sMVvnpJkJBg!0P&?#M)c*g)3H+K~5jB1p(=dAqsAG<xXzGRo?*xiyw}elU3tP~~<BSWG$baX`8tSqE!bo5Q!Jht`@(#~$HIvX%$n>bA9-6wRwv{yz;!P7Y)F_fGxU`9wd^;|EJ1I%wRZLcUEmKtzP0VXy7Y64ZO#5#lSnoR=3GZp=*sz*gs&7osHhi|o=!AW2sr_D`)En3%YNXi`r*t7|Ay>QJ=9o%r3BzpGHU7*!ToFfjgMvF0XAy>am(_<#iYubV3wnz{J&ii9^+J`0lUek1-oZ8Ap2;nYWwS%*~SwYB_meUglm7&>TIf_fx$ral=g*W2B)8y>5A+_Ca}0B6$<D<TB5O3DL%waec}sLX>%p{3>NTEmNan|Ut-W%irI4qk2X1XpBL5NO!;QkM`m?$T4Q&;c0S`9$kHucC?WSIJ&S#Z+CLnmA0wXzjK`EvHF=e$e)rIvHluZ^p{<`RB)|C!2*N@rZvRvq62+;$<dCt|Z<4WA#yaBT;t5_n>n%vtjkD<v2-!@9Z;wU7f5my^jg=8g=sF)A?Cy?^^{xrE5@%d2VO}B!0jRLZVz%ck!!+8GL*LQ^SMmdskUsFj@};fL~4O{71FAZ3_|z<>GN+LY1tu53N|r$JfJAYhOq%Oh5IaE2Bzd$adrH+cMyKl|>oZx`W{wHQFO)**8U^&+boJ=LjHuAOz~TA)pSdW9>tRMEm7xmfAA&qEWj0kWHc*<W#Gt$zYE@3ze@+iKI&5t;AOMyvgqejey_0PBw*YEsm{6Oi88(Ir{G5(&QN0Ax^9(!TB=^{13-CT<tfmMt0U<>0prMUfNkh0Ni?-bvr;h<$Chw<2*H)mr48PyOe)FJm1#o``?fxTR1JPxNIbDd+OPgbL@=stE~x#724y2pKql8fc&4CXr9{!Ag~_*mRI0@5)b;OXT1|SNtW<oWN^$%&TQZ<$q8qT#7QMO-&;KmERzY<g-UE{O5z4y5VQ(QNl**|0c-p;Zf%CnS?@F9M@JXPyeEI!+y%?2Le9k}J0*meydhZVLaM((e^U?sFCMWt7E<~m{n*#zsR^V1ebbB6NniLpbBG9+$Ar6<OgE(I>;i?6a=f3n+W?W|8mk~bR4$L0RGYOHA4-&zGqx$j<`@EakAUcbso@1X=#tE_j1`5|apAtSb*cDBv_SD(yC+RwIqXx7AeYwLn&z;yOc>$kQAxMYj*(MGRh^e)XoNGuUB&VvwhD!LjC+}O<Z$RUUOcvGMr?UJ^97mr2sTrbq^&~ULU4B=B-(2ziQAXh!a%?Jnn*_Z`|L-=z`zF%U&=d1i!R>b!MJPfh5mt-2L@!xjxoHT^%%8%Ik(o--I&ek8TMH}#ITNqp%F$9uXq@3v3jgPMFc{|*G(wqdeE2Ieis=l%6`wjT1P@6{Jau1gZxsoh&yLY73k|y#UGLi(0buX3`i|t@?UFk^kt>1(y+Jw!OTLYf|2(wxn?&|oh@BbEP-jVoJh#mH5IJ1nz1ZdGuH>)v772x#`B?AyI`UeLdmfAK2mA{EV?Ty*I;*8YK+&>)*>7(@r4f~R;NvR#o*Tx|3#VEKrv2OQD<k}1Z2+VDgN+Mg)}7XHMYx#cUO_JJv>1j$ADr=ECUFBB$Yx+4=6*|?6FA09;is|;5Ep&Dq<sb&4Z?;F`NgN1v1?y_NDo7K_kL+j~3q%@?-pm(Ck3zIp*Vp9jRs&<J!_awfMbE>zSo7#$@IKP1}#fm15!Dilbw23_qqmS%xy`8iTOZ+fri?LzhkivP)ILC=so_7zzvnOgP}?%+YI(Y*i47#Kz;tnHQHPGNQryPw#J|%iu#0={W}y9?ZlK#=z{-4-7SnHhH_aQ+^GlVu&h8xG$X|>miJ<+N{bWh@9FAuTkn;&vu~u^R2I1??=Sos%l#TM8a{}c}`P+uC~=k^pX1_2NccxX`U0%14pLKvWqs){K;H1;A{aYX;ypK4$mQqw(x3KC$g)zP^cTgj8~y|85~o)herR_8bSse7><L)L4skbl!nvK^QZcb97pQsw4EFhFRtqaczZeI<pOoGFwMhS>yoI>lhCHvw1PA}Ky7Swh8WPwjC(qNyfBVc&aeb`wn|ZZ#c)O;t8<hW#v%%MT*gjA3XH38C;GIQ3Qy>$ArRbi15|D)dQ^X-4wob;vIowu-7kNVNPpFTluVrCA|YgXZ=l=dxb9|rVEK^%Z{^;F@(Zv+W05B1g>GeHm+n{70lR?pvULCXuFy90lb5L7aUc^e^Q{Xvu>#rI{};K>m#sY;;(#(>I)~x6^VQHUJ)l`*9>P1ax(1B9YK`l*jE!0)@wJx`Im;X7%qareYwm_Rt=>`wwNLXN$+hSfia=(khE%_+g@KblrM0Q|NCK-<ls~n?)Lb})w+T>nC<)q-G=HKQ0+T2OFEbKxmP$1R;+Y}jMMWdjL8%p(c|@9|b$;U`?y<&pb#U(D6M_x)Mgw68*o_Vb5w1HnONX7$_9Y~2t}fj1xZTZYs^5jy#Xb{S@*H7iPufW55v1j<(i9?+<W^LFL(5K+3x|uD{FEU<TXISt=f-t9syT||R(^1>pK3xI1QlLRbXOBeb#_*x0o1Uf;G&`R;j-FqdW&O8QoXkU+uqKa?N{w2+4yVP6A%x(Bbzn-QKpP&Vy(qc$IhM4kJSBIMu_k2?ZIL+>1H!HeK;+3FmL1quZ8(0)c#I2@J5-qHUwnvhh}hYpV}V|IrGk3!sDjjKbKon_(7Xd4|<Ip7V^R|y&1FlOztSDePFgK$dyI79^S&maRG$D48u$=78&&`vMBr{^Csn1ZL+bl>{geeZUz|QMH%b<Ig>f`<H`BEM$0CGPU{W%?#dQzktBxAhcsmZ`ck;>Skh10c=pFPGumOn?#;b5{K69k?N<-=P?(qbn=`mAx64SiAvD1uzjHZ>$(x{B1+2}a-C#UDaa^vuh6iRDNm@F5>|~|HZtNuhM5Ev3(CcGfxozCwRc;AE){PPN$!LVduE?1`gSFdlw>3lX{p`A3OqiybKr2G`G7%@HkVm8}Z8yW>)xT*{Q$Bh(_&V0R3=mbak-^Ths#4ryDlp)UZ+V&U{*^jJZ6`;ihi0dcFOzxe@zr=3EELN9axGH;>74OTGGYb8<HHl>vKI+KB$#k`7z<|y_tu%B-npD&0^kw^7k_lN3=6JbvKbtnI&?75!;qsqSJk~Q0(T}zoCJ6;gg+q+Jm{<t0O3D?Dynr=%cPCo7wX7^W<)Kwm7&|tgw=DdTV8p)vAJF7D><vEz656`1bg+Mu5|5px2KA^WhH>Z-4sPg46)Rc<;Na3m}33gRk4dI7PrX?44GdPww}meK&elCFA&XFU%bLzLoT!@qq}k}7ddVzxWTEoD?AokmT<bUWpJ()&i%b?m&2(M8;&3gB!@{*!kkQrd#E+>G6S<YpN!w!qll%>o>x>A5GxV-Ec8A-doDAOIC&Yq+Gx<7tfS*2^XZj_7_~2boy<hU>x(_wyqX_fX2-4lfykMxuEeG5yv{%aOS?%HHc0v>0}VYR6WiMW2CMM%dj^K-ii!uRo;oJ$vE#Q+f7wNnx3U(_N3KY#!ItlXv#D~VW+ZC<9*r}|Juzv4koJ5ryD>k@3hq=Yf;P>0jP1B0XbjSt{XPRAVbX{WPP<gdwy{XXmxka7F%*mYzg&diiY|HE;PY&a%Av~C)JSR9j9#hC_YU(M@>!zkPxH^nKyy{0F<8CWKNOI5_x+s6C$5b+1F-i8QETcTIVF4q3CE!Llo+ApAF-#w6X_0H-&qmE{fWeZO6P)xyV_jSiL=vd^+Or32jS7sBQJIJ|07_SfuHO|+y#KdHes{~2TAQg{DYA9SPNWq`G#5@hT~2-qn{wC3!4NfR>qh7qxW~ZCh{i<CztiOFI0}9(U}9FV`>f}RRgUW5Sl{aNtr9-(bf^0-*`N_ck%=TQl`VjmEGR1J7;%|Tth6sW@8YDGjd-Tj-Z|P{B6n&7`_8Ssj9)v%Xxa=>^pw&wJs%0JMCF5_u<|V=Z(+qw3lPW8f<!aU#A3PDwqZNugQQ~+nW)K0m`CvRD@A;cXnFMn(nhNlI}l`n43SnW&?WO9BNe64C&=7;`Qr_Jf@N;#4)#Pd@E%4?&LLL@%mMub2AB5G8Fc0QzRL+KPr+zB~N@%mcUhzGmr86fJESvDW#^js3=FnDyam@K$jh5vYTI-5%^RJAmCM1@#>bv@{s9R(kn}$lKlnx!9`S(YkURk<>{BsBj%fhlb3yL)MU%nQ;KYu%UG+S<G1xzwr#oqd_<*29p&wemGzs@WL_Yy4ZV9G<0@l1jf!~EaF!nJg>yAd&{*=6Q#p(mp2~mnPKpg__ijwE&BNxMkKsJrpMqB4C|@Wt_UTDQKCmXK+8+R76FEkQwN$dTWpMhkr-DWEtZDw}dE)h>NEfY61NsN0-L!{9<IcMdYlpD}?86YinDVFjspV`@re1=e3=~M$^41K4q;B^5JI0dKq=G_1gdcHAt#!j<sg(c2!TVH^g^j5U?ieub(F`zH5ZL<Ve=9e##uiAdVU-j)^WaE#(Rt!7KreON)w6U~*v3e~|K$1h;f8id;oBki##)C6CcI~voy1<()U~6g`T*5U_RP9mW!nyZRwlm;(pWT?CGvb%=QS3roJ~@aNe-*E8~xcMk*+uQtCyX$vbv0D!jDt*8}@TR&JUr;q9Qf|0IX+#IbEd{0~!_T!k*zTG?Nr9d&nT1CIi(#%LezC+nC43v}-SVMh^Y7mGYHgLo|*GUuY1g2;wv@$&zyT@~uB24OP;6YV|J<q<kuKFGlBXa~v2psbWI?Eaq8)IMl|Ga07dTQ}7${mB65y|7&wNAq6brCTN^yBu|K4h~XC_=!H9&bU_>VRhN^6<p3>TJ+uuc>$9R|^ramLf4z1_%l_<ts08EmHm~UHk3)vl$7VpO&+z0VSr%2|R|%R2z*}r}@+qetkFUOX3SPk~3&J7s(J+_EV{8L;%Ynde=o4~I&XR;++WoTUyJeXMTzJ{}^rSgy?Jiv&7&GCsuVcAYRr}l>Cf^uOw1TU;KRC+hkypavS%c8aS&V<!zo02V+Qu~h$9QEU!(5w>qbO`)7B9V}TKQIkN^+JP*2EHlb4{4wFwQw@kAE-rgMZ*d;oDgHw#agY(DM0zYhJ2_RoChL<67AdeiH6zR|>-@v{+<8^NIC!cY_~{4%7mfV=xMJO1w$DlTMzCm$F%_>l7ldQ-edDexe5irT)+I*_k65Ry_jvVGaefo=ka7LuMFXzy=$~L=J@{n(j(zkUl0{1*}LVI$IIy+_nYw!SGYEZ(#o}9|y(l>3&#4DTKt%y4cXY_vWflh1-AuW$i1CA^R=yl-o$5r=o<N!wSxfpS|UQ;n=gw*=AYvZ$rjaU7pL8o!kHbT13B<E4UYW00ERF)4T!z&3bUVvBYQl0ssI200dcD","{Wp48S^xk9=GL@E0stWa761SMbT8$j;M<%I_FVuip1?zKdKgjBPx*pQb{2c#RjJid&I3vg&Yp*14E`R}ExI<-oplHEr8T2kHnJTSjad73S)h7bj3z4pBe6Q?cH_Rd2u;5P;UNK%;b}L2z5{@=_jYtz@K|@b?#>n+ZtD%orj)hDS+pvd@{FaKR&l*1^b)-eQUT;UZ_Vt5T+bJ7&?X?p3zyYMy*F}122^KehQXq2m7Q$xaZ+sN8!xDl_**vAauf{?q*e>&u+3zQ_+qQaHFEgx8w_hLDpGgA*6SM@zU4ndzUfI1?7w#nNL)r8!LqGgFJ2K_@%%I?u)hJGR8abNRau>)L75>$6sMUB`rIUbPgsl)3+tdrcf!I>{Fgs=rUC0g+R@u%&!haB_;EBbSr}jn&<${uaUj^%tqSsU;hg>q^NG;Y)>+iqIw)xA(qm{pAIgMH)h(Luvf?X^rFfmgXA$Z&UMMgNGsNn(h28*NEq`4!^U#rCG2EKFY~QOIMj7A+72XJ|_8Dc~MVqo!0`||8%yKJrVkYBXPMT3rxbkI_Db(N6al|YJlpKfVaYD>~py^yiO)S+@K@pW=eE4^Y-$s|?DLOtpc3j2wW~w<pOzGiY1Q`2Jf(5nfJmX3P0@kTs<3~g4w-$QtGV78JyVWPI@CSnY-~mRW9tTQcVF%_2)^;UWnMx}z)X?5aWC8Mf#{swAq+^}NhCupd@q}f6RG+L;88M?iM9;ds(=S#-w4`~hPoU2-vaxk7$s;#|nZd^x>Y`yZJL(KZVdOHoEbHWzqZ79AevO~nAvr0Yg3fIpB-$xxXwz+6D;>e%&IU<-oSNqle^RaB_T|epS}u?OTd>9WU>V$E>-~Eu?o4vRJfR_{AM*hqTPL>D4;F5y@K!dj1gPDpZ1)PKXCO2~8YG_+9wA7#kF|4>mpuU_yW=p4B?{FHxIJQB`j2pUPpp&%q8HSj2}W7k!LGHjJANjjT_^>se`{nfer}cRA=DFBm@D)G?RrN`Cw$1g9ebXk5o;A>-Qkc~;ODXEJsZB_TZkdm^6BQtf`4o{Q;x#4Tg310HVB8A<PKbvML7~^Ak?uG9dtJQfG4E8tVrhIz1GRWiB7=AlQ+Tts|%4-Q3V;dpdFoIV~oBR>(ni2^OT0}JYU1`uj+o=J|swo$u0zH@e@{Jk3GT&e*UQfC&WzpBn_Go$qD&=d!87ULED}cCH%l&>cWMbKTib_DIYLXiUPGtc2%8WTkkdJrOX7}E~p9Yedvrj!Z<rf_8}V}NvfDdfoP_YoWY%UZJgE3Qx<P<{UdjCkxiCNN%wU5{#B<+{SW~J{EyHTbC-jmaU+9aj11X(KT;`mbVC3{HeP#d-WR_W7`)4qHER5e0maguKlxKUSg@2oyu+0wNhkEo1g_f^3n{8m?DT6E>lk8Hm(Rb(deG)GF!Io_-$qV<Hjol(Ot+Y3nt~Q3J@4#Bvm>j!DI;y!aGosW1AqiY#t2zfj^svQJO}u!{`c3a9@yj*VPaKe6F*ONhUO@45juTBdx=gi<M7;803bj`3C0Ky6WO!{YrUw?GNusTGmcnxkvgmat}4-Rmu^rSsxCDyV#CM4G_4;ViZutMXV$4;P#M$})!J`WU3Cl_ZSN$MhGird`Fo(@DZJYVaO&q}*_)aR2Sn?6y8x^hQpj>hGHbtawu52CYsU;x3fOQ}ybDGer|>f{ufF1Ku5lcC5(}eOqj3h={Ogctx2c>!6IXnWGFj^-iXv)B-koqioEc7^?=`im%+y+!(|WIF@lB?JRe{ZWv4@kFf=ve?Wb518uTdrznPn-pahC5;sIfbIy`DKohVcMBjLTE#5d0jUyMpYVgons&nT-n6=T*F+|6Z$LE8jIHnv{7iYW&w0VPlSk>S{e^Kj+rl6|uLt%1M2!@%7BId8`qhaO2V9vyrkJbO4|loc}F+USFfp`Hmw9>pN~j5=qpJKN%zI9)zfL301%%*0>f4hA%Q~*Z^+qMCNgI22}wmVx=)U|9`nWJP5-4AeQ>#D07FVHu<)V=-5S+B3bfHx~b&aLU+@9?W~Qqw`AteOFsB>ly7dS&k(7<s;5}mR!gPS68C!&Q)P5o7_ObFa7cEmw^Ro6&QzVjeY7qhWXvCav(>~Fh+B#-2cv;5+96aR2drLB6%9(1dSfj)a`>;dHJao085KWz(QmQvvFiYK;+IpS=E;5^el;%p!6G22PEFKbhq}TW*Up0>*?B>WY_G(ZW3QVoAVsKtQ`aPr+srJR2_0V;t3V5l!azhgLks_O+=K|kqE^+3E1yAHXxN;W7|i$Q)W%bMS#0WwR<;_GUBZ%XA9VIYq1%02qI?vALCDIMorcP8YqM3%<y(`?RwT_Kh`f{}ewSu^^$G_x$z{=0nlg{KZ=a}_%0Z&FV+55p!gP~WW&1-b!K}-ceA|#isIU!OfUmY_p)??J-=-oeZFf_k3ZzqWCLirf8o)=N0niqQLap%$LE;oYLv{}IYInFbz8dzL%kvRRn1L%?7p%kvjX^*%QrHLdc|hZ@|8F>jX3YZq%8>Bvf7ml%xQ%+ksw)YSs}`|-_RA0K3&tLJFV!rKyE%@zC)tcm7XZ}iH;Nf<V69{M<$|bWNwqrc5-KppT+CF=ARjr=CatM9qJ{33sh@pQgw3z%YCv>V9;$pt-zTB2>`j*t#m*ETxZf_fXQpAxF$OZ;9!+R`8IPy2JT4IP9AFI0m8AvzHUERgelG<RsNJu)hfErw0mn#3w+6?=0~Cka-3ULLBLxJmI4V`e)&+VeLv_-^eWxTSHfvmLo0T>v#TLDI^Z0M@H`Qe(c}+6;(c1%>8YmCGa}~lUFOoMJ9(L(*(dI>9qp!ddxYmiW_H0A7-H8Y@jRBcZTuxm*DXzhJSB*(-vhUX!feNdy>q~vN6cbY|vIpJ&&^Ti$#uSrivvF#Ka@qQ4d&1;rt51=@>Hc6J>5JgYbD)a?bYHvvCbS@&c?{1@fY($a7zF5#G%GH_s>PP}LsJ4otg7ysd-|8;Q#<EJAXesG2I`3$1*P*I=)C6OkpaXl1JLXG3_-SC?07%3OIOww7g7fi2uS{0e`M)y=-t}cDpGrhH@SE{@Zg7RG>Nfx!(u0p?skKOBn4Gqjj*WmS(VMog2eV_bfR9Gc>80PN<?Az@$`#Z?lfC6<nRfd=}gLIGmK&lz6YzkDKAmFj<;;JEIz3eW*`as<=z`;PO|g*cc*K*y%Yg!Sf^MxMoE?ZoWlg_-}N5Yu>xz*BvraaT?}eT^d3@uc_@^Smn!_6uRP{9XNsfog1%d-E+iVnQ+^L$`K9(sgnOO`Va6{l4K3AN(LMWvl9TQs3>^PHAfYw*BNksZUel&>q#++ifheUyO;!vaP<?6kMp+a0Ji9h!bi<8iL**5>UjH!rGXf-R9fC7s)hU&vFw7n1{lzrLBf;X?x|+7X)SlkptzoA8a6!{dQo_rE^FOM9rjVX?<!r<`*KYdsyuXB8z_fc_L##2v{#Oc@3PWWR8Xcfcj~e$FGO0{#R%~IQ@pg@|RSK--r`VKIIK<-tJwg(4N!8Wuv(G8JZU@lx$aAo1M10R8bgZs|>d3m^UF;1HUuzvAxJHUmq$xyvQ>z@4-ciwYgup=<S)kwh&XERXU8e8``|vR+8FKOyaT}LkEUH|bzp%VU3A@1<Ni1+hR;<B-?#99r!{Ql?*y*+h!~g644Zc<1bDbnR`9ysGqd6lL``KOJ3YEc5=VC{!Kv+jzVdM>&8C_AWTGWt(9*}W`6jJA<)r;0sAmw=MpN1`tM87b&7;&qZ^QD`+nLR2+&!@N-f_8th46zS-VkC%MOIuTHSlPSl6&Qj!)VTnT=05r3Q1k>JUfH~cR8hX&-6E{?5byKvP~rE^V|wjP`?oVAPa=ifOc-SOLXZkgaDIz~AW5o38P?)Jm6?bIk($1J(+Lsi*K`%b?AK1(4J84~JGl!iwE7mpa>jx@Bj|*5yW^jb)R>^b7`I!e?tfA~iAK6Q2XI&A_<fF(80FFS^8d|ei!TsY$(2n?Y@V2TAG*NM&@9cVJsP6^yCX-L`qMumtJJt{>GGC-2sB*R(lmjMt@X1Iz#205J#QY-U^#2~rT9c(L0QFqANO=MmG+}4|7j*231Q6J@<`3|^y;Sx+=J!?e5|*-DT`E}0a30kD4a6~194c!W09w{O1;g;tjNqFV|B!)q_)LYd>WtDHRf|+rDk-02l*8+9SHWnE2~3W(>~l6g&<QZ?1rOR(zIO=p9-04ikQCyoI#s2@9BUsaw@r^AndYo>yp2Tm*VHgpQK7qp{2mxC5)k;=>o-bF&@e_dk~R?&o!BhsqwX7mBXHi0(&7d4e9vdF2Jy#o^NYW#vm8ZPjwS~cQ?QLtHhw)9io16d9%qH>aZqp?M~opy9Qzk^gnfS!GjOyAMH;J<g-!Dy62G?hS4i|*gyt+XGlR^s^kG}Hbkswd-mtX_qM5_Nq}IWN=^9c%2jsZ*oY(qr&c%HC<Yw_r?t?lPg+0x*0{idQ_rt9xbRCpGZ&^44$6*hXrdpHEL`!$A4RCKn1Q0r*qzxAf=7VsNKQhEew!8GAu913U<qMrWSN#GS(-=AZkN|%h^;$NmL1w<W4*+RCI!zk<zri;bzw?VkgVPIU=uJ~T*GE7;fzg&d&=FFe$RxLc*&RMJlL^^i|mjrZhrH~&RW@rLtIl%n%eW-FPHl>!v{IYu!3>j#XU{+3i27xa!7Sl5YI?r#pC=&hTHN@mh{mW)Jq42WtRST28co!hqq8(phySUFHSDllwsPZ3qM=X_d{6mb1o^Y%h4kQ9!}NciT6kNIqPFEG*(QfX**#Mt=T$J0f;h|)@k?en6d2i$L-VI5EK05zhs1==8iZ`YQP4|EJIXO66`NPtK2E}N@m>0xH?ZU#qyHeok-#A<S5E7h+*06j1=2o`2gqm*R^Da7Yr2Vk4o-ZpI?RS00000*zQ$<gGLIp00EL7owox3S;#%;vBYQl0ssI200dcD"]:
 for m,v in zip((P1,P2,P3),json.loads(lzma.decompress(base64.b85decode(bb)))):m.update(v)
def live(e):
 T=orbits(e);Q=inv(gram(e));keep=[];cts=Counter()
 for j,z in enumerate(T):
  k=str(e)+','+str(j);assert not(k in P1 and k in P2)
  if k in P1:
   if P1[k]=='g':
    v=vector(z);assert dot(v,mv(Q,v))+F(14,9)*sum(a%3!=0 for a in z[3])>22;cts['negative']+=1
   else:cert1(e,j,z,P1[k]);cts['stage1']+=1
  elif k in P2:row2(e,j,z,P2[k]);cts['stage2']+=1
  else:keep.append(j)
 assert keep=={0:[1,9],1:[2,4,5,9,16],3:[2,4,5,6,9,16],7:[1,3,4,9]}[e]
 print('single',e,dict(cts),'unexcluded',keep,flush=True)
 return [T[i]for i in keep]
def triples(e,forms):
 pm=[p for p in itertools.permutations(range(4))if eper(e,p)==e]
 assert {p[3]for p in pm}==set(range(4))
 T=sorted({transform(z,p)for z in forms for p in pm if transform(z,p)[1]==7})
 G=inv(gram(e));V=[vector(z)for z in T];ga=[[dot(v,mv(G,w))for w in V]for v in V]
 A=[]
 for i,z in enumerate(T):
  for q in product(*[[k for k in range(8)if k.bit_count()==s]for s in z[3]]):A.append((i,z[2]+sum(k<<(1+3*j)for j,k in enumerate(q))))
 seen=set();ke=[];num=0
 for a,b,c in combinations_with_replacement(range(len(A)),3):
  ks=tuple(A[x][0]for x in(a,b,c));bs=tuple(A[x][1]for x in(a,b,c));sz=tuple(T[i]for i in ks)
  sx=tuple(tuple(sorted(sum(occ(v,1+3*j+h)<<k for k,v in enumerate(bs))for h in range(3)))for j in range(4))
  if (ks,sx)in seen:continue
  seen.add((ks,sx))
  sums=[sum(z[3][j]for z in sz)for j in range(4)]
  rem=114-sum(ga[i][j]for i in ks for j in ks)-F(7,3)*(sum(v.bit_count()**2 for group in sx for v in group)-F(dot(sums,sums),3))
  if rem<0:continue
  if (bs[0]&bs[1]&bs[2]).bit_count()+(sz[0][4]&sz[1][4]&sz[2][4]).bit_count()>4:continue
  possible=True
  for i,j in combinations(range(3),2):
   x,y=sz[i],sz[j];u=bs[i]&bs[j];d=x[4]&y[4]
   if u.bit_count()+d.bit_count()>8:possible=False
   for v in range(3):
    t=u.bit_count()-((u>>(1+3*v))&7).bit_count()+sum(occ(d,k)for k,p in enumerate(pairs)if v in p)
    if 4-t<max(0,x[5][v]+y[5][v]-9) or 3-t>min(x[5][v],y[5][v]):possible=False
  if possible:ke.append(tuple(zip(sz,bs)))
 print('triple',e,'distinct representative signatures',len(seen),'after Gram / named bounds',len(ke),flush=True)
 assert (len(seen),len(ke))=={0:(8,1),1:(172,12),3:(333,25),7:(554,47)}[e]
 return ke
def many(e,ds,pr):
 n=3;pp=list(combinations(range(n),2));h=[[occ(b,j)for j in range(13)]+[occ(z[4],a)for a in range(6)]for z,b in ds]
 bits=[sum(h[k][j]<<k for k in range(n))for j in range(19)]
 cats=[[0]]+[[a for a in range(1+3*j,4+3*j)if bits[a]==m]for j in range(4)for m in sorted(set(bits[1+3*j:4+3*j]))]+[[k]for k in range(13,19)]
 ng=len(cats);sz=[9,9,9,9,20,24];ix=[next(g for g,G in enumerate(cats)if a in G)for a in range(19)]
 K=bins(e);adj=[[(3*(a==b)-K[a][b])for b in range(19)]for a in range(19)];B=[[sum(adj[a][b]for b in G)for G in cats]for a in range(19)]
 dp=[[*z[5],z[6],z[7]]for z,b in ds];sv=[sorted(set(ix[1+3*j:4+3*j]))for j in range(4)]
 qp=[(j,k)for j in range(ng)for k in range(j+1)]
 tar=[v for j in range(6)for v in (sz[j],*[-sum(K[a][19+j]for a in G)for G in cats],*[d[j]for d in dp])]
 for g,k in qp:
  G,J=cats[g],cats[k];tar.append(12*(g==k)*len(G)+2*len(G)*len(J)-sum(adj[a][b]for a in G for b in J)-sum(t[g]*t[k]for t in B))
 for g,G in enumerate(cats):
  for v in h:tar.append(sum(4-4*v[a]for a in G)-sum(t[g]*v[a]for a,t in enumerate(B)))
 tar.extend(8-dot(h[i],h[k])for i,k in pp)
 # Last constraints are upper bounds; nonnegative slack, hence nonpositive dual.
 of=[sum(v==7 for v in bits)];lob=[3];hib=[4]
 for j in range(4):
  old=[1]+[int(i!=j)for i in range(4)for _ in range(3)]+[int(j in p)for p in pairs]
  for i,k in pp:
   of.append(sum(u*w*v for u,w,v in zip(old,h[i],h[k])));lob.append(3 if j!=3 else 0);hib.append(4 if j!=3 else 1)
 tar.extend(a-b for a,b in zip(hib,of));tar.extend(a-b for a,b in zip(of,lob))
 V=dict(pr);assert all(0<=j<len(tar)for j in V);yy=[V.get(j,0)for j in range(len(tar))];it=iter(yy);take=lambda k:[next(it)for _ in range(k)]
 loc=[take(1+ng+n)for _ in range(6)];quad=take(len(qp));cross=[take(n)for _ in cats];host=take(len(pp))
 up=take(len(of));un=take(len(of));assert not list(it)and max(up+un)<=0
 hh=[a-b for a,b in zip(up,un)];gmask=[bits[G[0]]for G in cats];tot=cols=0;mx=None
 qd=[(j,k,v)for (j,k),v in zip(qp,quad)if v]
 for j in range(6):
  pref=[]
  for mm in range(8):
   bm=[occ(mm,k)for k in range(n)];pc=[bm[i]*bm[k]for i,k in pp]
   const=loc[j][0]+dot(loc[j][-n:],bm)+dot(host,pc)+hh[0]*(mm==7)+(dot(hh[1+j*len(pp):1+(j+1)*len(pp)],pc)if j<4 else 0)
   lin=[v+dot(w,bm)for v,w in zip(loc[j][1:1+ng],cross)]
   pref.append((bm,const,lin))
  def gen():
   if j<4:
    allowed=set(sv[j])|{ng-6+k for k,p in enumerate(pairs)if j not in p}
    yield from product(*[range(len(G)+1) if k in allowed else (0,)for k,G in enumerate(cats)])
   else:
    for a in product(*[range(len(G)+1)for G in cats[:-6]]):
     d=sum(a)
     if (2<=d<=4 if j==5 else 1<=d<=4 and(d!=1 or a[0])):
      for q in product((0,1),repeat=6):yield (*a,*q)
  for t in gen():
   di=sum(t[:-6])
   if j<4 and di>2:continue
   ss=[sum(t[u]for u in v)for v in sv]
   deg=[4*(j!=i)-di+ss[i]-sum(t[-6+k]for k,p in enumerate(pairs)if i in p)for i in range(4)]
   oo=di+(2 if j<5 else -2);deg+=[14-di-sum(t[-6:])-sum(deg)-oo,oo]
   if min(deg)<0:continue
   aff=[sum(v*occ(m,i)for v,m in zip(t,gmask))for i in range(n)];valid=[[]for _ in range(n)]
   for i,d in enumerate(dp):
    for b in (0,1):
     if (b and(not d[j]or aff[i])):continue
     low=sum(max(0,x-(sz[k]-d[k]-(k==j)*(1-b)))for k,x in enumerate(deg));high=sum(min(x,d[k]-(k==j)*b)for k,x in enumerate(deg))
     if low<=4*(1-b)-aff[i]<=high:valid[i].append(b)
   term=sum(t[a]*t[b]*v for a,b,v in qd)
   for bm in product(*valid):
    mask=sum(y<<k for k,y in enumerate(bm));_,constant,lin=pref[mask];w=constant+dot(t,lin)+term
    if mx is None or w>mx:mx=w
    cols+=1
 val=dot(tar,yy)-80*max(0,mx);assert val>0,(e,ds,val);return cols,val
def sumint(e,ds,k,w):
 h=[sum(occ(b,j)for z,b in ds)for j in range(13)]+[sum(occ(z[4],j)for z,b in ds)for j in range(6)]
 H=h+[sum(z[5][j]for z,b in ds)for j in range(4)]+[sum(z[m]for z,b in ds)for m in (6,7)]
 K=bins(e);W=[r[6:]for r in gram(e)[6:]]
 val=114*k*k-2*k*dot(w,[7*x-12 for x in h])+dot(w,mv(W,w))
 for j,size in enumerate([1]*19+[9]*4+[20,24]):
  mass=k*H[j]-sum(K[i][j]*w[i]for i in range(19));a,b=divmod(mass,size);val-=size*a*a+b*(2*a+1)
 return val
def test():
 for e in (0,1,3,7):
  filt=live(e);ks=triples(e,filt);cnt=cn=co=0;minv=None
  for j,v in enumerate(ks):
   n=str(e)+','+str(j);tag,*z=P3[n]
   if tag=='int':
    k,w=z;assert sumint(e,v,k,w)<0;cnt+=1
   else:
    assert tag=='mp';a,b=many(e,v,z[0]);co+=a;minv=b if minv is None else min(minv,b);cn+=1
  print('three-host exact integer and shared physical prices:',e,cnt,cn,'physical columns',co,'minimum strict integer gap',minv,flush=True)
 print('Every small old label supports at most two one-small hosts. Thus n1<=8 and n0>=13 (or >=17 with no complementary edges).')
from functools import cache
from fractions import Fraction
from math import ceil,comb
@cache
def E(n):return max(0,ceil(Fraction(161*n*n-630*n,420)))
@cache
def lb(t,n):
 if t==1:return n
 if t==2:return E(n)
 if n<t:return 0
 dp=[0]+[10**7]*(2*E(n))
 for _ in range(n):
  nx=[10**7]*len(dp)
  for s,u in enumerate(dp):
   if u==10**7:continue
   for d in range(n):
    k=min(s+d,2*E(n));nx[k]=min(nx[k],u+lb(t-1,d))
  dp=nx
 val=(dp[-1]+t-1)//t
 if t==3 and n>=8:val=max(1,val)
 if t==4 and n>=13:val=max(1,val)
 return val

def highsets():
 for n,row in [(13,(46,41,1)),(17,(86,140,42))]:
  t=tuple(lb(k,n)for k in (2,3,4));print('genuine high edges, triangles, four-cliques for n=',n,t);assert row==t

if __name__=='__main__':test();highsets()

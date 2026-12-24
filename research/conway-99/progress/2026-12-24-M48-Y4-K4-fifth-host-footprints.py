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
 return sorted({min(transform(z,pm)for pm in perms)for z in named()if z[1]==15})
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
import lzma
SAVED1,SAVED2=json.loads(lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;%19S<y`<Rp1?x^BC9kZ;EVW!ik%cb(|s;rb%0`eDBiL_MjKO~l=2vdl?!q7Z;VYW(Zk=K+(o_C<i?y*&Nd|?hl9fz%saSoMRZP1(-0YU&7L6!a7@3j;e(|M^KD<Pp*Sa=%}1)2*Yt!~G&kjomrFV2qHPG@ZwkBJ{{ZX;O8I<-;9C4^#MJNC%IjV(!ld2`s`Q3_TXb~6VHzny0Bnu&b>y@=lS5E0hcgG&>@dEby}6$2<al9U+ca9#VJYkyqk{Z8ke}C2K?CXI``c?VeqER_e-~Psp`O`Ws-H0_;5P>44-kuF;)$0nnw}YP8~vOA!`(5x)IHGF-iiaz63j{-ECEDcFnv1ucpGBbHbA|M1F(4(Z5Zl~KIy%^bgZ~SfGl<$p5Sw8?dpU0`ruL{96*^}L2C6Df2!@x`~r3oPekx!<xHQTo1l3snqNw0I5*m@poQ_c>M`NkMRPsK{P$z5N6s8N=*8@dai<Qj-Kilabf{Xhi+EQo&X%muQ$y`2(QtE20a5getSD<oEN5@YcJFsoD5X+mi4?_&q9%eL$=|41k^oO#V#z37x69<!tn&_rqWPEmLSFKQi#9ULd$cvk@Lf5S<FqjDsX8`>0%Q@+8*nP}$P6hVu^X<z{xxWn)fQ6bg2Fcws`4D@$gz4!PtL-$^~LTq1z=!QR$V4T`A=yvmlG3>{}?tL9g*hx1S15|Kr${9oNBD&)>E-FmRW41j1}CPF0-6fGI#<g*X|>@cn)YPO;1Fz&pfHVxDzU<f9Q8M_a!o!AZv^-&G+rQ%yx7jS=AjpmgF(E6`_NOaf&>C$)gQzR^G|GI&TDy%zb7BX&rP9|F`Gw_#IC$o=4*_DA8c*k5Ar_*ZB6*WB)4^yUuS083YbQ=k)HXK#Q8&DJnL|y^9>2h8LO?0_$XeClW)>k^%HTT2{K*p@vwO9;?EMbvEe3svv{?EUNKn4048qQIA>ZO9I2HWr6tUNZ}Z^jHav2Py>x&3gjmfX$PYlP<v$h?aDb!?*3LmZLkufu_$rw!WGae7Ed4*!xoUGn@xGB-VwQl611G$>AZHR(=9}y;&%{-H7Daj-1u8m!Jm1cEOj-vsP1Qz`*@y|;g9D`4rT`f_bJ*lLfsl};vv|#vZB|_p!wwWRSV%ZvfBD1K@&tj8P^__$y~nvXd#}v9QLO4liEbVjNA)x0=WprJk|U-J#l&ttX<jv%nvaXBhWJ_zTVF3=w0p9fCjJQ2T9-vb(F5^w{FtYDgQzfJaVP-C`95FOtIHnI7KEWSFcf7F&Ti+gsvlc+$yH`<(R>>mAU+S4(>_4R)nI3`+wy~GI0ouMxQQ?dEwX`{bOPoQsNE60qL#2ae66Ex!m5T!HXp>VB%ipJ5=YE4uoT?zRbJk-L#u(AQ3H3_6<nB3B@!SBf@9vBkI32F0SrAFLAI+;Nm&4Kyd7eLD=4PR;tq|Il|&;%-f#k;a`HjHOI>z>0!150_(V`0IPFVOn1UZutWy?U#;2PS6|;6Nk??w({fwZ#`Mi+h)#@&<w0q-yA3SZ9C;iwueqDDDF<PTG#I@s?w~cOG9sfW*r&uCPze|TOaL+$9~-dv9Zx!j^?$}9b_!6ez1H&-+$0#L_*%nhF5E?t3~p8HM=(JJi*Ztf2pPZt^JKAs<B<q5dOwioxOEhav;92Ef{L&Kp}AIDrdxCS#g*TRiS=6VS??9FU+1C*;7wC^exfs=A9%<Q61H_12}u3qTQ{q%laNvm0pHF7RsTa)rlBAzaQ#kDtHla^F^y`uU~=@YPPH9KuVMUOGkU2|MBQ1n)VR^92%~=?vyIfk*@>NZf8}q)rGm;%K%E!~CWMgv7sy@YCljKep*^!wEYHMY7?+1q%KQ|c&24D@5!wC-K-WW?=fzkb60*3pxddrQ{QW`AqXYSgzM^%z=!Y5heI`18t9v}ZT*32-q07L1zF9{`s><fPWi0+Ps69oy3!YB!8F=nKF67dwr7nLHkJ1S}&oKkB$En=5-m~SK@9Cgq@?J-|A!?K3%Tl^4kWlun<u@q7fmcEb`1%z#Xm^*O#AShldU&A6W{0&5LQcCv?e_chyj4qfHc5xeXSUbut3|G?$f}%&*#a^$pbj#kZ-pkIgo7;dBf}Q5I3fcdp=AB)Hz1)?2G8YHlbQ0a7?znXA8hmE0oBcex4Q_Ethq*}O&(JjT2MuZ4joZ1Htw4>Z{=-Nd?*TAQ!MNMn1Z#$^u^Udc+aOG4CJz?LE@MQNB4c+JAA?TmaN8<FYUegO5(1C5g2yvPfKuP^JNVIzcKzIe$z|l`GA*AUXddAjcx@O8ELsS&B*r<)=!w!P8#SnZSW*L6<h9FgF;JQ6$t%{sK?ETBe+5A|LpHQj=t1O^*~dFE5H$Us5~KB0qw^04ek=UGd`%Mw7ZP)YyrZ#z4al3DGVi?*Ili1bb2UZB76nV)rF5ABZ@oJx6=SvYbs!1#@_w7v|86+)8BlD>fkhd5SO5G0N55Z;c$LBHP~u+86Peq89=_sy5l&#1WGdI6+wvh)dK{;E@S&GXw9!%*me^0)!e_HrK^CU3x{d6X1nTET<$?#?M@%jTrOOLF+UEwJj5*ag9LX$o3FSRbqYQ}$!Oom-d?kudbG6&+)=kcRhzx2@w_2hqRo!3U9yOq3jJsTfYTnPU#KzqRrq^CbnmIA_pTa3)k(14l{W8DnA*TR^4SZ*a$q0^iML^^A8zuH(KM~1>1XUcU@pcu->s0O7N&*Dr{!a!uvlXA%3CSbqb~b^P9|WHaKIIF?e%NrSrCX#`NEY*2Is+&BN#u33w8Ivo-oma8rP2tuXItL*6hrw?_b#Ssb-ddOZl#_fHoYi8b=2WsZES^=h`2GX8M%Y4fkaHsY^8xfn)8&e+=ovla;;oY(o>85J!=jT%cKa5=?sZ#~l1zH@y?Qoy2WLqHvYNtDMup2gbm)w|I>~QJdmIDL_r-#QaW=^eAlWwalV=8eWJvIqsY&j*TR*WjlD_d?=x~R=*iRu;%Ld`>Bf||85=uQcwc@Yn_G_Nm85vt0C2Y>(ukphwn<k?2~B`qDrjvr;4%{J!S-hal?(1klmHSd@eXD6Mla3qtv3qCLQ6vVUFx)6hC{AQ9|-E2Pssnzmc~!|BEH_FQyd?;;N3vxXwi=deu8}%tvliDN5_<iZ^$qcsM>#pey75*09b)n&aJrcYKV7klG@<)o2}zoAv`&a&#%~jV+Qn0fT4Y)}Jw<s^CDvNV;52U;p)_JfioqhKCxWDW@G#0|Lp~U5>8O-M;QPU)kz!%|4jp58_&4onVSlJ5iVoUcv}`dHt?#TM3GqiWNMlO}RC1IU(gANUM!CxFPB_yX~xJ184>6Npx<<$zXZ<k<L3b5Fa>JG(hjYW$vj@vfW(Fi8l=2A1cNcCh%Fe<{algu^(K^W-8(Yf>=C$bpDKBwXiWW;Eu8m(!)9R-i4JBG}Dap92M<2p%+upP9R{=r|m3LaLe(NYBAfX>!#PSmvJW|sb^J4$mDVrkqx=qo#fi(a?i+%BY_q8rsyPwK)?O^M+?KveIuN~9JB`HCPzQO{o=rt<}@if@KBIbm|#<$Fu(NO>Ckro!^YTVNCk;P3$kyUs!(7jf?lMM;oF4Y4!57F9!JW)`!#Q9iai-b7yzN9ev1jY3dbDXIsO;ZZ;wFJFO%}O<$a^F-?1RmnR`CE2(+H&Q=CI6V>2hN8rf^8W?CU(2_jh{?OQb6XZ|W08LA*FEiy!0-#~!+9+r;MTb%st;oI~f#A=Fu=`jRS%N985_siS`V6rsAbf%p!ws$vPDscQ*B=3X@9;ccfqCT0>Xszf#&cLewHJ=vyi8TyAeQB_kGRUbD1T!(1&iUJs$vM_sg9guiv$y8&f*Za`90cq(`l%i8MAXf9IOG1Hvr*C^b3fF(zl1kgUz(C}s0fFbxHCoWxSsV(6E;dFelqPR^BLzs{{6Fu$jTwD)j*?1Dn3FNBj{VJ{#d9HpCT~4?5`3+6rZQJPxg(P6%fjOHjCPN;y^F0Yxrxh{d@9B6`hF$GLVqLMwKVs8~J7-5Tm+)_4@v_+=tzGy8v3eYv)_w1KUq1789@FWz}}V05CJrA5F{*k}^MXSt62)Lp7ixh58*aq@j;a!8)d#iNt&G0>ZR<NvF)B@!j6Xs|d@SufAh+U+S$Xxe~{+D&atYI=BFnxSS2|+8kw~bN(k_BJnAq^6Gh~7+*%tq;_oyTjqt;<!|BmfODuAq||gd`qmWJ@cb~}Ti=bjF#%v4V93IrEeKbwUv16UAZk>Ta*N*-hAa$l^{a)*3B;3;jYVg8gt->Nsz<Z@yI!0H--#1XR3gDqYG&xBi2Y_}_p_iUtmjf2A%w)^JNPz0R2h(>QU!C^>^tuBYw)W0bWRPgIXLzn#M#M`_Yb-(i291gA?`sRChDjJ2G`mpJjoJB;Rwp`mQq+`w1UT{nrB69;SX|-Ogp^Mc?TF`sAro=-xjkvNp{xKo2svbvaAcL?C-#t?5kKAi=dq0fL6psQB2^(0Ifg<p-pyYqD(-HLhY$8L}V3_3KXvoq$E_#7}E|rzCIpN?^Vj4X#!5565r0p#QmKH3#z5c1hrFZ?t<>rVRIZq$C{Rh!QWMr`FdQPPrH|Q=V@GCbC?4!y+$QlX8xOvAAIbG-iB#l(8|v(hofnW*-h;}CvK6V(depU#liG^0`fsrTI@^eS=26INIqCpjWW@(0uJx3AksLmD3#|DH1H}r87}z;0b4xXc%i(z7I<LS@Lc0giYtb2N$#>{@#-HR(8D(cCVxLL^`W7KGC*m#sf!1DzdU=()Xf!AtuPtF3PW%(!AV}ewIR5|>u4K6g*@k4X0OTwcZ%Cplnnc>eG4v3=DRoPlEVgAs<)fc3^8e`YYTD&NCSfb!?O&svVgLz)j@#0kMY?iyvAh4df=VW>6I*@_w?_Y-?&~ove)_*<=FR2TLtvFm!j+05l1N{v}Jr_JVk+)EOj!{+v7{L1G(gOZPv5Y+V<4C_A#DU)M1tTAR%&zIWsIf2Gy2yvy{#+F=2>G&@s-Qw+vC$!7do4A`^w()oJkl{+Y$6Y)vwt+}{m6BH<j5W!7wv++x4B?1jVqG_)q8iL*&@NO+pKBgUk|-j>e;5YJfSAC=3%*@?~Xu@AZJSKd7#R;Vk27m;mVC5NO}sD%|5EWWi0vix_v!Rjmz0lsk5d`U|JBRFFb>?&VO|8{K*I@=>@uZ2>{>Uk?EaSyMPZX1rkksCD3d4KXjXt4I6Y;dUH%^MQ3D*m!-@PquNmxAgRkg1)l6GaROPVRohP21tf>~LJi^!~ucjR&c{-lq5Nf^jHKx2^A7gzMmYZj*S6#vjH*j4QSJDU5Fmz;Q0YN`etU)fS_tgL1h{&~urJE`HqOK#?2p>K)nGaGGN$VV*Fh=Yr^MH=L!ts{`i(*BfT)G>dlSstEc6qEBA#iOx$YFcu1*IN0U~6oIK@bhH~#3tu@f0<<wu64;FC?R)4f*r6Q}GnW9mN3v*ZvdPyI(HEf0rDol1NlORLEmTEODb8`7bislNUE}a=87be-AwK9iGj0@e3qIY9s_l(dkPN-Fh1KmSGT>-4M)Q}CP411LiFU2}E7DwihZoGx@wu@Aj6-8%`6Qc#+uizU^5dEuTjYZ~>iKGm>BqB-2UxxaXPw;2QcNV%pX7vudxj{s)i<01e0yy~REby4l{X!`yn^JXAnco<XE;(((<1R-mw2*wr0(YELj|S-w_{MyZX$%N-9p+EpD9GH@1pB<qS97}C!cF)Wll_A8^8jEYE{+J2Ej|Nf{>U9ULcAoe^3HxP|N&Jn$fw2Mh6n4nPrejnKZrmno7~lty!4#EYT%w+E#{;_gp(#${P=$eQ7D(FuBGFa&LcM9mujyQgDH0X9xC_n@3wZwXO?U>s?@nGLAiPOUuht0jV!mP$QdPChph5Tzk|1hwujSr@){P=dH<wrGz2u><~!^cG^_A4Vu~MPUJokoQ3A~AI-0dwrmyXGZ4*zBU|nc3RV-=YJ2o8+usf+ose}6j)WJM?EoK)!l>2$n#Ib>?O(g`5iUT!9NDq<ZP&y|jJyb4b0|tFv|1!#cC{#x`ed0%tWc0Go7eN#Dihbx=Ks!UQfZ3nx?sh2;-^Vf#W4|I#S>-L$K4i{c%8^XT0V|R24J>}IaOzEi|2qfL|4~LB(|L|!x}7vSRB8KMj@9sndc%Vz5OouLN)LCQY8T*8izdJgDKqD0Y-h$ZCx}c#Y4RKDqVAf5ln$f(QCe+5si^Zcbx6e8Ak<fGV{zXVaguPB9?Yx2fxon`mqQ%TxcA#KM0Bn(6?M?cH0-84<j7DeiUc+_gBU?N9u=#%oDxUy&i0(dPcV=5c*W6gF8Xk+nFNbCp5fwc<X?~t|jNbIoJS11^imtzaUaS^v^XQawC+1EzX}x-UvTTQB7sWgY02fs#IICbZ}7RyK-3^7-@q4Q+ZL{No5?68J((4Tw`H+T1Tc0vNjqJ6aA!#dO#seTPMJCbr$Ff8e&${YU-}NP2uEy_Dv5crDP9<AS7C~|0wc6^!*u|B3_PjxKKTTz&VPcD3(Q2cMd=1B#!dXOnnSVRqStQyTWA3Ok3O=iWGA^fd5P()(oU;r`F*s0VA(1jvpbWd+~YKj*i!zg}qe}e+-A6X?dL6tdNhPkpnXiy$9-fpP+~d^|t@9GT<|4d8F*ia%WFPzmQz^PpoLAx7)Rf)%C{2ADOtD_reao7Qe;MkBe81>CU}NK^A7sr|)W4926Znyu6%O!6>_YQosIWKAjq6^I&=o3;H>+zXqZBXi=}>*YDIJshb2~y?Tjm6MV2U$B1sNqgU7@-kB~hhs}?KSC%@T8_i=3=F`ekTVo`;&3cqF!P+ue<}*K?S?!dJtk&qMcG0zoN`(8OwkL`NQ$)=H3vBL_V*dw|U!8fXyV8aAV$WDU)~1(_Qv9Xz1M`uwlNB{r=lWmXdA?UOt^9@kC*-S`x&&?>Z{nR2%Q>TEAgm6j89^QKKSidi${`Wgv)Ih4<SVU4tmN1zcVngiNqSnLLf{)+6Tfe}vWE=MvyJcMnw}l?u&MM^NA97Rjtp0|XvuAf^(8@8%JXI1O|aN|;P9-S?61gbDFExBZUjPpt2K<;t!_=up3drUN*^_BH7yqaDwD@glE9qCBRJ!AucLhBd2M#g^)s1&;s-!{<?cFsbOt1uTXGEGV){z7T^cp%9;IHbS4W$?HQF9I$rn6cfQ?(-@K}e2-O~~w{?hOq-?fZaY%Ylyi=}10*PjaqBv}yG0&k%@EJ1L)LK=jX+ob#_%aerxPoa1rUA*p&6EuRp+l!vLC`WP3{7A)lAYL+RR3yGike#O;3Ay4wX^=zC+lgy4Gq*kIDH0#oHt9Vd?RTvSM8QkRC!eSl_+(9<Xc5?vFj^$^CJfhXq%8PJNE!%+S(<D1Z>=wIGRG9Nf`ay`5_fAP4E&C0-A<*XEP`s-mMLsfaZC06mgi_p;zMA7VHVAAhb#N@vP|__QLQgac-%v8PSSh7x#W{O>B02$u!tAtYbilMv*OHllYj7^Q?dib&bE6frv<m21*8~{M4KjQl^;VMP{5nNBTjj|rp9HMS!m)Jq-M(!9N}vP|5NYDaj-4Y`vv$;Ol%$55|-cw99+`y0`(_0iaE!_M2|fgQoB+o1G`g`cwnaF)VISqQ`KDTRX{2kqa+Z$sG80EH%M(+EI}UCx%qL{;yI^z$}ZEVd{Ze(7uZ%zfUoR3c$a-nZ>NhEUKIo_x}8hSBPZ>Bm4syC{M852f&1?dWu0Ipnv3mZC&*<lX)H<eSq|sVSLpj~{W7y`za9QM#^K_h+&;RrAH?Z?9M`Eu^KJWFkFW2?cI|q4fR6b~f{V?aP9@0ysu8bIr;(Nt70QV}vETLl=*MDX!(DYNvzmvH7$)iYiffKmoNY5Q5~72S=`DZOf}YqHW2=L4eqe6%S9ts~eqO~G;9fYm6#h0mXlxk&$8BQU&cM7sXh+i=FU<b}_}!1p{4MrOcD#o!Z3O8y7O&B)(_`edows{B>N=GJtcCS{)1?THt_S&v9aK9!&v<mABMI)B=hcBEfhRvEkA97LqXoc6a4}HgYREuT>_|TP>y!-Em?9^+Fp!P2l16Ic+%xgaijM4Kkr5H~Gm&{M=Y^ucn6kV;Eao-|MSAN)zCfAS@4nHz7EHQ_w3xg9*kvabjFk++M26hcb;-kfJ$#zW7fcoj(x|ffJ&q4;r`WXHJA#}3=A)z+jcr49fJ#5$R`*jpe`3#_`xJ5fpP`%|%1j>ux1IS$Zw>j@bm=K$)Jq$otoE6=pFYR+v#azJ|Lg48C-I>m9X5s|H78P^KyYUf=^V#SiUMqB2h2pNiF@NnA0hcxJah}#jDSq*gqq}UC7(V&FTZK)vA{_gxOOv-ZDsXvrH9@GVDaP8;QBd`ytBPm3{clk@ymt;<jb-6IAwZ`e4Lg*m`RCZ0N^U6b2~%wk(-+@J<t?rMIsP4Is41pbyNI_N3Z-i84jmb=svA2g=+<c;X+l&#cPo@gy1d+Ue-3}GZv*By$4<Yw@T4C#DLdMb|aH0!k}K}$V7Q9P%ok<>NOXtTXyt}AkFU$kfiQS2@o7|mTd^hspQyyhp(t7$GkK_^s@_`8uMlJundbmCk6_2=?atm_EZhKRYGiNe<9zST$Q0B2Z9aZFN0o0qA=GDWj7kLJx5`oA>x#zSc_&^rVG?^a3E2cP}JubeVsDX@^z0UXbvB^tgN1yV>9f;79x!1UC>&)XScFW)Q^K)j|n<MqxHG#Btdp~_-k5f1}sz2WARl1!c@Rg_*0x(w$)yl5$&2mC?F-($nkEyE#FEt=)J>tqy2(==u{79>$p1dae1MH5Voi7-Q)OLwGjCH&$tRpC;jpXMH%=jee@8T_y6n*RXNAgM_Ovc?@BVuKWUKFLK_1NM3W}+*za<Ng@jEzyecSD<E}?(=s$&1K|EGXtao&=-(*0V!L1z4jlih~p$`M)eWuL^12vuFrOEu`uA1+zwWz?-gq)NOJNAr0P>)<4rx%`tf7{+^X=>fR?6wK$b=e6p80J-^%j^7_xL*4-R5X)oYV_D{!&G#@55Aq;+_4d=!i#l7EMjLA;ot8<FOhK>=-Pl+LKks>?ap0q$%5qf<W3n5poLp*8i7<+6#a47XK>iY;#Z)!o`y~OTF|X!)2u#9ZM1HNh{JZ*_%y>+#%c)2`RP4TDs_uIg1?YrxXN1fb+IZBC|SEK&vPj)A(xN6_Zdm$Z+N)x<uCheYECB_mdX#CxHeO1?GtYg>Hfr{Jd_yaOI_SKcK`k(LOhmFF2-|H9W(<(8zXpjm7@dhF-ybGIScX<wduieu}^HU6N8-NN5e#^$qsw0n{Gm}a6ivAHkx~UU}p?U5j9pFSMq_*7WXu>-#)%UD&C;95F0Pj(A;VL<gQ1$TREg!o|_YznPL1do?#O)?;Lg$tbMbQ1e(N2fy6C{EnTwH!C2muHFAFEOjq1FJzevPV!F#QLrD7zSzo&UoidLxe&63wdFUJkPhUve=8xs6fm53dw==peZ#o*se06Q?fu;$x=jKA&$;3RKFW`y4-Hq8GOGG4$_YdfMXr8yXvnr-T&|x$Qfh`~Hdd>nwmArgay2kU}J*huu6<a;Ct*v`=UV<;%(x#SfL};N_!sGeYCJbb_xPK+14sjK(J><4li1c7;;SPg(1YbjEeh-%mYePlUSaTJw!Hzppwm}t%KfrQKu>5HA28Ku34oKAgyJAT;?BRUwQeLLaaSTWm%7j1p@<OiFB6sYQ?3Stm@^6LBxMB#UA5ID{3t09^#*2e2f*Eviq?>G6s=u1M7B>SO=E5uIHLmFN9@n1~AJL5d1VPQ4Oy22sa=zadg>+U9TVWDxL?}!3OhcvD=Hw-DXw8dc*Qu+;*^UgC+p?3xgH=INanZsjV>j}x60zj-#*cY}rSB+FyhZ+h29kA)?@p)<GyEz&1d)@JhDBChI?I(yQyJS}<sZM~0?tJ~JsN$T^J6$bJJviP*Umufu+ew^WAKe`+JFqlGu=gE{Ld(*DK5J540>KqDdm661%o)F%xTn=c1bx4s)zCgcDr;5@1|*5+(lrzz)nDrmrHd0#+##qSkfn|6dYtd^8KdQNbhZ;`fU_6ceF69qr8t0I*Ad%<t!7+0&%FU1(BtvSI+hb1OU9b0ZUVr$T`UVJG)bm9bOUk!a*LGjt|X$%Bin<nCqqg=)d^>EpYj<)6j}HC;9KnySn?+(vk{}HOgwLap#eS$^_1Tv82j?sGXC-KgE*bR7aG^aoWTtBsBTnY_j?49WAh7i7g1r_do*rl62(wM}Y}XhdS@;`E^WqM~fn~4`1a63LmF-9GI!IZ}xyQm|w&Rz`$#+E$p98_trt6#1xygF47}-CTxYx2avx?QXsM)ecYTR2#QCLWmkjGlhD}98PjlizQ_od_Mu?<2Svu;c#w-bDp{2i*ObY%b2g!Rw2yw&NKVJg^XFEm>tqDNA@T3HetOxBT3mq(ORfIgCiAYB)rv;(41wkp^3n|DM!g${)6=?kvvemCyF6{tl~4TQyLhqp0=Abm@yoj?(Vm1GThn@{PYCh%kdKU4q91y4E;|tfl7*;=o4kfNCPbF(-r^$`SRlaN2R#`7#`!Yr^Q(R*JvWj^5%`T4QdbLze~sp_gIpY)kkdpsU;DdgmYq)vE3!i>O5@9C`&d1*+@f$r`GWb7{v&kkpD{sL6o>WcCTZx3dGi=L6smWN9wH31&DbFsWrFC_8^T0WkHxKVzv^Q`BQ?Nzt&FN6)R>h~M2!{YpVx8rc$bH$>iLstOxs|A@cv-iVtEprNCF$66E~c48L*HG$2pc8v&k{`QLwnA?zn$hm5D})brGd^iKvY$Ew0bOA<X~`RV`#aEs(}}qNJ;X0z|?Nv1Yewf6!+f)y#P$WCVGn$jSaEK0A!8@i8S(l^+1I!OdI@TkFi=jhu>3rk*5B&4?yyeF0p<URRA~V`ATK>d3^?B2m+MEcj?8B1i}T;N8)C&p#8q+rV(N<^@p(9fU5Me@$9XEGiuR<dvK#&?jq)*fzC`|3rl%_W_f>7UgrOCTDM<lmWY6a8-Jnvk&W@NKL4MH(hKq7_g{NK?TB2x!$lt2wBp5ftmnfql26>Ev2%h&WujHitw^Tj_JcLacqxG%GmPg5fJ<-Ib1N2l$|Q<ftWfqd29{p%%CsgP<_*pjSrNhVaBh$LR^`%C=V$2b~S;pmk&ZlPpM4VpSdoA)_K;a?{DcZ1{eX!HKEZA4ijhxkdiL%O8e+S>;y6n&6ic<mpG)WVE(T_m<w-LcRbLR8N(1$R`)cnH?QuNPLFom98@GqMF}H17nitEYVbmg{uVe;g(U3y`lPb6v*)tu%(z`yJEG<A8y+Hv9lKl~CC?YtoVaB{)B+K8q`Vt<Kn$95TKy41aOPM&rdO7st}Wx1|EPVgIQNo6-qO$mUG&vP@rSyf8qd{iCv@zilTf|#Lb1Iva9SUt_i0gGHga{>8eNO7@wFPoqdDT~_0GOz5k~4bJ(Vx3=@lA7z|R$&-7P@DyVI@(T<Yg^$g=FomzR30X(rW>)U;?S#=UUR?;Tu|*E(Rr5<!$As-&?eNBB4A)j{JrUbvIfQjJ4NWAhURz$gN$C(xfoPxQUt)h++bDm?Q10{oU^Df1y*by;FAK7|x{phhMGvBw$X_cd8<fD!6?cqlTkzeaM9X#N!)&PT<KZq1rv7KBM~{Us~2S}pm-NGtwDepD~~&UC+$($>ZG9!`(xHktCU$%M*x<M3?(iMJxX*4OwQG^bg$SSfNvUTwD@t18|I4aoWj9b@40sN^XlWjKI|(@~VvS@~;KlgsUAAzrscn#8_j9-hye`}K2C9HEZ5t#zycL>`r8{n{J$tkjlgN+1tNfOf%HR$&|_zcwtxG4zQCufBwD#43>mr9Z{-bRnDO_ZJlBW~OowYWaR9Q5`gHtEd-E5$xc|KeB9(Pd<8xErg|6`~}RMh7E^VS%LwKiHYA+qsbmscje!(*4ks1svvXj^o0}LL49SXk+=+a5g0kPk&o%g)C!(j&;9Enu#$$|5`>B#O2r?;v(;NF3)VS*>LOy6h;mHjG-s&c1c-a?fpT#=dakaUpP#HulP-{VxN^<*GfOTy!_zvvP&aPHx9@Z8laj9ZC6;!W?Z!!qN{`zc2xi&upSTgt;{?W-Bf->FWlVtfnyI{Jgvp@>wm$<NdM(WV*OrNUu`SDdk8McZ&+*je=9_FT5r=31#ToCXfsg%nro@(M-)LaX=--J<?^@z~ml|ONYn9Q?r4k>vgr>HcnS{p%DTk#Bj@zomz?sPO*E);S+!?KQY<2%ve<#TelDs;o&$k%a-GlUx<0w_Ul{-9?uyYt}n4FyZ<tV6<(o8NoOB?=Qq?iy0w7%I-#g^DQ*`FSba`$VtJG@_}2@>lh9Oy{XJeY-=<QjUod`X^;YH^dac?wPjnsn(|0f=QPyND57EPDYx92?>o55xKJI`C(N82`IjI)l6kiPZsV=mzh;DJ=;;8q-Exa<4|FT^2Q#NIFiE+Iq(}<o!ydbp4XfIAjt3yn!HMzFiP8CL&u(vHkM(?rxvvAmX=b4fmCL8urSefB(iRE?r_xE@D(r>{%A824Ml~jcIY(22;)MN=j6Fby0V?GFjj~h97g!sx7EBuQh?3yA>xWsA^GEL32vsU+f%fhES2|EjF8Zv(6mFMZ5%?n+sSNXPd2e)dHdCuJrxtgH>)6FCqFN+o!FKAH_#BCWx|V1_+8rj@;f90bM8krR@ZNH^ie8(QL==XSajBcmf3A)KgoQg)>7XtmOUSvRg!MBm5n&Sf{5IxLgOQMb4CyR{U_Z=DC(itac+Y@!Bmpd;cYyw1)$<;s3z#wF(yq&b|N2%WEP;n{MsEBBA<XBjIcbcCo0%4t2zjGWZPic?tdZh3Ci8kHFOdWwbEANMMClAPBP{lcBC7P|H;{=8~|3MKU^Lvy#=4c1hP@?pw!E@?{JI+0mmdfO+(l=M9`4IBEbqXCQ4pfRngFZ_HpS{~U+<U;v7yG9?0BUoudw#jU!An&vCmb0cbCTw9AGd8fn$8V$}P(_YHvFkvs$Zodv^p6znQRI?JG)<`&e_cpHT_@7NfjU#hIC8d21Kc#CLjCh7s2U=sW2R1FI5~nv3fdvo^9&-taQxy5&=UB#S`{OS%t&3e-$nPF!N)gD3bB~~<YCiF^=eZ?hy^@||9v<_i%xTf2W*?3?TfVx8ecCn>j$V<@W-{FiQ1MQ-I#cf9eLoCYsX&Bd8eABEFtC5mo0M`ksa>B<`q6d0Iv544=$t?y=Ji?z4aG@hf*Fdubk+OJ=G1b}mdfP_wFvUR;`59<dS(3}02SyU#M*DKYd?P0P5Q5Jkwxtr9-Yw=lN$xa%%Qe%UX~*!*s&>=C<nw1#i}PoyO7cq2InDLxTymeem?XtE_PSjZfCcrySxp|Ha2TduLrA?poKWI(^>gY1e)|s9Dkv|Cm<`L5=kIbn;{0M?T5JdB1uoU>ib6!-!Z_6`!cn3b7pu0fw~fh*|d_`Q7gwNCrm#SDi=CmssF9*9&eS`axXw!2JA}XC}7wqr~0|5|Hr#QWkqH>MmexYSZ{U-k`?gvHprGWTiG%@aTq5wGOp|%B}^297r0?OIa7s?saF_1pG+HmLkSdOpR(U;z09rn-P-&_uxUGlDayf{Cl<S2Ti9|lc{DNR-KGJ@|BojO15vhXG26n`ixh%efLXdWNT_~$59S~TI?=R%Jo^Mue4!nUew+8hn;e-nfX?`(C+l*7K*N>lKP!TK>pyJJ>So`hHj`CjprdQn*i8Mc4b^(mEg@*aA)#R$ah5pH{X8nN${@KfZy+Cl&+l+pO-ZpyCZ|_l0x24Ge0lcJ<G^!>`qpNF!vb`wOth2uP#FeR2N%l+ZhZf#Bdx5$8k5{c>b>HllCIKbVY^eVl9Jrrt=vzCLHTs>3)NH@Wwy=a_b>SoM;!NcoshwzpZaOFF8gT$D%2q?l=SQV!s#@+tz&{mu3|=CP+GpRLw(TJzPPDZstaZLvjEkb$&OGje$Ls1ggY#syz#)$8IM+J5CE(ldrLW`Vz0P0^K%G-9T3j)Rpj!tJj)E*(rLo3jmo*-zhT^ozmal8dtwLI7dEM@D@SFR8j8T4xwLz$%<LN<-?f+|PJpB-CHUxlG3)qZOl`$>oNEQoQs=9HN}k!^eg=&>ieh4UI(qaddkmdbof5)zU<gllDZE$(4N<ETMn=Sqtr!8plDvvanYIMV=FEZi*7v1aES=y(xKTmyv?epIvD7mjLdmHL5ykMD2%5dkM3PC#^>%^kMNT!e^p>tP((8X-D+Z*prn5Au+;=hVnZ#h(CatJ^?5@E4!%}6kFQcoQJ%}5EjC(RWO>%@@El5?kjeGd)4kARhBoB1N4+THki$sYFmFxLbRo}abbPDSa?sRPZ7G`S8lp=>!$QiIk^bT^rBQe8ij5|Ujn0v<C=?_t5N_5}JyQU)C^^^8@@!bufRgsw=#}QK9rQSSfeRLXs2KWP>bRq1lIY8TIBipn=xQr$;Y;8He@X6uZpJJbWUga~F2{?C{+{)aG>_UHV-1_<ovN^%yu%0PZ!yP7c(jAJqU^+G6GTHuVb0p}51zFFYzh%xrXbjp{pDu$7z!KID)TY?KBq6*WsJ1K(b6%bVWx_(62d2`A@)|PFciTi&0WL=^GkvUkB+*~^_YT^E54vLcU*;ghc_cGDABJvaVnu7@Y#?VhN{1kBCwC2cMz)|X23;}+@PqO8%iL2-6m9lbN)Tq~)8_E?L(TH!Vy$z!tFGa0Y1B?K5s5S*d>7~%CRoPN32pQ_v$52WRLvc9Ldr~md`S|1$GbOyT?kJ>D7P|+I<+6)cWhc?MLSgUa&wk!!F$`aA+-|!LY}K$y*I#6bNQIH0UMe2B1Ps7T_^uW82rIIM?Zt|?H=Sj#8*6@$8h`T@>go#fgoA4E^BsRid?YQ7T_8goGJPRgyqdW9gqs@5*7)R^xOqMhKHY;6SbWyq?i1m^4jgIOi(I3+F^@5#Nyx5KQ*QhtUbReUvkQa>ib{JikC|Qli3lOXswBHx{S9Tq2J=>n3qjI$9{zl8ke-5iA(3CiAD$;mur?7SRQQJ!GE0UHD2!gm&m<Ol_~F>5mvArv0@9wtIEu?&yO<&m1%j3M_PPNGgb;y0p0?UXf<oW4rV>K>iTLS4@jtGr3Y@J5&!?dC;<;ayepX-x9@7ob6QBZv*5+6!_6r~YlYwU@z}i=crBEE8!b{-+CdM7Z{v}*>%bN)*cSz1&9}Drwc<P8G?EwxrO7izZPq3*y#`UuVt4cE?g`=3UPz#0FYE24b#C&vwk1$u5H`bq9yD!_gP46Sh!`5unpUPjXRK-Jm+zm(l;PH49#`+wFaf_$FoUkQG;9u36!HAG9ic(WjLx!PU}5eq_n-se`J&5|Yz-UdH_F4;F}#7?1L|udR<jdwzO^P%G*)O2bveW=Cr!+q{XtmDl_(+Io!!CeF$|hAX%g^3G(=x^jRjD?JW8QAjQ39Zl@Tj_d)O%CTU)ts5G1SglgneNS~*EZ4FxibnAf(W{UIY=dUA4Bayo9AYA<&asf;$UnKMxcBaS=#k!1=NpJACc`@;%#7iaSsrg4EDiqMR~?McD|c9*}L|1CA50gQ8-r?l=LkE~utVhX_HWRtlK@a6Zpv6g%iCG@9}!>{k_$9F6Sq;)pwguCqSg)8A;?E)y@DvaQ74yEcS-YSKAE6z%vniqsf1R7bA&~x-Y>Oyfvg}vaiOXu43EsqGjN?lR}!yU>C99$UHmn|><knhC3v(?$rfHR$6jTx0;$9{sU)54%@Xy3h3uNH*wGPucCfP1mwuAAUZ7Z|Nqq=KD9vOn8RExc;Z0vse6veaNcJ2loiL_RUW#Mp)PkeV)ZqeWnsF>j{wtuNi_47n&OPm@iPm@T`iHtwIc)K(ZGnhD=}Ov?F37B&xf9=>wt>2ME(xDmdcEw%=r%uDBy71w0KG&xxvl=%QA)6#<Wmctyh^*V%F9r(Ho%ss6Y?D@>_`35UwJVM5aDG+K!2kVkW)sR+t(?0w1gud-9EnJC7GLRZbOkiR~cr~pe2j-sK3_GtOl0(iLHZ?bwsT+3r8inBs7>W_6*xLPw?KFIXa)3DV#NkSyRegK`m0CG_!H!*TJB#M|^q8bH1;NV6b2oiZQtD^HC=!;dX-BotlT;LG!rd)w332AY<POxmZHPl>sm)c3=?9BQ-YCA39&}`2?9HG;vUn+)g#BU+*?Bc%7|X8zH3DHHmTZYhJmC5RDdHA+Q}KA(JZ!}J^G2^0L;%P9g19(l0qW#I#k;G`UPW4v^)g`Ds%%v)F%KBO_<p*F>!d1!4|0WY763eoKv&0&0b79gCS5?GI;0T7k6+G-ocX_ExGh-5bBn?H=99>1WvLGk^&mY2wO}hW`$%R~?CITm)jy8XKTB;pnC`U#A?AX`o+~eiK*cj1`#%CF3_$X*DTofMTGKk+qDwPo{HwsFTK$z=I*uoGei}wFY<Cz4T*gWYN~;z`t~(O!e`=W`o_gvY_D{syVGm|F!9!9N%tIqM=ujobQMRh+kw`XPDCWG;`V$FAJ6U|vMfSeG#7OlR&4q}VRp{HUDr#OFRbhRzmFhq|!;w{(8Q{2f_3zaQ+;^ychjII4Yc<FDyIkXZd#6Z}<XGC>A#{NWL5R`MnYqha`i-w7jSy$B5FK5g0R?uKCjcaF6XWQm<SF+s$uK{)j>2O&4Dm2%1JjG9ZxfLOmgAO>uL!?Tu{vBcCkr*Ol2yEzMD!^@rRnS~zF^v!inJ1{8t-20S}dVovga35oi(SV%y_yv>Iw4-T{)$t9EU&@Wvd$0QQz+Ava1{J2Tn>WMd{v>z{#8sYlm0Lvq5izO-_>_TPdx=UFZK$m1WiA!?4TgYNI5br`#sJ^WcM-E6J>FysY@i&Xy>5z>$7FgcS#ta1p1i&4gP?r1$9F0jkUnOi~$uRAz{Crp~*omITO3ynJNDeE|3DcI)^lS|RnxIX2NB6bNnb4TFeef@+EwNh4M7mM%_*_@qdNi`@VwifkcP@1h_GBd=kUx#Aq9*5+~@Bu#|aV@sR)xrABszQALVp?AQKk@<;8GeJ5};S@-LujcF^mIQLP7*~u4iihc?cmK)ozIv=7<D(k8@b0_&OK6Wlx>}i1j1h}!YRjJGYmC3unL}0YA{j5Z5RD@VjgC%0F%4`BqiaoPJ$=BV7i~B2trgDFl!g+87CUYf1^H@hglM0Vl@4g^0YE}GUc(x>MrIpg8!ZjoH77+wvm>x*lRX{7r@M;L2>&?fhRGkD4f!#se4%FAP0!yEWK1m+Ty{?XZ&UJEyI8uEe+F2FYpR<@@!4`W{ra2Jg`&x-UQ0G?yfp~9S9?+~Vgs2I#yv%lHx`>UI9%&L!Z2hr^YX>`vsQsgj(<L@wFIV-X;R75Ua>aT9cL)kPTW`R9;yyUQ1dvnhgO(P%&I?NRuq$cOF>#Y%o??+cz|+5J$4ZRbJ&v>pW)(har2_qzih@Dr-v+eY{{dQ%33N%*Fuc7rdz#OjAH($ZA0h{o4IM$L>1eI^8VbxYN0+-frR&Edb=fR;A}vRv-yi2<?Z~@zBb_GprDQXu`qnEpO8Jee|a97WyYy>92SLv$$IiLhTu_=ZkQp~Z05YlAq?z5web_P1aew5ixcB+mOi09wI#BnP~p_jlVExxK&o-`VhGXy{Hqyc@*DBnnJB2X74y)A%md&^%~R?fcBU1NAzX(KR<#(gbsi4mnVCh><z5^#>2pX=6{#~g1OrTJcmlgYE(65^b3!334*Xxd&jf^BMUQ8>fjq`{VzTS{0k^q_XIF>CX?JD9e<_F8&86y@+bWqIb(kTK6A?UZD}8p2;sQJcV*j$oLDdNC<G-dqll1*m6rw6~6S|_J^wREeElW1ol;!5d7Gk}oG&}3SyT3`AI2M|i-pk!=Sj?vcSoB2!D?0f6XSAJEq}nD@&@s=6&*l<&6QaU#;118PrGT-cCyj57i<@-PP);@<3~KhG(tus13H!{-#Li(%zMY$FGzqFrbS@#4AR81{(WF-F`|KN=k3D#rj%E#WoD1Q$STgvPjzr9NUBH$zpUm6!)lj}xVw*cU)NW^ZAqKww;4+>d7A{6hO}FpOAh7oegcdJIRd+$SaFBv)=kQbA`?B~HJ(GLfc|5<WOe#t!(*97(Py{xC3Nz7fBXL1|2GFpOh(OnX832?p-kepGsh<~2H|z5&@c8b5BW3sW!@@@q-$Duvs$=-G(ekCnjJjlTsF>mp+NpLuDj>&+f0fByM;RF*{OQ7ibMHm@3Q(5ZU)B5<zI_m!oT$eR71wbV)(B+$bWIAy@w_B2jsqBaVtP}Ubfxe_zfBd;;}9q@$+=va@meB-NMU0U`-u2O)<TfPOj%>mXvKQ>^a1pH%69oQEQV@8J+N7{Dp3@@%1TK@dFe%7u~4CaEm%a#LzW8gJ^0)WbM=FtZHw`#?eJ%2EjOJdu8FCfHBL4c3Y{6_N}BCPwwwHL0?4PiN;?&uQeO$DT=f5x<YC63Zo9@`J8o0gg!?=`@5+b;($B>ysHNiIsKp9H^6f`%*2G?%O32E~8R@>2wuQ|hKD=&p&-@^hSFbTtKlte0RbCDsEj9^^s?G%J7s&FZw3n$fS-7ZwRv%%vf<hqV6L5>MyT+yngT?{ot}_amtgl?@s1&*LPY{^FVEV=j%%p8?h@Ffrndv?D)r^_M2sxkV#p$TrWEY<gL8HtJ1hup;;JP-k&Oe2Zrj5sW!*TXP-~Si3qTS+0$p^S4!+ytCW|3Oq!pO;RTKB)>s&{<@T&OEhjd7B837~9N!SZiOx3ICU!ABK<^W$xcwO-u5*%T}SAOxXFB{R^j5G(A>N<CK4Q`{Qsl+F;}e37k1epHg19p#e&FVMgKA7ec})&VWV13W4?fHy6^@PlF}@vXOYhdb98aDrSXJLM0Gmzz>iX0IQiG?2pdmX#=PS<yvBPlf0}`Ih0Rn$kBDkUZP1iB41`Qe-N|m8H&7s)qieBdR>;Ukxtc$2#}l>e)~MVyH{t&y?%S6S+aQ{G#OT%z=)6#A?L*?eiUAJWFq>(c67hwW*&86gxu`k&u4Qs}1}2xRLeh>%L(SO%<QY*rxR9Rmud&63a+Y&wUEXZ4yKpf8aI|rnsLfbU{q3N}2-jf5+JP2qLS+ssUWoen(kWUzXpYTkh-7aMqb|IEG6$aPZkp%Td#Cm^y$W<Ky&J%`9>+uP3$RGs`+9Z=*9pYcVNy;W)5z0B{c#vpU4AB+!xk$Tm#G+}n<vw=dZWjiLl`Co#!ZHz3nvva>zb8kv;_V~4T-orc6P3ivO5FK%;gGqiFQQv&V4dhjLFnS6RaHadtZ4-TF7{WEC7ppF;-n0ceoNNBfqZv{HOqS?b)T2#6;xWQ#VLy=W*SpY0xLZw3;Kd=~NgK4EDuo2MH{pGWl6Ob<Ivk{)(T?2H3A(74<Q+*7Cg1W;*Ec;YG^LrBn$(9Z%n85CmK5D4Yqs2uTq;aWZ6{wc$++K@*laQ{c>J|I&D(wAtvnoc`TY2*FW4IsYoO`0sB7sQYR6%1oR4eNtKUIhUT_C`<Q=tf$UwB1GmX<pjB4;!Yiyk{t@`N7O-OBGTeMo#G9xmPdrLv;d9UAZD>HS9PVX8qE8dL+ihIM9?Tw$3wvQzdx)EqjVlff+PB62RhlR>bg5hBI{QMfK0xpUOQ@+dwiA_N&2v0tnLVoC5{Km$M!ISe|?$^3!|ziYHaxI&0C`X;zO53}$oVjv(SPZS2UUduE9{d`2pCUWS#KHHl;R`J<If>sfy*%y6~S;~SUcVJr93`J||>%(rzq|UCuIe5(+gwp9}Bn40Df+IYEw~F(mwpMTdS3m0PJ)A0<@AM^(sCOmn!4gc9&#5z4<MRA{R~*y8afz+S1)F!x5~V><0;yB%j+1zP>J3$NvHMCkOBSHxXEIs7(RfN5&h*@?Ym3^@D2IF75D&#J0gdz*mEuV)$^=VDT2fic&qCCSJH<#jRO4o=u3t^%dk^!nw%KTKX|m`j%<hr#xK?O1EH$SPQ|GE`0t{|l@wEXNKn|~^^@D7~pF(oIjfw*Cggg+6V{cKWjqQB#8X^?^Q5t+~`nn#vPxEpyw|cq`b+>(?s4!o-C67<(81^OlYgHp2hJs<@&4nqNzi{_WC7D${EM$+{&|6*{Ir%xY9P({h){XnS>N1OO!2(3A)0b^(wUU&OJ=A7iM;&fclhxYpimlc9B_#Aq45kuUuGq%70kjZ-EBMpda~=kJwAslMl>p7iC>>^6a$m&IaH%ZQsXTj0fYVMZ%ZQsUmV0906WM5WsWNVz5hp45YEnauyd3Ff1YK@9lEESRW@0mh)vA2pXJSyY7@m~J(RHMd<5P*z8Fx*V*8OKRj~(2gQbII1G(_~q_FA<+xirurs{Su}CFdO4^Vxc4OE^x>3r{nN{Ku^J7K$I$(ZT_D8NUbe4OocJzGPIg+D>5wM`YD_SXWdtJ&`Hyeap|CgZ}=dd^640d&<O+_@RaC+Ryj;x`&DmZ3eH;$fcMc(D>lp1RvQ8v4}05f)xNF_f>JUW&(2**(kW!vWGxI|Mk-w6i|0tcZ3ekyd=VgP$p{<Hr9bA_297KL#w&$=mxwCkZ1}J#B*S0L^;hDY7_47ULZQ!X>B@ky_@nMOz8-A5_T$`(ckGtcdwm%QiKLe%~yfitM~JQ>6g56N04gM@uT;p1pyrx-qgvpXr2b76ynI{?RVr6(foRScxlrAu7?$W&${eO-o$u;(CMu<ZX*ShG4B|}&M4lx)nzaM?%)6n5Zck&BincMm7i2K72typgC*@UCLx^Kbu4pWG4=!G9NhN`9o5n3f8%b1Q0vcE8%|h14FHg|?kX5MBsa9!+!!6yWr7;?XowRcI(FN(5m)uxaOX9!HE{fwVYgjXjvIqFGJyPOevofez(0t@Xp(PZcuCV(I_A@yU43qEkW;cwEpRKI7A|1HWqH-Kaa3d8{nO`xk!uOrH!?`u+$jV_<q@KpqE+NertS8k8DE@^9*1plBRR(Eaxw;O{{~T%`;SdRw5`tSO7;T0oA&P7WkI16`F2Hv0xAK1_+Q%2%QQIg@I^(sK@LR+G*?%!AmE8F+``z-T<~;B0PbaPhWIR9DB+Ya$ftbqctQRXISMpM!4VXB<dE@`RR$Db{)!`kZD)GgQ~}qxw#$sQDD49s;q=@ca_PS50@~H0zVV$NO%ps25y_?VPmm^|Q3)TbpYsXE8XR>=vBU1i^QmT+&3PE$k0r74jlhPO*q<l{o@IS17(wjTa{Uox_55-B8))8{)b+e#m+L0-_bCjb0xaJy@qA)#>{MQATyeX0@JHvQUq9F_KNUisa)w8E;7f+V7wb`4bnrkJNgG*<)TH!O2uQ4`U0@U*sFAO+#Peqy_NHh~PryN|QZlQ)rNAaz`{B{p%8dmB6;Z2#E)5B{IgN&Ci^&xb<U=(OQyOl>FLSqzm8goJ&Dvs=QAE;*dKG5p^^IeF4L3oZ0$dk|4zm5Ss=l(y=_31LotYh2w9rrb`CQu1Uf9Pc;JTQKb3N4>G5Hcfms>;iLC>tn$X*|qU9_ynbzn>6KFpuV#V=U(aLQ;MK3z5*oSt{b7~L6pOntrO{T&l>$)u&(v$QInNbrMc_@41lK$$foJCqNQ&#R0-z=X$)5d24%cKyPKo+N+13GqT5$0Op|hu&w)Gkx!IqT`M+IGHSLOiM8~YjybCzNg^8Mu8dV_Y7*W_%Iy|7jo}{&tK4|Ql|WLs@*x(?k2$VY;`US70YHl=77RS5;>1y&^{SCs*Z)qp~%w>_MwUd?{W6cVe}cV=CzWLxPHm9E1AvImWN}_?Nxv>69rfe4RsP8!dDL317>k|kv%IcO#S3;c&KMJGAQcg_A?#L4W;#%=ckwUO|7u;e760x%@rPUqA$#LDBGB7!#sjL+>({I(&3-1>!ykNF9JuOSWTq~8p$9THOGq%)^~}UGO<#{s8XHbEm@l40e2<;WIdTueMvdnVDPwRGa%M&&=hT}#Mlt)6jH|7q~X*9+B3R~S!uY!mdH|HJ7h!}R7m&7BxnihJ}(==DnGZ&Se=brygrVWVSDL|5(OWGkqM`*W5|rZ(8ir;bq>`kh8g=`l4kVmP=AUi(2hRmk}(E{3zm1t63_#03xV3gw$joIlUeZkSCLq)%f_1)OS!Wij^vKy^|Y+IC6-~6)mj6minHl<A>l6;)N6X9tzG#QZ@Qj1!+uv5(F{9cJSjQ9DF;CCY(YQGfldO(!Ao%r0<ebs0wnE)C(u!=VJ`F*{*!$b44U?!FwB_jdus!MD-MtVg+nd*QxBmWOD=hS50Nsb?E~I&W)L=EY?sgHD2PGNV181u3H(=^3gR%ODeKtgimZ~_&(#t`LrG7GS&X9j@BL_^6zf{-)D@VV&IZPcR4<T?loF5+)g23qlH2E!){x=@4(YBKT-c1HFshdFa3@phQEgB2m16E>=;F3kz6S;@piC!3NFye1biTz9Kh11m^lx|GYA1_p(FY}IhKe}XZEzTTUnFB0C1_W>b4s^Z*;_|ezzFsA=oFTUKa-kgq`IH3HV=EleB^ORg3h-I0;%Fj{W&%tq{SvLoOM$Jz_8qJY~H{Q5&%6wP)IUY7=Yrkn9nWz)@4x+B;s|=Sgd}pyV!9;o0sQgv$Ip#ziJ1tW1U=Q^Yi=b)cl*^!4C_3ZIMqy0xz|$KeTNYNjH%z7?CoU4YuU_XIWg4?jeUS*km3+^e4p}RyKWYeWRmRz#=<|xSM?`g<Tz`TLaNm(sC)XlaZw+ZH#hn+!p{wC}tc6uV~W-Qy8&InwKeK$zhF)`*PwU3<8sS<5xMdqEbr*{P&WnA}*QI&;OFCYNSkc3lgk~74~1tM3AvJ1r!5AcVpqVZglP72US^H!Y<ps$lCw{(as3z!te@w2qVu!%A+saBl~k;-)nHY{5=sl2Q*#{an`C>Io+-J^-&=up1WR73P5Q{#joTto{-2H8A;Knmm8#GRY~8t)&;u{lOhHg3_$oufD#p$QEpU2&y$FU5)!ZJh)U$*DX-K1yTb7qo;iW)N^+JFf#sf<;Jr#r1y(0oPcXf(c=wTY$C2UiU`(4Aa}i``RK&S?Av*B$dBF0dn9dq3u9rcoIb{w^o-6YR?u?-IG3I*Xv<Pi-Ohu`DVrRUSqi|U3yA;f$i@EtLyw+Qbh<_9QJM3Swz$PCRd^z-23hiWnUiH+1XmQ-Rs6|Sg-mu6CVn36XQLi5?iMc`7+uyd$+1`0x@3wVjw(FbCpBHulb>zb>A7>1{HND7?s|xXdIzBp5J;^;pu*){|zfZ(AWeq`RoIcLr!j6&iLcKSKo%vUd$a1V6;_ZLx8~UC1<hbq6mS4(g(o3HSJ?*i4ZNM-oup*#P1DD7<`^7-?*!{C@8UHgPj(phc>(JP2R2W5EcTKtU_Ga(RKa_CEW6d>WcM}MgER81c<Hpu?yTr#6MDL;hGkC<A_(GolfK6A{$XpAt0f$xXaZP!vh$I&BP{H~{FaKE4DiXsy>Qv%!{*4uYN{PF_uF2HsKtqcy(ZcseW<Xg7m_xiH$lU`59Kam!6*LzShVZ2O8?J!a-o>~f4z`YSXvcFFN6<{-bdT0&LoL5%-1?vZ00000{LfP8g|GDS00DuJ0gTNFmY}4NvBYQl0ssI200dcD")))
def run():
 P=SAVED1
 for e in (0,1,3,7):
  ref=P[str(e)];tt=orbits(e);Q=inv(gram(e));n=[0,0,0]
  for sx,val in ref.items():
   k=int(sx);z=tt[k]
   if val=='gram':
    v=vector(z);assert dot(v,mv(Q,v))+F(14,9)*sum(s%3!=0 for s in z[3])>22;n[0]+=1
   else:n[2]+=cert1(e,k,z,val);n[1]+=1
  print('mask/orbits,Gram,integer prices,total columns,unclosed:',e,len(tt),*n,len(tt)-len(ref),flush=True)
 print('Verified 116 of 176 single outside all-large occupancy orbits are impossible; not a count of graphs.')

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

def check2():
 P=SAVED2
 for e in (0,1,3,7):
  T=orbits(e);prices=P[str(e)]
  for ch,pr in prices.items():
   k=int(ch);print('strict refined physical partition',e,k,*row2(e,k,T[k],pr),flush=True)
 print('Verified thirteen additional all-large fifth-host signature orbits excluded.')

def consequences():
 p1=SAVED1
 p2=SAVED2
 for e in (0,1,3,7):
  tt=orbits(e);keys=lambda w:set(map(int,w[str(e)]))
  ix=keys(p1)|keys(p2);assert len(ix)==len(keys(p1))+len(keys(p2))
  ok=[z for i,z in enumerate(tt)if i not in ix]
  assert len(ok)=={0:8,1:17,3:15,7:7}[e]
  assert all(1<=min(z[3])and max(z[3])<=2 and 1<=min(z[5])and max(z[5])<=3 and z[4]and 1<=z[6]<=4 for z in ok)
  print('remaining named orbits',e,len(ok))
if __name__=='__main__':run();check2();consequences()

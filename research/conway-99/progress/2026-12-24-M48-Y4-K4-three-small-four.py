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
 return sorted({min(transform(z,pm)for pm in perms)for z in named()if 4-z[1].bit_count()==3})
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

import lzma
I,Q,R=json.loads(lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa761SMbT8$j;DM(P^IZTfp1?x^dKh1TY%`XEw{aHr>YY1`-n`|kLbmX~xF7o3An0joRPCW9>8;t`I-P-0Vmtv@%kxnOI8NtD_&;;!l^<elWrew0G(W!RYo>mn>TM;om@!q{4sK<8gGnXZK}1u?mjJ}mYX<SfP4Wzh7bVGve?bJLehRM2G-7x0He%$_zX1F+9_$e<<?U+3ZOU)W^bOz+Pt<T&Qj@-;5zRdVmSHv$a5yHZ))s+2MLWee2i}a#-1Y~kFc=J4ig<UguC!3_2N4vu61DTZ8Z)5&?>2ujXv`rW>F3eJU-#g`<49eJ?n#SSh1hsp@ur2fZ%l^NL@>zpANkJ#NHvJ&nox<)0=r567xo%TCF0ZSg{-}Q4e>C9YPp*p8<Eezahu!->Jx8i<{t#u`09BADZcaP_d&2k{-vZkWoZmHoN`oaQ;3g|`yZ$}Zn_2xNyyGX4;v8!Z^iQsPO5yIGZgiWNW(z00eWfv<A(>=rWPDZ5ZFk$wW2JTRkXJmo)68f)pZj@1X%GT6w0}tf(-s53k_#>D1a4MwCNsyQZ>*Y-)mE>?cy>zoQbS5PNcmW#|$<@>U^(fq=jz0UN*>N#Ula0;Z+A6MK0oOUq$aLzmTq}t)UO%To~zgrQq?w_3Li#6xsF5h<o>3w1CgA=e1j6!9&tDP(W5?vcVjAY5_ka4rO`e<R?@wXg!MN{jz1^DUKx=lbGbFk6?!U1V#QR#lo1o?*)oUXMYAQa(TI@lZ*l8iO6MNhalSojCpDmF@1-Eq~55nJSh8~g59bM^fQwL*FcmLQ2aK-Ll^k}Z5p1Oh9C9TDQ2W)X=Lr2``f7;5gc&ixOgNDhX~_*2K&X{IS<@D`>%|=;HdNCrA&Hx`xhcBhyiaCv$5X@`*-%3uOCUryhSSPuRQ;Tj$vqXFKe_0pNuCB?teZ&Hq6R{-S4?Jkx;=1GTapOuC+7Gzwsal4$lw331L0x(-@SU?JYR~EgA;FzJyrngd2lYdM!~w#Dcz>=c6UZM}=UhtvK`Zx+P0c*uSmSNG%V2r3UR-e+RvhfF@N-vUZ5YbXb~G8J|cc<d$1Af7}AcFi935GJ`}=#drXg3#DoHjE!fD3#rNAny%{>y?CwBg?V;gp%+%wFdyvVZ%a%?MtB5!ixZE#?*1HLGRoo4jCo}#e;6Cmy%Qo7F%v;WGOcr{NtKSRW82fZ!t6hWO6vvE9C{I(b8qs0yFqT_>p0Oed*WuqK1-Bw9x7U}`AFR`!ILC=b{#?7jds><Py(YEoLQ&QfctMHc=Ff9%5_-R@WU(!Z2Cj&Tqfg;@h+FqwWZ`QVKyAh=wb_<!`oFVL10IL(s%pYZ8a@BqZrj&d5YIJ5Ymu<a8md^lgma`a^Tn59s0|G_}5#C)~(a;<$*89Uy+~&l?`EIK=%sFy2yu`99n}Qi_jFiXS>L`Tb;*t>rg`?yr&mArzqTk2&GGFWA_djIZG<Fr!YqQ`630nxcvjRL8ajDTyo?S!w;q!ssQg)6egQS-RcLVW)v^-27G&R;sRF3o<B-38~v7=5!T*Cw;yMsS&Vl31Rus1(5O!@cmIJV-xk03!~^_U%$(VZ#!~^k&$ITpdfTgi6=FMMY~I9XK==>N3DDFIYWcdno5@&}Fpb#oW*`Ryv&)cyxLbFP9Ze-U?=t^|Ziuj`V0@=vhxd%0>YX=B?#+S{f+%0z5;6o<gT_SyNUmR=SAuaXmwLdq;j$gfhF!tyAi}Mu(OiVxFkME2YQ&KJYF2Hz<lUZJzQy=HVKy7|_z9K!m#i}22<8nML@*zsLya8(`NPxF5X%AYl&K?PqpWMOFg0vZe|K;jRNiy{n$xBjN7-CbAVC%mf+U|n0w<5;H060!+}vmsc(w&Ux^I-iZ1=fqJ~-z>?p-~($UzsV8U#z@5CSL_*y3j7>uci1gZ>m2zmg|llPYjlF~OxgIS*|AA&1w>LWSOipz^w!>09g+<`+>e3r*((`pJ8xC&&A!LXGK08x>j~Wis)U#wVt)Sm0C(6ybeGL;(ZzrJyZvrsZuHzeO{Hi(Oj#VDbTibU*Zmg=Q7*fl|z3Je-DbGuk2f9$T%yfYTxwUbNME1D|;90ej00XrR4zpZY29)i7C6kWdsz*0lx`1A>#OCP;%3OcImsqNA|C5d_W}3C9rj!#X6={B#Q5bq>Gl@=l`a19+|6Hp@EKSH*PnWl7GY&x?{B)$qsk=Nz-3IS02ozyhMvviI}x<Zj)gBGTb}*s|amVB-cQM^P7xn4R#mz)(Uf2tdspxRq9$_Sxv2S|ehj*jFvbytyG;?{8~g$;OKRe5VuQN2V7^FLDCK*y^#?Ve|MmR}8=Om(^p?gO)Z9Uu^?q{dk8LK}t5Yxiu3bWi-c;K>d*Lf8#IUUeTP6L4o4pdMFwK($-z}nRwDf_gAdT!{me2gMlCg4o~)u$WsO8cnBzId#~Ugul&q$bYk?(l}1Y*x#H}9`ZS0=k1kR7sjAuYrsoc9Er2)1f_m~!(g#ZdLG>UCeHzoNj<1|>Jkc&d7(9s6?O{XT?a%S%GV841@xCrx)yd$4oTlYD&2~wj0d|;QNki%4H)_l=`B|`~L@N|Dl~h5<!+jfQmqcB|;U+(l1)PbJv_5;rrv=B%C9?i0YGS3#4u&gOc29)OuY~%P{?x78+q%2Vntz2IID&)XCxh;HC4?{+)?9{7=)nM(iV*?eP!t+Wj)B+13cuQQG>DLfY>H!3pO!vs91R~K7XdG#IP2&?d3oVr&X`0%TwcrwBG958xXC0V(=t+mA3?eQ+!&T1K&!h0F<T+qQqGv^nZBVQw`&qpHfqL8z7nLe4e|ORk<-z>q^0j^z>$o5+lXhbV#xv=vGVbEWoA#tn+d9u#k<ZNl{ll-HURqMIrxw^K~XN^lMJY)!{RwR8o<=&M~Tf7!7K+c(&ipw<ogYtDi8i7ZAv7ychzdcRtjk5iAhLk;fYtK#ky;EoIB1x7lDFiyN(=ktyr>g<4=x&#B)jm!8_%bNQoM@9^u+m&w&>9K<B31V6<(IH8+~uL4}Pw^VpVIvow}#Dj5k7i>2*NTQnEqWP8M;7k4`crLfr!iQj7v>8tzVSHfAFD5oi-Z!*DUwMJfcz1nlqR5`TURFjw2DC_botIJ_l_JGxpNTPBFMZ7u35meQu1wV(2Ukx^Hn81o1jI4X|+SPZOlY;I}qI3Njt~O}qCnXf_Oa#Q?{ARHb_d!Y4U~wCZ)TLi2{iE72VA;oi@3~%vaQfj>l3t%|_6ziGZtPbRxR%|#F^&j5y5d9v<VlmTsul5C;|(QNR+UjXV)`uz3%ca9r;^oTzHsVw5w%%n>`hghLXL5An4Mvf9a-~5K79-rzZI=42(&NadK_CnF{%kNHtWE$=%;e5uT5H*+pG_7rB;|9_JoK5SR-`69(aR9CHFG!#>5?s8nJz)To<Y4J<!D{tv#ES_2ryy2mxd@4bVouTxsL;09ZYt5J>?JQ)fdH+@BY2U!14;fmS0LL-M<Q`xRp(BbyB&|LHk{b9&|)`&M+>K-d_^{J<0`Iw5%wq6BbE0aw&Xg_Et7l0qU|Qie&C^LFsuygVAl7U5+Sm=`zIc^+Oa7LbWSRb$FnFBz;nY-EL@_<Wvs(33t&;m=-a1XJ24G(>I$5A(w`sF*p`6!&57@cYG+E%WA_*(r3<VVg7tvGWuR>*Vbt{?(P$`t9B>rFR9arftLghD<K73b$O(tUX@h+c9wwDk+m3^kJvmIY>NMBg1s_&+7R>$!rF#0?eJq53)F|Gt#zpD9W_GNTK|Uyxvm6blbbsZxg0Zz{5STB`WdZI^0_NczMSLXTD}ew8oC1Vr8lv_O|{lTA8ASa)5yr<^%2%&GQ`D$=I>8B1k`%wELrX(G$^vlaGm!hxX6j&F^#?SXz2WftVJLniKdsv1VlI<o{{EnhHN{h`@ObfPod!nK?SDw;QsR4_o)DbwB!>B`L2p`mrkF?LWchZ*h6O0BwOaF71Be<j3QJ-VYb*qLVEC=MxvJZJ0KyE0JmVE_|tfzc#_*_wS!Xrmt~Sk8oW*@ncMY?qkSo@#<a_0`*{zdw4j1>Q)ZD$J$7xI6T<b#nyTu4mVAmCe|Jwj7l6dl0Bf|E@Ug7ZS6n&0C`*K-0!!SD0%I9vPxF4s-1;<aJarJI<1}llL_c}H|Ei@&=kw4*>V5)3-b7E9%ga;Ss*LNqbMVbk+YNA1<<}!@LcIwX{E_^iYEtlz`mWlCkH;Iw3DeV;quK|=*$^C%I_SeZzKYcd8NqoI_gjW62p1GT>&Jg@@hiP{;9}_8SDjJ2(P=5!64rGIJ!Y_`i*E>2SIu}Ey)Ih7eZckGqKGyQ39wi={$T`j=iH3F*hXj_|crWHtGy}cgy%bpPGKusQLO{pTjRW)~-wZ=)84&YsF+OcdJFt=*j4E#j>N4a5e6)lvCHDbAq*APC~VFG!;`pi}x8K>(%#zk&U{Sq|}5)7&K4DEYH+I*LdeKg4ZztC^FDL3CLAZsod%@7+j&+*|a_WW`0qAitpe&ZeR0z<84O|0}g*JiY55+pTwtWDeK|6bdXo4{8Zfek!1%|VLy?{WD||^d8pe4mpxJM{U{~@Y!F)YN*0r~3|Cc=5}@qN86~zH3)~-UOGRy~{4!TdQ42^maxqTnx=GEDt=HR5TNbfZN_-C9$Igv~5%t_YAmCv8TvXnBCUYETSpq1%?`?yf$wVcVkq42-&hbpprIn-s5Md<n@nomz4cG*dy;Vtw!~i|H!&ZgBq5hp8f0{NS?P}moQN0$>QZ0Jy8J^ab5@9ZWSGG7RcNds(jo*0h=RBD2n}0rK4Q}D1M|#S{rFOZMoTd*c`~OSP?x!JaYp_57=#Vc!#Skffph2kW=}G|J!q0nBoX3=plf4XGXZBuD2?d3#_T}7URb^aPEI)y`XLgs69ZCi0@BXcEYSA8_8E+ljNs*BKOswrG<ss-WWHNCmThmgMpHF&Pz3-Gm?QUD3Mw_DoVZJxxH4v#FbhQw>qu+nls%N?kJl||u+>LyhZ9Z%F7C(Hc$|J!)V>QyBI7r!4Hc@j$HsPhd9R4D&?WN_+SO8n8zT6259YHQ)`3imSR|(a0I6HRv^@j5hpM#0I4Pd%;U6X-j9Dftf{fC%8O=eUH&nL%M32+v(9>C@PR%eY^uhT}is<vgYs`aRnu(5S>b>DE_k7DsO>`So+ZGNImD@C~n8FTk><(<~cKJ%F#i0+(_YALO0Vb2?LL7mvD|LzUz)O5I=>{n`q(EtDdATcx7O#eBz00EC6sDlCkWvl44vBYQl0ssI200dcD")))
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
def roundtest(e,z,k,w):
 _,_,h,_,_,_,_,_,_=constructs(e,z);p,S,Q,X,Z,O=z[2:];H=h+list(X)+[Z,O];n=[1]*19+[9]*4+[20,24];K=bins(e);W=[r[6:]for r in gram(e)[6:]]
 val=22*k*k-2*k*dot(w,[7*x-4 for x in h])+dot(w,mv(W,w))
 for j,size in enumerate(n):
  mass=k*H[j]-sum(K[i][j]*w[i]for i in range(19));a,b=divmod(mass,size);val-=size*a*a+b*(2*a+1)
 return val
def run3():
 for e in (0,1,3,7):
  T=orbits(e);cases=[[],[],[],[]];seen=0
  for j,z in enumerate(T):
   s=str(e)+','+str(j);assert (s in I)+(s in Q)+(s in R)<=1
   if s in I:
    k,w,v=I[s];assert len(w)==19 and roundtest(e,z,k,w)==v<0;cases[0].append(j)
   elif s in Q:
    n=cert1(e,j,z,Q[s]);cases[1].append((j,n));seen+=n
   elif s in R:
    n,v=row2(e,j,z,R[s]);cases[2].append((j,n,v));seen+=n
   else:
    _,mask,p,S,Qm,X,E,O=z;ii=next(i for i in range(4)if occ(mask,i));assert sum(S)==max(S)==1 and S[ii]==0 and p==0 and O==5
    jj=S.index(1);br=int(Qm!=0);assert Qm==(1<<pairs.index(tuple(sorted((ii,jj)))) if br else 0)
    assert X==tuple(7-br if l==ii else 1-br if l==jj else 0 for l in range(4)) and E==8+br
    cases[3].append(j)
  assert cases[3]=={0:[],1:[11,12,13],3:[11,12,13],7:[6,7]}[e]
  print('edge mask',e,'native profiles',len(T),'integer/first/split/unexcluded',list(map(len,cases)),'columns',seen,flush=True)
  print('strict split margins',cases[2],flush=True)
 for b,r in product(range(3),range(4)):
  assert 366-2*b-2*r>=356>354
 print('At most one three-small host per large old label; none for e=0. All-large lower bounds 9 and 13.')
if __name__=='__main__':run3()

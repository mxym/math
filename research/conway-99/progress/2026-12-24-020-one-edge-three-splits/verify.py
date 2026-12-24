
from itertools import combinations as C,permutations as P,product
from collections import Counter
from functools import cache,lru_cache
m0=[53,77,83,106,154,166,169,212];X=[[m0[i]>>j&1 for j in range(8)]for i in range(8)]
def opt(x):
 out=set();hits=0
 for A in P(range(8),3):
  # p full, q full, opposite missing diagonal in 1,2.
  for B in P(range(8),3):
   if not all(x[i][j]==int(k!=l or k==0)for k,i in enumerate(A)for l,j in enumerate(B)):continue
   hits+=1;rest=list(set(range(8))-set(B));R=list(set(range(8))-set(A));best=None
   for bb in P(rest):
    L=tuple(sum(x[r][j]<<k for k,j in enumerate(B+bb))for r in A+tuple(R))
    V=L[:3]+tuple(sorted(L[3:]))
    if best is None or V<best:best=V
   out.add(best)
 return hits,out
c1,a=opt(X);c2,b=opt(list(zip(*X)));mats=sorted(a|b);print('full 7edge J',c1,c2,len(a),len(b),len(mats),mats,flush=True)
def ids(z):
 while z:
  t=z&-z;yield t.bit_length()-1;z-=t
mask=lambda xx:sum(1<<z for z in xx)
# 0:3 positives common,3:6 negatives common,6:11 f+,11:16 f-,16:21 h+,21:26 h-.
def embed(x,i):
 L=tuple(range(3))+tuple(range(6+10*i,11+10*i));M=tuple(range(3,6))+tuple(range(11+10*i,16+10*i));ad=[0]*26
 for k,r in enumerate(L):
  ad[r]|=mask(M[t]for t in ids(x[k]))
  for t in ids(x[k]):ad[M[t]]|=1<<r
 return ad
@cache
def boards(rr,cc):
 out=[]
 def f(i,C0,rows):
  if i==5:
   if max(C0)==0:out.append(tuple(rows))
   return
  for ys in C([j for j,v in enumerate(C0)if v],rr[i]):
   t=list(C0)
   for j in ys:t[j]-=1
   f(i+1,t,rows+[tuple(ys)])
 f(0,list(cc),[]);return tuple(out)
def build(l,r):
 e=[x|y for x,y in zip(embed(l,0),embed(r,1))]
 def exc(ad):return any((ad[i]&ad[j]).bit_count()>2-(ad[i]>>j&1)for i in range(26)for j in range(i))
 if exc(e):return
 J=63
 k=tuple((e[i]&J).bit_count() for i in range(26))
 if max(k[6:])>2:return
 for t in (1,):
  pp=[(-1,-1,-1,-1)]if not t else product(range(5),repeat=4)
  for x,y,u,v in pp:
   # F+ x -- H- y and F- u -- H+ v are the only own edges of D.
   a0=e.copy()
   if t:
    for i,j in [(6+x,21+y),(11+u,16+v)]:
     a0[i]|=1<<j;a0[j]|=1<<i
   dp=(k[6:11],k[11:16],k[16:21],k[21:26]);req=[tuple(w+int(t and i==end)for i,w in enumerate(lst))for end,lst in zip((x,u,v,y),dp)]
   if any(max(z)>2 for z in req)or exc(a0):continue
   def half(i,rows):
    A=(6,11)[i];B=(16,21)[i];a=[0]*26
    for j,yy in enumerate(rows):
     for u0 in yy:a[A+j]|=1<<(B+u0);a[B+u0]|=1<<(A+j)
    return a
   good=[]
   for i in (0,1):
    gg=[]
    for rows in boards(req[i],req[i+2]):
     a=half(i,rows);z=[v|w for v,w in zip(a0,a)]
     if not exc(z):gg.append(a)
    good.append(gg)
   for a,b in product(*good):
    E=tuple(x|y|z for x,y,z in zip(a0,a,b))
    if not exc(E):yield t,E
tot=Counter();out=[]
for i,l in enumerate(mats):
 for j,r in enumerate(mats[i:],i):
  dat=list(build(l,r));ct=Counter(t for t,E in dat)
  print('j7',i,j,ct,flush=True);tot.update(ct)
  out.extend((i,j,t,E)for t,E in dat)
print('TOTAL mother26',tot,len(out),flush=True)

n=26;nf=99-n
signs=[mask(range(3))|mask(range(6,11)),mask(range(3,6))|mask(range(11,16)),mask(range(3))|mask(range(16,21)),mask(range(3,6))|mask(range(21,26))]
def subsets(n,i):
 return [mask(q)for q in C(range(n),i)]
def basic():
 R=[]
 for a,b in product(range(3),repeat=2):
  for c,d in product(range(max(a,b),3),repeat=2):
   for buf in product(subsets(3,a),subsets(3,b),subsets(5,c-a),subsets(5,c-b),subsets(5,d-a),subsets(5,d-b)):
    j=buf[2].bit_count()+buf[5].bit_count()
    assert j==buf[3].bit_count()+buf[4].bit_count()
    if j>4:continue
    R.append(sum(q<<sh for q,sh in zip(buf,[0,3,6,11,16,21])))
 return tuple(R)

import json,zlib,base64
AB=basic();ps=[(i,j)for j in range(n)for i in range(j+1)];rm=[1<<i|1<<j for i,j in ps]
assert len(AB)==41169 and c1==c2 and len(mats)==16 and len(out)==48
prices=json.loads(zlib.decompress(base64.b85decode('c-oy>Tax594!p~JPe+j8+gEY;BpbfFg+wN#s_q`o`b#K^;sZn?0kHo3-;ZiP{-{5HwEg3ckLx*BJXc5aI`MP!Sy!X5+0jn)Y#8Y8pE;sN`tB3&s#(98?Hn{$+c8C9_s3jEgP*~{OO?<hbO|w@jp7aXe#Q*7aO5&H#fmwts;{ldaTeEM+azd;tv*Muu!+Z9jW0Tvx9W=yaw&Cb*WWKmW91m3dZ}~Zai3ibSYy@xJ*GO>BKaJA`WM!&uAPDv3hkPymh0)Ow|NQpriBG{yY|&NNOx7Vt4m)JHv9H#0&j?exEe-}VW+QTawFGo*p8jp5*FZ_YTj^--u-!vd3_KEaJ`3-dB?5EPT?5GwbZU9;%p#X!`JKUFdi4C1pnIS@#90^TCQ<?nCceRAaK>SRtd(rYHiYC9eim$G*oR;Mb(b_H=RX=Mnn6)*XucSK6UI+TpfpNm?ip5UjiD84V_)*HHtxS1N2ub=W_jGs<qU#3sq2e%{FNt7{+E?tJuuR%|KQDrIj=+pwasU9On=o(H6E|T!OK<u;WM!Cg&|CgEFHgt!a(s)&>LZN4-W)J}QTR0@2OA65hemFxYHib2ii3=SoRXu$4P;<8<BIqWPFxC;A)?wR6Hv8?iJ@J0+#;c3Mh3PRZOThwIBV>=xKunGU(KV$%%{&C%$J1PI*#1E)<wkJUD}!)TGJnsnSuTW>}fH%I!%gw%O*4W=1wQy(;GsP&qXrF1Q0_y>Mar@L^CvBG=FcaJWCF0avxHW5V3;zF0F?(})h&l}^3K4_9IYzapcP`=~>D))A`A~M*8+<r2pyYJ`@-*)Y9xN<N5#nEQC-nnkSZ1iUI&mXsgc30+aV|-D`-VZV~`lwD9<-enQ<+^LprU5FWS28)JDxU;FTr=21M5{5HNNDg4H*}Nv620##LDOglLHO_y?d@b9=OB#2E40VShzP9?Ht1v1n=o5>hR10F=N}_+E|^!ryb9%&fHvY;a0ZNdBqqxut_5qMx(d_^ZjA6XqSpx8N<7v?p(9TG-l&RzS$o03dAIs*5?YMkJD)M{4U4bVSU*K6{XJYk-_6)yGd9=}8-ThlU@JrbHHCTlA%R)qCyvUW#;0>2G1VD8*a}oN-_8j~*6Gl?cpcG%&kw|1GdP>!x%uS65IQu0j1hxRu}FV+s4&>D)bJ8AK*(KddcbZo9Kg~8fjc4Cgu$NJYZ(wMp|1&cE?ALZ5_;%^kZg&`rU;?lk%7-W8owM98m^9j&H%xT5rP7QIH@LKN!aYWbov2!EZZY32o8eo-FM?6cfLCM?r=7TK3*LeiaTY63rDV?XRP4D428lKgb}(zPx^q(Kp`YcQ$=Ll5i0nyM}`l+f(QrD4{AdcK;@W}0ylx)?k3QMRzi0Hnjie!{X&;pnEsX9)W<H$1fmV<Edt;)ArLDC1Vg%}UX!jPS{zJ`sPqw95z!YJ76_{|80d@zfUVjT6mSdRdq270`$Ol0=ZYtM5QG+*X)Ww1sQ8e9F`9dt0f8UG`yTilMXW}zv?J^SihWoQ*DT_G4}XU;k4f^vd3e++Cp{IkIKDf{(?-DB!=xaaBf>n4?nRh2pqrt+y@&RQ?SN&gjP2vyc;;n?yo%VnX8b?mcmUhCz`hSjLv%PZOPJxjYX+QvAfj&vUSmAoh&m(aCNbBU_+}h#nE;o}fC~|Yt&&yUXu}~TrcPpN2~%B=nhB}a1u1~beG<NG%B_epfh!|y|8CK8K(t`zJEcyf152X|OKl5F>yDz6%Vv_<NH&{<(s<=HKgLQ-%`K*z?~$Lv>W_@8JrV$GXA%ygat#e-<DO^%LpPCQ=%y&VG5K#YKJYf?0C6ia?ujSBC_|pQ-(w%BKJ_i7vMjK^5UsZ_#94k%I>~lPXcEMyzSxn)0(e~csHFMzs1_uz`x~zfpb|hE85(tHknjNQmEl3`>hV3p&+i$&Nyt}X<p;xyvCDa3_>d|Y?!oX3IUdAbCFHAL6T4U|_<J#-N5nNXL^4u!Rlou5JQZZ>jhT7~Ipfhb7>BoH-*g)|zmh;NREjCnG_i|`U92t%QYEdmF+#_fZjfOd`7Y9Pv}w>h{>a$Dzx6@HA#C{*i|q$9W27y9gd2$_bwBlyVh1tHyd$?>gnkGn8kMOu6SHP;!E|{M^9TW$E-wZ0;7S-i+K|bPOq@ri%T4LBNEU+)tS9p3PwDaJtT^+7%mW^2@xN!ok)6O-v<H=|Qf!Y5m=x|nu1_i-oaLtSO>Tdo@<Jf@2bIrHR3549$pYmH3O+1=fVaESU=vbJY4B7i4ob&Cg6`qFqHQqr^_`;yIptybnOxqJxa(bIQ+_Pg{s1DCFt3;N7#JNXEmj%p$$<MUSH25tTL(6T)|F@lUq%K!bexCSy!pcpAz4M|cUkQan&Xws?^+tu*;zl=%@ld~d2TY1btTf6b&0okMuuC{x)zesG3}8XI81{AshcF-lunDHhb*>}nDNGUxRqcVYg>qY0<D2Z9N0><p3mi{nE>mFu$fgZqV^E99$EyGPl0bfOZATm%6Kaws8IjQJpGxTqh83TipIiL&8n%6uvIy&XXzf1%hHx|zY2}J&ID+m0e9D~!@V<t$HZTj?q`4-1$$xlS-BTk`znC?K1kBuau|Ibo;4_XikYiw@!<fHI^6@H@LiG~;SA6Q+HUC%5NV@Ss(7B&`=JnD4#th>F5V+lH^p+n;C3^(e1&C>9uif8sv5)nye63QB?Tz75UgS?30w90L&4JnQ+^P{ubTeW#lz0&j&2Fg%$uFGB>0q>7iP*E#QHsR1xsoVNtNR8DIuw5Y`nxUT>eB2KEE6_C3`xWrqq1C@P3PfMM~c2cu<J<h#&)k!%Tx^`z)-d0Y=)M&Zw)N7wZi(v;^i!WS-ZwBUg-MV`Q>%=&o93@ST1uYW6#?(rO~JrPPJM%*vYLD!MpR@?p$A!r5)*EG>s^U6*xJ1;tGPN&J*MQ_VgTlMlrp(FY}aCHUdbe0ftL{#_iWoA1HGB#n#&SQX#jR>iCQ#BW!{`SBTdRooQJ-#5q#bRxf3M4w^8OU16<wefFi;(2eu61?_TRb#HA#K1BUTnWxfAUctMR}p``x1I#13iw}@!c|8%9^dB#ak61fR<$)+X5qj?6A0SZ<djs@NZZd8`%&>WD*wK~zVGid%v89lox#{;;WF?bZ{2?HXO^w|sjqL1y4|&L8M3+c?((k4Ot4j#|3#)fbldPqvvXDd>FSFAnaDpejP*$Bt0JkFTeDSu=gyyJUT1&aYSo`P%&@oN#>+}Hz^_)sKQ@d^FY427t31i0Yv&7nqE(l-f17+7$>>7v5g*q?|MyY)_qi1Naw&OLX3UW8`=p^2tbZx7JUWc?8`59@0Mf{%3I')))
assert len(prices)==len(out)
gaps=[];ncol=[]
for p,(i,j,t,E)in zip(prices,out):
 ba=[14-E[i].bit_count()if i==j else 2-(E[i]>>j&1)-(E[i]&E[j]).bit_count()for i,j in ps]
 assert min(ba)>=0
 ban=[0]*n
 for h,(i,j)in enumerate(ps):
  if not ba[h]:ban[i]|=1<<j;ban[j]|=1<<i
 Z=AB
 for i in range(n):
  bit=1<<i;en=E[i];bi=ban[i]
  Z=[z for z in Z if (not z&bit or not z&bi)and (z&en).bit_count()<=2-bool(z&bit)]
 assert Z
 pp=[(int(k),int(v))for k,v in p.items()]
 assert all(0<=k<len(ba)for k,v in pp)
 weights=[(rm[k],v)for k,v in pp]
 gap=73*min(sum(v for s,v in weights if z&s==s)for z in Z)-sum(v*ba[k]for k,v in pp)
 assert gap>0
 gaps.append(gap);ncol.append(len(Z))
print('PASS',len(prices),'root-free e=1 seven-edge unions;',len(AB),'coarse exterior words;',min(ncol),max(ncol),'admissible words;',sorted(Counter(gaps).items()))

"""Rank38, B=G016=G026=0: exact replay of the six-column obstruction. No solver/dependencies."""
from itertools import product, combinations, combinations_with_replacement as cr
from functools import lru_cache
from collections import Counter
import base64,json,zlib
DATA="c-qBXXOe`t4!#gSoWohR_Wsv+mL)l1gQ1yyRntQUa8Udt%ka-X|NNue5&u2@G3t>2rXzpWA$?9?TRg<!SJ(b(HT^1e{#Ay2PzukL`J~jKx;RPTNs&*&ew4vqRr)#|40dO^yRHf4yY3b(X>7^%Ein;v{j7X5EOTgXGo9t|5au+&gEe!S(78Ahqw64LXr^MgMU5T7!OH8CJ)Rtgle>PIM%2B!JjwQB9BE=Zn)o?QJhtI`nlQPMRaW#;#2u;7b%az;C#y~dlH3}guQ`lqMyK#V!$PiG&DY|LbZ!{uE|Hk2nM~U(2{g2NsuVltP8*cOp5feii>s3l1)tN@tVl-^gFx4$v!aDJ@~{Tml!Y|fVzUy7qz{i`kg0<tHR&{@Keeyv?C1Sh9Ozv)PGnI%q*mBXqz<$b*szWc8;((6!;!Q&kc|@9vUDi>#t^0QdEAAkF2a2mNpJ!wbK7(hoq5wcqmI=5?XbDguulplx$(P!CpM|vUHSoup{yc?1`<LoEp=kxjY=XQESiMO{G?qfpw=4{P%TiutwRM*0&vw?qz11#ecD$zd?4*q(W7J%{S<$b#$kg&qoT;R8f-kbmQ0Z*mBXV!8<cv}Y*sb)>Rj$Mb?-9&m9lw)`C}SGkfaoWRN6XER+aq|`NKSKgQmrx(FI3qk!{pnnlyALj(l<+bjbf>HV&YLL`IsYCXqvd<E~DPpmoQl=8Y&lZA2YLb&}7#PS^QNOwfN#rkh#k*n(*^Vc3RQwxMy9$we(LU3Y)#^}e?{;;~zTCkJ-f+v+SKpoopFX1@zGM7bz3i2|a?YNn1ndpU`6p~-R4BpkVD_5lWc7n1|6P+X3y_aQv4)V$B#9X?xQ98JJaNqX^^WK@J<wAso4p*+Dwa>ugp$D?z~?LThV(|}G5zjt@!hN|0B=#T8w9}V91wfDR3<(aXHy|D@lV`cA*)dSnFX`&||Q0#H|-u923Zuj-hEUGWe;?T&hKhWp~ieCW0`obSvX+BycHUO%k$5ugK8i1MNS4(tZCu@ND)<W1~*p`;!2~8%(x>d@BwT{JFqnSq8NN!_lt@ZJoMxC+VcU<<yUz%Hg*<SiloT0h^K>k&naoLT#im+6TPdCH7;oNEKW3xL^UOjmpV1$kMLL3B`CAkR<1;QeBDNTwh8$;V*?67Uwg%{k1HDl~DhI8RQn!6kJI9{Ib#kfn`cf;PsQHo>nxA;z6;yXFuyKUS#jB9kho}6xA|0CG-uLCcQ&No4q&iNX0zIyHG@B5HrM7i79$-kms6@~1pcuOPwAs}x3t2y~sf%MnU<>E2JMsI~}jTc1DlBqU5RwPa^lzbHKB0>~|BrAf{ggVd>F@jVTLB_1yOL{1bU&hh4*b1|NQe1#5MrfEBG-8R+E?ZG@+R9C?kkYzpnk!sK2hsLUD_r`l1Rxq;Mfpi92ABA_*;A}@-Onx_(Gyv{Mpn9dvF#qFW)-IaGq-xnz9yQ)2^3?)st)&JD$UT|>7D1uO_O$58r>tk+prR%*Sl?fJze+Mf1H9hHtDk9%AftmDJo?@vfbIP|2V~GYVaTG(tjBCAA_w?y<wB>x`YYH166$ZHuNKy^PfUMe}Sdiw)c_Xe}Mp(qrSrNx-RMMh6jAE+kpJ;Nqpc+qG1<##=p%ho`Th9h_wdae*)|%onqAh?EVYTs#X^6572ni*P3JKBL;}3UIEJ3JGK>|G<2l3TodjA<<z~6gZ&;M*#$!S7Vph_d60Mtf0}sGGhKcFlK8?iP~QOkgu|z3e<xaCxIZ-W6JU!2U>oJyU(5B58j4Y}_Y`8d>@!^Rx%u42Y+stsJ1~0H*KeB624>KBcWGCi_p&fwZVV(DLLy)~RY0r@3S!BawOFjJBj}rcfW?xMwQX}DL=vu5aRqj<9(5^yxE=PQ=^fyEJM0ggQg|Rd@14?hFJtHuI`b;qG|3pcY=CLIQzoVQb9cbB?Ld0C%FEk_Yj(Fa9I9KhYiuW(PVrYoF=|*CwRelKzf}7yJNu*pN04V#Lj{hb&*5Bw^RmQ3U#H;B@vihklvLrf(hRW*guYop4*d#pk;ZpS^VgLKw@mvFiUZ#0!0W09Tk}h=p}d|#c{xD&$E({jdE8ihZdQ^URR}0d<JgE<e1`@W#T1eZzLnEPifAR@04)U$&^Ss{S*nPXv}Q{vJI@&mG=tpGt0WHfP#PUy6iu=?5}~XAqoFApnqjAJaSnhUT%f3yG|5ycx0pJzP+5s_2|*}9$U%{NRm5NE1@hO_>g{CT+&SZCx~ggHJ<ZY*!*F!d$$A>{<4G^(h^aTLX^xIAPbQzF8IO*}r0DnLBdlqPx10DJIZT`$rRR;<C?d#PsVT52+e4NaR8Fdjsk*?h(oo9N)KwG!lS2s$127Y9#}g%dw|b#)22gY14MnaT3rSN;@?oKXBtr_eE7S)PvRxT*6#LK{12h$FE0P@z?FrC*DUqAb#?sKnS*0Ewh0!!U#na<y@lu+lN%1%$&n8jE1f{Jg*xN==pJex&>V8XuHNgl$`X!B3_yO`D(n(Jiw7dtyOjlInX;_7fx)p&^T(S~@p{z!%OLH{34#@-;D5qE*pMnUq>lVe*I20h#K25|hjAI?kr|nX^wkxzJb<mA*L0u`!U}OdGTZO$+RwWsDG%$vkL~7|65}*Vp+eOtUO3v&YjltIaA0{5X$?(^eN+*)0c^ZO>WflShA~ckEmF*HnmVpfChU&hhYP7UNCTKS4rDtmcGBeP6YBt7(VlAuR*IVgk7N&ARBVCCZB!!h3j*WZA41}^^C_~2!)A*di3&T6QGB12f35nA@5k!mx0lhP{ED^}KxTow~C<f_*M;YH#2`CFhaWwHK&3K~OXL+<py#lom)H#Yt3DE04m06Z!u?dG(0WC1POmxUiI<yySg^Vs-M3qg0qdH5<O;A+9J4*~BU>=5S2o{+&rVFuEqsEOXK_#SuQiC%#$U_oe&1pK-L8W+*6SOrV9JYmFabMXxR(dn2CA7roRTUMOT-S~CB{fHwp4ispzLQ2<reU+c49`I_D9TIgE-y`FWC%#M(I7@rZ9<wrfJOJ?s#qbSlk9k5;m$Oh5j1LZ;EELYfXNg(YSS^<3`~}t$yU`&SW$ZOg#vV9ro$+f9T{v#1~qbUA}=f`BL|i2IcPh9(I;EhZoouxvl(^;i4oP~nd+3;D&bd0^{U~mZu?se&(T@ca7QIkdm1j|sNt;^Xe7>_GQ3cNRVdhi`C=-?Dhe56z!R!B1=Y(|?CEQWhdWfiic~ZOL}SEa<*?24uVTrt6HES4j2Cudyt^3f9N}+s_boGLu~{TsE~dD=glH(ow6WVt!snj^8nF#DbQ5UUi$LSM(2(-*v=RFp8qVU{KDL>Ya6z&iyR24rIm{fn;KkwAk=xHfir5D!Y>QLNlmf%hmhzX`+)_?e)s76B?9{aHw%F6OY(K3Z@Ci{-?wjUPnsSXTa?ISt9&<?Hw_pwm&fw+=^fasZb0Av-v;i`-NLCExh$pX26RqC6PVmxuk7(`|%k*>I0x@@>_l>T+clXa_YL*+giAtv_f-xKwv($j=QUkJ24SX38iY_3uyjN%v5Q;t^T*btvBmuaEd2--B;{#F`$vJVQi<qW-1TSK#isUOzbxkXe^SBS{OO`{gg8M#I@hoA4If_-@=(%t_Pc(=J8JE+ft`aXgbO{&5N&YtB5?I0g6v)>M7UFX@lS2ZFPBhh8+{jn2G`C__)kM`ei@9Pt@uIwmzEP9=)RCCyf8Oc&Sx;=YH?W;ZoKED2Y@iwhY?fZVlc+&IiV^)m#O5iC%h25~LihJM2RmRkx&u+0b8xKZ?y1*PcR?=oM%(0VV@}M6X$jN0bk(IL^vTKgfYdP5jV%yWw5MOoP9aqXNHO_f(PErCdXKa93}>qjXE#9WZ_;y$eLy=o^Bjh)@*od*_IPo0NI6_AM9w3%aUD`UkJvUv*3U9&dW<z5X41}~SQGMJ=gRN$X}hwf_GC?77zq2htnCo{ak99qMYwv8x+$@Dmn5j1q*<Bx${cS}`;0W-U^8~86=<5S5Mv9Ysb6swp_DniQXBB9gLn@S(iSul8_?)JGQ8u-h-zLl<v}#F#G4;yUrQ>ODs3qDsa=-=ZnCgnmtB~l>>_-XDO6*1`F17EDqU;1Zg{VvW`hV_-t>|hSJB_5O<9QX6r8)+g1dgb;O-|e`N}ffo2Ah-$oufm?PVA4qo%k>lUy0v&1kTe`mUqDFrCLm<o3+_3~uMSX#50k!o9;4`|#!#Ookc0QP*JdS>jspOkCq5YhKqq$uiSw>hH;B)vcAwG1)vOz;{=B-z@X4vdkYzz#YJSE&$)J(CwB2J_OeKTJruj1XGK6_lJ;2?n}huh)-WD#LtC7sw34+q0p83UD^jLKG47C)c(|w_say+K%;l$`u#G2Un~=RA1BCJoZz}RVY8xfy?Qf)CHtZ1&f3SkR@QWD9${K5`v;-ua|!vri2Ge_#VTUDud!H_RyYn3_BX#gFMLWSVXH<){95pI+M4lSM!Q4J(Ph2U^E#(-<IX(PR+|M+Z`fJN*Ish-FZPf;DHM9P0mhEu`ol!RxSK+c35Ea1zApW@wRl^7KM0#g|FpB%_{m-lHQUS4`zPJ|r|-A6*jWL8xXP6N<Q&Is1bwxI>PF!nEr;LZ4)tnZ$QAB5qo@~r{drmMssicP#gB3eW7qAcbiWriUhPo$zF6xysUC-Ds#|Lp<D%T(?B$qK>OL*Ka8H~?w*98O@1<1DNdKf_U{kLAw?%;JPOjQu)Gf*(u1Y0$>Ozh9pjPq~nQmgwO{d7tFkBR<?Ks0%Zjk)YwKtR--tdQTUR<p(JoT%W4pnbB)T=1`S@=DcR6XbHSaKNFTLfjfpV+u%RpQM)vM}^I<@$_>?GzF%CWSGj3A(-IYCYf9nl65xPi&sYpe64p*Su%dvd0Z9B=oF3z73!wZnpOW0VV89$q`ZGRQ>pn4#Cgr;2WH<#9)WIX{nzp25lI!sV<GKn<l7wt<01&g7%aV#4))U6F4uZ`aNay($kY1u%imh{zUw!ny@boG4$a@xwRR+sUA@I;dvOAYxL;0B3voP8djG-DQL^LtwMxA;Y~Kyz7OZIFl~A7fVQX%{eo<mERjQWtAdU<1A86c`*fV2HO*EgT^4g$ebBC>5y;dIc!=eOIUJeQTj23c1NmlKflBM-*(A|Tu>z<2O;f^T3eY&qq^i%2A@!5v+D;>srn#Lv#mm#_%X*9Q_FgWevVrwf71b>ot4yz|Y~4k<GqP+qlCr<FBQKGQMbBif7GziDWM`vWs+KvcmW;=cdH2Q6G4QC=4phJ@Ifp#4cDCG#f^leTMfKD=d3yR!f6K~~b!rDlU@Z4pfCbxA4*6VBHOZ!}-V)k&pp4wlSn}>3+MUtuJn&ef$)elHePFRX8NY3lRWdVC%uH5%X0qH{yU)VeW8;-es_L(%*x2>Yo*KRSS=u*zd%b<k#HlY$#OTyR@6_Yy)SttiMu=KYE_{#*JB%cGy!WKNVU_i!U*$$>y?iRV=_{{{m{A<hmhy$~`_YT(TBF^0v!SxkY<RJy>y1;_n{Uj7VN}2yU=ktS5hAXIX-6~BhNePuQDrkg^jy|K{*9ay-5G_G<(8jH5J&>U5<Ro02`407u=C2v#!V-?gvG_lhTh4_vy=5x+`jM07`~rwmK<LD?GhHr79g&WVKKK`TKb(@GSIE=<6cki!9%suk^*oyK@TNUGMLo@yu{k7x*mUV)te^K5REaI$h2-BLpTix!!>XgBXIs1vR3^V00A<N@5+4UFiJqaudLYv1O%Pv+22OJi(z!+8{X^w4wwsygnnO?J$vziBK7g$CtrlYuEGUdB7k55oQ3{2s?(jU8^IL0i62C7+E!tC3w-<F{A4op%tl_qj4^2-27EDK>Q#zkOK*E4+3#Ds32`a}RFinsUnCJ8MLNyn+@FBkYgvA%7lH3UubcZ6n@%rY(!cjritj9RHlL2So~<%X3-hVY=JUB4_h7sPhb#4+1UQ35yZ2eF$8@()Z3fG>M71a5da@<G8#tlb(Wa`xeD&Hh3<T73<aC))Tv>%MT7`!}peTf;95##iZn(80=c8nAux-~Tjt(H!4WLt(_$DPpXjNUK)h`UO90AlLh<WG0FO!gLk$V6<O+tR1Z4$p2yfDX$vg*U1!LNH+dl1E6GjAQm|7dz|E$!N2sG0A+vUghvfjc>T8*;{8iN&9XoN_PZyv9+dnDh6DN{t%wL4GdQN3-oLPuSkR?XIzG_^M~KSgd@#O9w92_%4KY$-$9zc7^6{f?C;=`x?6R2ynVKSY-Mk7{3J2=Y;v&U~m~9Q#5GDXz<#R?JN?LBO4Zp|1Rem`dp5k=W>2eklTv{`P)_Rc&`ylufNiWQ+nvTNMIe5$XB7kRKEsKIa|+rCz9-pT1KWf;z(T_>53yYd$=P-<3~u}fu<h0I`;s^LW%SNEhSgwk9-mSrt_c8Kf`mT(l2RtsTrM{N~09{FZGc|4=YspeR`8b6`pQ*<Y%KCAizm3U?8BK`5!o_)E2Dp9q>4a)M%o3B3ts1P`7tL&56qIO@5zFbO&VX6Ful(lCebKWS$OK1w4{_hd-#@NrG}%f7oP~lMD&?4|RM1<`1Xx$iQqJE`6COlfH!Y$-~9NCvM2Yt2~^Lhm*cZ6NYu1{6EprA3o&22%`(I+u#WD2uT-o{-55P{62l}@}ECKI6{Q6MFC@rNg<L+)%m|UqRszZzEI{1HJqQuoX$^Uj_Hzc#0Y;law!D8AkKg#2zW9}uEI|**slQ+6uOy60Z*6UBd}S~3mzE?PqoUEvM{McjWiga2O~iYWZq^$M|e_8Bz~t!!PGnqRVsK%IzsKGhL)ttO-Tjo7><q}rU#Q$cx9j$JU30iA`U!dEWJPw^Fw6PD_si@tOX$l6AUkySKeCyz&AhnE58iL2JB~m?KJ6?qzrr({|_K^pwG|(SZO*!<-N&*XF>2lCS)UJ60lT$;V1kLdV+#yvf#mY77QC5^Grbm75)bOz~gqolmRx&kb^#heE@BQXR75A`}B(VIZ3AkD&}LhrBKF2$8?Q%naN2&WfD*6AxMDuK;mfud<`rdWmB78SxIGpSGJu=$zjhDJa7c|CxK6cbtwz#f*;|5YG5P59>m<D0ugjz4B!R?ijJDTOC}+SqXKcvO+mRK)S4y3AV7S;d_di&!nVLh!c%vI!}Idy2uHtp9D_G>U7%xXM`axW)dtbyvsACf3QQ9iDX>o<gdRS7I@YsdJ}ZwEGDF}3AYy_wct|o!B##1djIbrb5&2XmpMocug1BZzMw&C6PmF}~_&1<Ye(rK*vVt){9eRcc5UIgS7y2+AbGx~a0utW<4&Yi3o6Pd;l%c-T%VASMAMl>-)$n{$i_CV^84M`;JZKnHZrIWQvO|ZbMWqfcF~<7d#z4~+&PmsTL<4zY1o^1=EV$CaHzxO*B`;4m_2$5Vz!9ZW0ePTR7>yS+Rj}joL`vmV)t8n9@LR(I><7RjU;%j0ldU3{+jdAG@0<Prsm4mc0FS_exVt5BZY2<T12HRqXY<cdSA7Y5^i^M=vm{R{!1ILRky#Qu2bqITBWkh&wS?=-XO}0R&xJO1e)?N(FOwd0)@#xZXgB7g7RV2e+|=Mr(wsDK--Gjp=Xxb44PGUn3ab3PJ6CwZyhENQX%O%Vxoa)rX}Vg9GF?;;NfIZKf7z@MDKZaIJFwg@Rh5Ix4~_k0o*|Dk>@t$J@;KKKD?CaZv(A+Pa4ys%MK&GKBA5(?v(a#SC&foi@1d&P(sxieoO%bWs3Khh&*+2a^+{A}_zsW{_%O828n6%84j^u}9q^<$xR+hPrXe{5=NYtQ+EBCbf)!=hfeQ7&KwNNSDsKg)-y;o=&WFGmmY*#WRYR%?zEk`eAeg214*LalPU?&AQP^R8NF?n963Nl%fB<<E@EyD~UfCD~?Mx<!b~cX=q)<CYM_<l@ikOIW@H7sXi<j7<=P{@6;Yx341nE1^b0#{#oe8j25FHO!K&!D*IU6k)r^K;A%bq9@P+?(grI&oZ$*nt-i#%J0{RN_7a5y&lIsZh&Nh+<$isr%Oj)>KCdP}oN6ah|H-_tBvgl2XTZj7k0QJxvu1RZVVX(Zt%B%m$*#xzr^^zE_l7>FAYTgW}a_w*UiyFg_z0=Z;_D!uR&8+zq_EM1|g&xE#wEkDDBnph2xUl55|B!CIl*VaOnW)*1+zL+E6tpN~Rl$ezo<SrIvHc~JJWEPp!vqVd1Bw9j~tc;P^y8#OmktL|Cx{f}_Eshivl`~J6tPT$^pUX-L!;!>5P$yDSR%Rn3DYz)CFbaLGk@UTDq@;#GkWpmOpm33FZKkQp0{!p5{{tmDNfi"
cert,assign=json.loads(zlib.decompress(base64.b85decode(DATA)))
C=((1,0),(0,1),(3,1),(-1,4),(2,0),(5,1),(0,5),(1,5))
A=((0,3),(1,1),(1,6),(3,0),(0,1),(1,0),(2,2),(2,5))
pp=(1,3,2,0);count=Counter();ix=0
@lru_cache(None)
def patterns(n,t):
 return tuple(product(*([(-1,0,1)]*(n-t)+[(-2,-1,0,1)]*t)))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
for t in range(5):
 for i in range(4):
  for nep in cr(range(8),4-t):
   for cp in cr(range(8,16),t):
    I=(i,4+pp[i])+nep+cp;count['palettes']+=1
    K=tuple(j if j<8 else 4+(j-8)%4 for j in I)
    c=tuple(0 if j<8 else 1 if j<12 else -1 for j in I)
    S=[K.count(j)for j in range(4)];V=[K.count(4+j)for j in pp]
    if S[0]+S[3]!=S[1]+S[2] or V[0]+V[3]!=V[1]+V[2]:continue
    count['balanced']+=1
    N=tuple(20 if k<4 else 24 for k in K)
    X=[];Y=[]
    for x in patterns(6,t):
     y=tuple((3*v+abs(ch))*(ch or 1)for v,ch in zip(x,c))
     if any(sum(v*C[k][h]for v,k in zip(y,K))%7 for h in (0,1)):continue
     X.append(x);Y.append(y)
    assert X
    bpat={x[:2]for x in X}
    if any((j,k)not in bpat and(-j,-k)not in bpat for j,k in [(1,0),(0,1),(1,1),(1,-1)]):continue
    if any(all(y[j]==sg*y[k]for y in Y)for j,k in combinations(range(6),2)for sg in [-1,1]):continue
    # Every true distribution has nonnegative frequencies; positive rows are bounded ABOVE by rhs.
    E=[[1]*len(X)];b=[99]
    for j in range(6):
     E.extend(([x[j]for x in X],[x[j]**2 for x in X]))
     b.extend((0,N[j])if c[j]==0 else(-33,35))
    E.append([x[0]*x[1]for x in X]);b.append(0)
    U=[];z=[]
    for j,k in combinations(range(6),2):
     if(j,k)==(0,1):continue
     residue=3*dot(A[K[j]],A[K[k]])%7
     vals=[]
     for g in range(-24,25):
      if (g-residue)%7:continue
      for sg in [-1,1]:
       ch=(c[j]+sg*c[k])%3;nn=N[j]+N[k]+2*sg*g
       if ch==0 and(nn<14 or nn in [16,26])or ch!=0 and(nn<22 or nn==26):break
      else:vals.append(g)
     assert vals
     v=[y[j]*y[k]for y in Y];U.extend((v,[-b0 for b0 in v]));z.extend((9*max(vals),-9*min(vals)))
    cc=[abs(x[0]*x[1])for x in X];U.extend((cc,[-v for v in cc]));z.extend((18,-2))
    M=E+[[-v for v in r]for r in E]+U;rhs=b+[-v for v in b]+z
    price=cert[assign[ix]];ix+=1
    assert all(0<=j<len(M) and v>0 for j,v in price)
    assert sum(v*rhs[j]for j,v in price)<0
    assert all(sum(v*M[j][k]for j,v in price)>=0 for k in range(len(X)))
assert len(cert)==424 and ix==len(assign)==984 and count=={'palettes':15504,'balanced':1152}
print("PASS 15504 -> 1152 balanced -> 984 real-axis sheets; 424 nonnegative integer prices strictly separate every sheet.")

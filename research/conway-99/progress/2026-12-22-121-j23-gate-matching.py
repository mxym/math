"""
# Two or three switched pairs: exact full layer gate budgets

Use the same rank-independent matched wing-edge column proof and sign-profile identity as in the one-switched-pair note at commit 869a1dbf82d48cf08fd573a6130daae0d5f8f345. For fixed j in {2,3}, each count h_s of exceptional sign-s sites in one passive wing is at most j. Also h_+ + h_- <= 3 in each wing. Indeed every passive site with three dark neighbors contains an antipodal dark pair (otherwise its opposite-colored neighbor has two neighbors in the site's link, contradicting the matching link). Each of the three antipodal pairs belongs to at most one triple in a given wing: two distinct wing sites hosting the same pair would have their wing root and both darks as three common neighbors. The other two profile entries are o_+=e_+ - h_-, o_-=e_- - h_+, and must lie between zero and 6-j. All core and column rules are inherited unchanged from the j=1 proof except for these exact raw gate counts.

The companion standard-library verifier enumerates all relative signed cores, every feasible integer profile before the test, and verifies all sparse nonnegative column prices. For j=2 there are 74 cores, of which 24 have immediate excess codegree and 28 more have no surviving profile; the remaining 22 have 122 possible two-mark profiles in total (315 integral prices). In particular all 4+0 cross-edge distributions are impossible, and there must be at least two genuine exceptional points across Y and Z. For j=3 there are 17 cores, 2 immediate and 7 further exclusions, leaving 8 with 37 profile pairs (106 integral prices). In the 3+0 split there must be at least two actual exceptional points, and in 2+1 at least three.

Combined with the earlier j=0,5,6 exclusions, the j=1 certificate and j=4 four-anchor result, **every** actual equal-phase/disjoint-dark 121 pair on distinct edges of one host triangle must use at least one real exceptional site in its passive wings; it must use at least two unless j=1. These sites are actual neighbors of the third triangle stations with three dark neighbors, not arbitrary far witness counts. The surviving cores are only necessary configurations. No rank-exclusion or complete seven-type closure follows.

Independent standard-library replay passed j=2 (74 cores, 22 residual and 122 profiles) and j=3 (17 cores, 8 residual and 37 profiles).
"""
import itertools as I
from functools import lru_cache
from collections import Counter
import json
def model(j,eo=None):
 F=[]
 def poss(d,sg):return [2] if sg else ([abs(d)] if d else [0,2])
 for x,y,z in I.product((-1,0,1),repeat=3):
  for s,t in I.product((-1,0,1),repeat=2):
   if s*t or (s and not x==y==-s) or (t and not x==z==-t): continue
   l=-x-y-4*s;m=-x-z-4*t
   for a,b in I.product(poss(l,s),poss(m,t)):
    F.append((x,y,z,s,t,l,m,a,b))
 R=[]
 for typ,i,k in I.product(range(2),(-1,1),(-1,1)):
  # type0 Y_i; type1 R_{pi i}; s-dark at Y i, t-dark at R k
  l=(k-i)//2 if typ==0 else (i-k)//2
  for a in ([1,3] if l else [0,2]):R.append((typ,i,k,l,a))
 # Retain numbered coordinates for reproducibility; unused structural-shell rows are zero.
 n=len(F)+len(R);eq=[([0]*n,0) for _ in range(49)];le=[([0]*n,0) for _ in range(2)]
 for ind,(ax,ss,tt) in enumerate(I.product(range(2),(-1,1),(-1,1)),10):
  row=[0]*len(F)+[int((h,i,k)==(ax,ss,tt)) for h,i,k,L,a in R]
  eq[ind]=(row,j if ss!=tt else 6-j)
 return F,R,eq,le
@lru_cache(None)
def choose(sgn,n):return list(I.combinations(tuple(sgn),n))
def degrees(s,l,a):return [((a+l)//2,(a-l)//2)]
@lru_cache(None)
def masks(l,a,d):
 return [tuple(p+n) for p in choose(tuple(range(d,d+3)),(a+l)//2) for n in choose(tuple(range(d+3,d+6)),(a-l)//2)]

def exact(E,j,t,dual):
 F,R,eq,le=model(j,t)
 small=[[0]*12 for _ in range(12)]
 def link(i,k):small[i][k]=small[k][i]=1
 for off in (0,6):
  for i,k in I.product(range(3),repeat=2):
   if i!=k:link(off+i,off+3+k)
 assert all(sum(a)==2 for a in small) and sum(u*v for u,v in zip(small[0],small[1]))==1
 for i,k in E:link(i,6+k)
 assert all(small[i][k]==small[k][i] for i,k in I.product(range(12),repeat=2))
 cp={(i,k):2-small[i][k]-sum(a*b for a,b in zip(small[i],small[k])) for i,k in I.combinations(range(12),2)}
 if min(cp.values())<0:return 'core'
 fixed=[0]*(len(F)+len(R));a3=[]
 for h in range(12):
  sgn=1 if h%6<3 else -1;ct=6 if h<6 else 0;k=sum(small[h][ct:ct+3]);n=sum(small[h][ct+3:ct+6]);l=k-n
  v=(-sgn,-sgn,sgn-l,sgn,0,-2*sgn,l,2,k+n) if h<6 else (-sgn,sgn-l,-sgn,0,sgn,l,-2*sgn,k+n,2)
  assert v in F
  fixed[F.index(v)]+=1;a3.append(v[:3])
 args=[]
 def place(typ,u,v,cell):
  union=u+v
  if any(cp[tuple(sorted((h,k)))]==0 for h,k in I.combinations(union,2)):return
  if any(sum(small[i][k] for k in union)>1 for i in union):return # no two edges on same neighbor in row
  for sites,op in ((u,v),(v,u)):
   if not ('f'==typ and len(sites)==2 and (sites[0]%6<3)==(sites[1]%6<3)):continue
   sid=sites[0]%6<3
   if any(any(small[k][i] for i in range(sites[0]//6*6+(0 if sid else 3),sites[0]//6*6+(3 if sid else 6))) for k in op):return
  args.append((typ,cell,u,v))
 for i in range(6):
  for k in range(6):
   if (i<3)==(k<3):place('x',(i,),(k+6,),-1)
 for cell,(typ,i,k,l,a) in enumerate(R):
  active=i if typ==0 else k
  for dark in range((0 if active==1 else 3),(3 if active==1 else 6)):
   for pas in masks(l,a,6 if typ==0 else 0):
    place('y' if typ==0 else 'z',(dark,) if typ==0 else pas,pas if typ==0 else (dark+6,),len(F)+cell)
 for cell,(x,y,r,c,d,l,m,a,b) in enumerate(F):
  if c or d:continue
  for u in masks(l,a,0):
   for v in masks(m,b,6):place('f',u,v,cell)

 n=len(args);M=[];H=[];b=[];w=[]
 for rs,dst,rhs in [(eq,M,b),(le,H,w)]:
  for a,tgt in rs:
   dst.append([int(a[cell]) if cell>=0 else 0 for typ,cell,u,v in args]);rhs.append(int(tgt-sum(v*z for v,z in zip(a,fixed))))
 for h in range(12):
  for tt in 'xyz':
   M.append([int(ty==tt and h in u+v) for ty,cell,u,v in args]);b.append(2)
 for (h,k),need in cp.items():
  p=[int(h in u+v and k in u+v) for ty,cell,u,v in args];M.append(p);b.append(need)
  if need>=2:
   for tt in 'yz':
    v=[int(p[col] and arg[0]==tt) for col,arg in enumerate(args)]
    if any(v):H.append(v);w.append(1)
 for h in range(12):
  x,y,r=a3[h]
  for ax,tgt in enumerate((2*(y+r),2*x,2*x)):
   a=[0]*n
   for col,(tt,ce,u,v) in enumerate(args):
    if h not in u+v:continue
    if tt=='f':a[col]=2*F[ce][ax]
    if (tt,ax)==('z',1):a[col]=-R[ce-len(F)][1]
    if (tt,ax)==('y',2):a[col]=-R[ce-len(F)][2]
   M.append(a);b.append(tgt-2*sum(a3[k][ax]*small[h][k] for k in range(12)))
 for i,arg in enumerate(args):
  if arg[0]=='x':
   a=[0]*n;a[i]=1;H.append(a);w.append(1)
 return F,R,args,M,b,H,w
pairs=tuple(I.product(range(3),repeat=2));P=list(I.permutations(range(3)));group=[tuple(6*(p[i%3]+3*(i>=3))+q[k%3]+3*(k>=3) for i,k in I.product(range(6),repeat=2)) for p,q in I.product(P,repeat=2)]
def cores(j,t):
 tot=6-j+t
 out=set();seen=set();ss=lambda a,b,rs: [(x+3*a,y+3*b) for x,y in rs]
 for aa in range(tot+1):
  bb=tot-aa
  if not(aa>=bb and max(aa,bb)<=(12-t)//3):continue
  for pm in range(t+1):
   mp=t-pm
   if max(pm,mp)>(j-t)//3:continue
   if aa==bb and pm<mp:continue
   for a in I.combinations(pairs,aa):
    for b in I.combinations(pairs,bb):
     for c in I.combinations(pairs,pm):
      for d in I.combinations(pairs,mp):
       E=ss(0,0,a)+ss(1,1,b)+ss(0,1,c)+ss(1,0,d)
       A=set(6*i+k for i,k in E)
       key=tuple(sorted(A))
       if key in seen:continue
       for g in group:seen.add(tuple(sorted(g[a] for a in A)))
       good=True
       for orient in [E,[(k,i)for i,k in E]]:
        for i in range(6):
         D=[k for h,k in orient if h==i]
         if len(D)>2 or 2*sum((i<3)==(k<3) for k in D)<len(D):good=False
       if good:out.add(key)
 return sorted(tuple(divmod(a,6) for a in key)for key in out)

def profile(E,rec,j):
 F,R,args,M,b,H,w=exact(E,j,0,None)
 ids=list(range(10,18))+list(range(49,len(M)));aa=[M[k]for k in ids];bb=[b[k]for k in ids]
 nx=sum(g=='x' for g,*_ in args);assert H[-nx:]==[[int(i==k)for i in range(len(args))]for k in range(nx)]
 extra=[];homo=[]
 for ty,wing in enumerate(('z','y')):
  for cls in range(4):
   row=[]
   for g,ce,u,v in args:
    flag=0
    if g==wing:
     _,i,k,l,a=R[ce-len(F)]
     flag=(i==k and a==2 and cls==(0 if i>0 else 1))or(i!=k and a==3 and cls==(2 if l>0 else 3))
    row.append(int(flag))
   extra.append(row)
  for s in [-1,1]:
   homo.append([int(g=='f' and sum((1 if h%6<3 else -1)==s for h in (u,v)[ty])==2 and F[ce][(2,1)[ty]]==s) for g,ce,u,v in args])
 gateprice=[]
 for ty,wing in enumerate(('z','y')):
  for s in (-1,1):
   row=[]
   for g,ce,u,v in args:
    z=0
    if g=='f' and sum((1 if h%6<3 else -1)==s for h in (u,v)[ty])==2:z=1+s*F[ce][(2,1)[ty]]
    if g==wing:
     _,i,k,l,a=R[ce-len(F)]
     if i==k==-s and a==0:z=-2
    row.append(z)
   gateprice.append(row)
 eql=aa+extra;rows=eql+H[2:-nx]+homo+gateprice+H[-nx:];nr=len(eql)

 # Rebuild the two dark cycles and every physically possible matched gate pair.
 S=[set()for i in range(12)]
 def edge(i,k):S[i].add(k);S[k].add(i)
 for off in(0,6):
  for i,k in I.product(range(3),repeat=2):
   if i!=k:edge(off+i,off+3+k)
 for i,k in E:edge(i,6+k)
 ds=[set(u+v)for g,ce,u,v in args]
 charges=[[len(S[h]&a)+(h in a) for h in range(12)]for a in ds]
 groups={k:[i for i,(g,ce,u,v)in enumerate(args)if g==k]for k in 'xyzf'}
 def truepair(i,j):
  if R[args[i][1]-len(F)][1:3]!=R[args[j][1]-len(F)][1:3]:return False
  if len(ds[i]&ds[j])>1:return False
  if any(charges[i][h]+(h in ds[j])>2 or charges[j][h]+(h in ds[i])>2 for h in range(12)):return False
  return True
 pairs=[(i,j)for i in groups['y']for j in groups['z']if truepair(i,j)]
 survivors,prices=rec
 for pr in prices:
  assert all(0<=i<len(rows)and (i<nr or t>=0) for i,t in pr)
  tags=[sum(v*rows[i][k]for i,v in pr)for k in range(len(args))]
  assert all(tags[k]>=0 for k in groups['x']+groups['f'])
  assert all(tags[i]+tags[j]>=0 for i,j in pairs)
 # The active dark signed counts force o+ + e- = e_cross(+) and o- + e+ = e_cross(-).
 # Here j=1, so at most one opposite-raw gate of either sign is exceptional.
 a=sum(i<3 for i,k in E);d=len(E)-a
 ps=[(a-em,d-ep,ep,em)for ep,em in I.product(range(j+1),repeat=2) if 0<=a-em<=6-j and 0<=d-ep<=6-j and ep+em<=3]
 got=[]
 for t,u in I.product(ps,repeat=2):
  empty=[6-j-z for z in(t[0],t[1],u[0],u[1])]
  rhs=bb+list(t+u)+w[2:-nx]+[z*(z-1)//2 for z in empty]+[0]*4+w[-nx:]
  if all(sum(v*rhs[i]for i,v in pr)>=0 for pr in prices):got.append((t[2:],u[2:]))
 assert sorted(got)==sorted((tuple(x),tuple(y)) for x,y in survivors)
 return got
import base64,zlib
RECORDS=json.loads(zlib.decompress(base64.b85decode("c-rk<S(4*84!ui%+Y#a-ikho*^hqY>?qi8~AOMn*>~v;jXI1^!&hjFWAl8S6|NiCw`p<v=a)15j@4x@K{r&gf>+S9yPn@U6`Q{%Fvo8-}e@Nw3iu;3e6TO!|<N}_|_?pLi{6E_-xEp<M*dEgU6@K3S_wks^+e3L%i2K8be>|r0^>h{6lgE43{r8vhHEAu6i+emi{@u29p(PPlb*IbP-n*1*U&=S+a&_xez6YOi9t(<3yWrJjl{G1sRc?*ey!qMk3-s&Jm(RTEDz+z&_awDS3tdm9uge*W6L@hR@7*`Dd>egfxNVF3`0==1%<Vq!+d<zNaFhGbFSPUYn?BHEsuHn%I+RNY9&50DIBpxfUGn47w};1tZ$CIY$ZRZPvp?Xy^SZxIlai(&g(~H;rgTk9q>nE6j>n?My68)h9a^Paem#47Z!W)|%U9>JU75Bk%k5grwXC#<<pXP??{U+_&lY}``PqtRofGl+j%9zclr3>C)3!O1d++Fxw%pV4@-scsIiZueiBEZqBs5{h_9ps`u+Up_d5jZ1(pSVlkMYKW=%)P{{aAc_aw5@m5u#cCM4Rj$yG(xw^q$9xm4#UI_GFXNvZDJwVjHnVw4RPu)6rTsN5esF>|#D`_oBX;zL>t(@iy@;@h0J{IjfP%H+%YK5)In9?Y<+OqFBzyemoZX`*u#YH*N<#mJ_i*&PB9lI(*w|(V-}hW&2Y(ILVcVT;80@Nm<G{ddU3#kxU=W^DRQ$7Kqydt+PPuELh0M_syy}@|u=E#arGVv4M}nx&I-}_(Qp(O)>5Nk;^%Bk0X=!#mkS^yMl^RLAkP!Wedn`U}vlPiKKq?^17mYlvxUF2lfZjbJ5kM@7PSzH$`m8+$_^=s9;E?#G+Cn$*Z5LmZ!Ua=#pG?NiIqx7A2C463IszWB<CI#vp<BbXGlyw5PM`Nqc*o@m4K3(hBAzEmaa+<|9ofy6B`$I9EE!<pLik`SGNjx2&aKS<0fULiyi7$ItEuy@ci`VP70?MWmgG!o1Rlwk?Qi2kxY~%k51hpdG_&wc+EVnHGZ2!Tux_gR$wDDDIi{0f{l0XtK=o=OR{o$Mi07`h`Sl&tb{>M(Ly3@r_3aQiL2uh*7*IMNmrno@cu0NJl=B_AB@Ni92j|bg+}>J1947;6u(<3l$}Qtc%2Ec3q<|Yki}4wQ6*!Zt^v)V@1IzpW@G?-PfufOe)Kkl<QLc6yNbvJo)Kx)8VB!@=dzZ^NK&gI>$F|gon=Y(tFq~dx9ZO;{2_n6F1rv;e75(?XlF|Q)dnxyO2`R=c3w4!^cY}(&I$>?uisy$a!%hi}t~Z+#VxN=2AZ5>E{A{cMVTmIibQ8CozQJkwcOB1m@yTloRO035+;_v1e7b69@;P_ywd+*5#8`=eN?CiEj26-R4s_k?3kD%-AEJT~#Jll~?qiC%?;=BL{Vs>4@cn6J~a3e{c1qqH>{l`|@D>+WW*7WjaKe4pH8>2%AE8aGO&J`(2HQcat~K0n6mld-6hY;8INl1iD`s!$2R4v@4P90tW)=z&B0GO6)eF+{(7PGmOPd#v+!5&1GRTE$B>9Z*f(NmU=93uCD4jVV!ezRf~<_^`&U%+(tYVzG6*xosvnXc+x5UqLm?I0&~6T(8PuY+H{`i(0YnwJR+HiG*u=|Rm}|)t<S7!rSn6sO2;*s=^_&?)Ap@@^xwZq|1H*4M6QNI(ju5r8_1ZnT45ENk`E-61L@4W)(Rb`(f6Fjs%)!6layN>%NnJ!L`gX^p_lz)b(^g3IL>jsIX>-0X9vC`$E$Ed+<fRez81}V`#^Ozt|95Pn$lGnUAq1=k)+!l-)2<i+=M7mWL)b#`)bam+bm)euVWKjtiy3@mj$aK)ROaE&pCZ4rv2(*b{0WwF;t~S0TqV(h54fsM2c-i*pr80C++is0tU&4%qK=@)7Ufm5w?4d$`ZKUuh_L|uHGb88x;ya@Fr;q*=>S22E;5~CzI8k*K(Le%70dwf2;Jo5lZ%jGDI@>G+g7CoVlKkt1(G#<6LDDPG=EgdLs%iC_>Sugrcp<dzy>7pUeGkNoF!9cQ4Y)rAV_(NGJQKZ0tR%H7i$3l@VM#bkT&%-|izpS`tZ%Cuym&&u7{Beie+}KQ0yen@vwA%0|=e?MG!IcWYm3hqd;w-Ozd67#SiKi)>N;LWj(Wju{S5;HsYrp&hT9lrj4LHQq)_&8BHlI*k#w&5Ja>)cPgHF1cA!Z!BP>O*y?xJHu;zL%J(g33Mf`B(n=bz#^Tu%|AmmFBk2Yw4|kjqFxk54U$3<tc5Oq32bIu_3b!^!ig(WV1|-WLYJ`AsTXI&ayhahQp+D@-5x7l>?vJLl`rfcRApBev*9h9>}OdOeM&X2lTOWa3zfZWlTq9r>*Y}yi&+$gVo#^f3v{}hlv0nPY*S6BaxGd{B1>1|(1+kUt<JpBx{vjA$4@xc%Rkyf48}u5Do5o%uyj&k5K@4}I|)sJ#m^|llFEREkFZ!0Lqhq8etMkFM7i1&aYB-^TAV7^iz%}oj*}oxFKuq?bgowBW{z`aj&o+N<!79!+%s<%BB47{Aa{Q;7V@;co;(dto`xqQfdmNhA6(H*oK=U=QywHz1$V3MPNdX4m2hz`9NcB(KmHZ|av1x|G7mv1g-)^{l9rrlAGReTjTahN)>OlM@+9spM2bAl)s21<AKOtI`0?Vu&qzo(RYEVv)r&gFbdz`lw&w6LR;{6t#o+8DiAY2uA)+$Uf$ew&+tEmcj!oY#g%w{^aGlsatTCz_up=MJX-D0Wv2$z!!h~~6&mK1&c*%qH6<`zZ&K%&`q%Z>=-0<RYq#Y5Z_Bd(Gg{xkj&*a4gM6bbj%3kM5dEd(~ot43K4Z3F7x@9nJjKdd{!HRclgL(n{DPJ%~7M&xB8oZCnUiPEx59BnTa{PwdbD97>spZOqDBQdG?G>N_z~So)K@K>aH6cPQ&dGlC5i^wYPRIVWC5W^Hh?g$rxzEn!+0r?GW$g}*X90*haZbbWIjzwXVf{!AtjR>BWdpE09BG&MAR?&l`OESKN$((><|rVJfCqhln6K(zaM<%#ocX=#yEz!!JAkRA%$9mp>Llch#1ca6{=|)P4v_)|TEHk1(WBH~Clj5>cqRBIiB6LjdCko!3FKs^CUB79*93W*)cLXghXnP_2t1R5*Z4lDFK`Mw_|^sCbVWI6vBu?;D_g4m(#}VX9+3T>$qAXs35n!{;0Q!I0+G(AXWygAla~wZxEzd<ie+0|N2MY4vrtsHEiZ~pTsh)Z;YBe*>zZbPD8SO3)VT~an#torR%4-?U*Kf{#z;5p$@WWEs~^~$)I)4EKMLb72kp|u$)b#74v|H@wl<_qtf(5`tU@nS61?o&HED6at)*Iss~%le;mtv6ZBXJmt+tY$@CVA-D&=;+Keh06p2TY+VOs!e%QAMwxn4MzA_A$SZP~&wFAiNBIiOE+ohZ+Wn1Q~sR$J~#q$($9(0Vum-BTFk!5wZ+Cd4yE{*glG%r40FEN%aIK~$cqpp8xziURkmd0Km@>RCEX(&ncuI`@O&old>ewYHzSjDo5hpcyC%94x)mMS#Y~!)_k=r;R~)8i|U~UDS*<*wVLo(jROHi{T@z6LNl+8g<UXX-5J1_KmVZC*)eyMZg~D7edjeu4oVZUZ7kMrGh90L>Zv7?jF9pT>E`O)8$hZz+UdSxc;0se<3f@sjGLPR@7IsT^^E46ErC{z*R58ORcz&jI1mBKCYJ^MO?GoPO_!D2$v4csY#ETs2Lc&IFG_!cr0xIbPd+!WiETg;{x5*2a8`#tJt4gs$r2!cYK%qjI)<|sa)^Ar0#Q;G{0?0A*213oeQLt;xzs1hoP)NoY<?%7HA#^HXeG0><k+vod<1K<upI3ipFzY6|%eD7rX0j6RhdJizbTb*aTzDYEZJ)TTvT65-UGBXz_j>wsjrp_Eu+MtM;nb!50K{P}9X$<3AGpY(DXk`iyVtGlSF7`PN+@ir#ONXJ>y9Mf`F{roH51;;sq7G%$&a+rHnz6Z@6!bFu9OXWo|mxt*6?A`~PTPNzT*eON<hVPq=UBD2aZ=k+4KA@%R~7|(#)$X#*sFNoWGDsJIa-1^IhXuesuNw3>-aotp~wKPHd`MQZ{J*#HOufP6}?D8v0r6R$-@K%xJ@tuQps<V5_8g=TLeKwc0dR$VN8sl=qE2m!7Q0<8;@mdqIEw$;}SXaX+y%7OJY@*@{C_Dr5a7uK#`701}w$VeCMp5%-CnIe^k(xomBbxBusT5h{^6v<;mpQZbcKG2_xWiXahLkhf^j5itd9JRQI~LsitwnG{AH%?qA<E(Sq89*=M8hG2T`B4bOF#Enc}Ii^GDrnKKq>^32+ETLh=NJ)1+VgZxsO!H9i+mFQ?fIOcxDo*y19mjRZYiNyQ_l5*Ln*$u>}R78jyJlLllG0Lli@t1|@|Nh^XJSdJHXcw_caI?v}~=z_6!(@8OPcZc<~1hB%~?#+8aoT5J|ycN1le+b|wG-DC16O&AtQcm$pN$|j71oHI7$<4i4))lBRqJ)KE`dKH*Kh-DeGSM*P`X-T$RPmKPG7g`wRriCHEd<F^@Qd{M(Ry4>iZQIY81f<cnb*5UZT+t`CX`xaY+_X@rT8Ob!k+D?enE*)5q=h1BA$XIKv`|!H6QCb}mJ@76f}}|6pPJhAwoDdK0Pw7J;vsfwkfgZQ9ndfexSK2txQ5E1%P(+3EI=o=>LGb#t2Vj{w6gKvdBZ^iyaL6~I-iy6x~tYF9LU^aq$vh~;OG$xbQ1BDD78s0xaBJa9c`D&wq}g+Wr%OO;#RT=K*OgnuAzZ*rmD3VlRL{)%R_pRiC?-U>3Hi%@DP1;S>vdp%hc4YqbdQ%!v?9b!RYiv8S_xH)F)=*;u$TgXP2QK)h_vk63K}@0(BA>;}Hbm5u6+;vj{RXAG;?k+4jv2-spWD-&gy)>t48GWtg*WtyZzk1W?mVwP{IKhbOKQqf{2J_qR|D=W*p>kQX42T(`Ak+1!&*7Gb8cFrQaUk7}gCvEWxux*6ro`_hGQlLVH7Vko@Rs3K;r{7e^0rq8x#w+c*D_#({iVab#*G*4Is>(yqXmabZh11L?p{T61VE$C)d(DhTzW*_0DbBW|l-PMoEuYs{|41H5Y;i>j=a;JXimR~a+pC(L9l2*0HyutO(pzio1k;UHdr!EWK6x5uJFPFFsFS|IB<1a!c2%$=Pwu#P!g5Ri@u7j%nwZXpo)iM9fx-j;+b>-@WvP%de&#-GFF?gMwVJsA_3Or2|B+V2y4KfDR%c%X`T?DzMU&P{(<|1!{P!>9?%y$u5!1xfyXtT*<w}?p&!YVz7Edl?J;;RN3H0)R!Nth@GWL<IKI{wn_HY{Poe)0@Q(KKYBo;@nCFYp^Jrcm4<EBe>TfFz`dmt?*G{Mml+`HDJ;Q%ekftTL4iX?CNn$Y1I{EI#_8fW@`ScTJbCMiu$dp>ZNAk~?;CYu%0X(wi$6yf3S3mX*H!iu?k3AQ1j4dV_K|aVnKQ^s=O&R9qXwW|63`36<O<_lRRQ%;%GxHo6tmM7i;ISh-E6jOzT+R$e)LGn^%}%7cOusS;bxGAnqtawA%lX4#IbOSK2TNS$E$w@!mTGupVn^)Od%xc*_5YDSi!fOT*ZRKyCnu{GT*QLUxSsg5|M_AO`zBh!g}Lc{x6E!bWRbMTV>Zh`v?f10#8!8^D6B6m1eNCk9**h3a6ee!CO3>SGtMa?&T@c3Mjx4-Q-t|~Q#U4;FU3iPefzj7(jXv>8I0G-VX3RDFMwYN=kh7ig0Q;LMjPz9<~d{}S(656<<|Gd?DD7a^Gb7FrF5=qF)5!W<TDRT$NlWV!70}ROmr~Mfgm(QSY`2bnVp4BR%yEJC}2{)9@_*82jPgs=5jhp@SaugkP@e}~k8WNF<QU*n)kv~k`$=3CyHK_eBZ@T9L<2n0hdp+=fPj!BX|MSNgPw{_V{U5%?tKakL_q_T&{@k^O^lQQMph3OGE#>FS=wlSqF^T#G#^N8{i86IMQr^;uGOrRQ@O?W`rcOu7Z;`ULJD<LH%G&OeZg6@}zL`O&bNF3UdqYrUU>6;NBF0#3rvduTCq)Np$Mz%znu%&&PgWWoXqh-Hy7{U~t1fM6hXPb*P}NIAFH}#NYtGbS5)Yv|-stj2-OHzjR|x$(4mb|iu_*N2zuuxWhVkVl|I}&r7X?a&3@F4vP^qUgz{Fxu0Tbv@tXUjaCUtiE3A!2S*IXcU`jojQLt2<&(|@lO{kOpPSZUOh6CHZCE}-Q(@%)8&9=p%}3by4^JLY?_Egk{$92?rJK@(;3^=sC796P!d`Gmwb?FFd4W7rtKF6T+bn=*R9v-bvOn#mz$FQhGNxtq^Mw^|5#P5Ox0koRbPr;LP}=lst&#nM|DWsKZSat>GS!OlI8xs~FT`6a@l-qHV%`<1TrOr>j=v|9Q%x$P@mp_6ISi8c4{3_rLmwJ)`6IO-*p^ni6`yG+fgNpGWraa9ndqfUn_qi`FlMG-w^-O?kbj*5*cvgZ0-u=7b5Y+g+U2x~lmFDw?Q5YLuy0D~RdwKHm1oV4mzI8F{N=oxbgkk+&;&efF|8Qu6S{_GW}wsLe>{`aWDMJF05Bh9Xkk~OUG)KDYKOb%><BO9ti8})<~k*UioU<Cxkj=kDgk-(E|UO+Z4*bJugCh-%^ynw>gY|yW!eCkG)#ET@QG#*D?Wvw@v2ae-m!`VvYKSVjPOH6Uf0@MGLN2<8BURyOyp@|q)gK3;AhS6&$4Lt<4b<KJ0o>ow!SJ^jLhc+l}+bsr|s+?c-#D<_6q#NQuROu$J)@idA4-%LCc^6IlK-)|`Ryl3i;nEQErhj<4d8@ILEEd+aMi=IBWBF%vl%IDNi;BVpjz~*K=4-w90R1p>cRV|Ox%K<H&QCCiw@KqmIBd0xahk+Fp&)DG1nWh~d7s|aj*}`8df_U<p|Oq3p{$Yv6=Yc+SJuUqb#Ya{$;wyY&L_Iipi^_6v$I?h3nZoCz=i!p*R`byGOH`KRW%tR`Y=2eAnV$#WM(1T2gqb#`1glbXpc;y=<<QQ)GB+xn+I2s6H441n{1%}5ub#Ow(~5mR*Ah{HGC0-bERr1&sDq#)c+(ew)I-aCg84YXIYrYk@1~qU)AgwSO&HTzK0OKW)7NRlk;wG`iej+{Qz{Y2<=bKe+S-?YcE6;gP2;CY{uIZc0}bTQ)@u!Iui1E*8=JrVrDI!dF9bi>XQ0W+m65Jl=ZV*Q$3T&i0b`GSsjfR%H25)X0%7sXR@ES5?wLP;?z`DG+wAvgZZIx7-RqY!$P_R`kIFC0oa0ZkwYKQ=Ie^}=Il(j9zid%qwB59Jaak@?tCf_LKsw<Yw+j#FqSq3Y|k#1I<~AC12$K%YKJmNhZ?QnJdj&HQ&>E&%-UJPX7KtD+bdahK|qkiv{8`0E(oG^S2}7Yd)!QGjD&HkC%S-K%@WIQoC6`LWQldY&LkAN<sCgLvx((&uL?NlOwS4{{n#q~LCcEiRe`XYmX(8G?&)3@X1JSJMw<+iw%M)D#xi4`9H<k59G=bd3qx7vScleg(vrlh&dkQLCNXP{)~v4UE?!HCCl)6BgX@BJR9ICAF8K<H)|Xh{S;NNBXv2Wz4Ya(0mbW`RW}d1CNdmg0Z_KP!<KI7V&!4#GDDJs+vLkQ6&OWt{S1`28t?dxEy_=N*RUlTbpo4$ytyPjzhQu*USlwEkdY%-soI7lOpMJO>`|rX$|0x)J&w{~sPOmsE8y9E@S?s@-j!<NYHLH1^1s%19U|g8<{2gv>Y7^kxhtj__JFChcFk4Mb*-67J4ogpFW>q|#;x=TSQJ{I)w%9~4ddiFpv(H({J^sVTYRBVA!REX6Z$MvXjLwqdJO@-eAflsc1eLgJTJ$dRqLDIuE0be_zf4h~7o;m@W~DQ_9s+-q*Hlaw@l#T4bTY#4^Hggl9}E=nTqkc5uZr7;BB%LX)7(a3Oy|V32j+vgqzkl8t*`XL^tW`2{o0%#H0k~HRej?kR{Kwy0)<BMPU-;dP!=tfMKcq7qply^MFD|xArt3Bpu1C9w4@eGkIqI)<gSu<fWoi}pwxJlDUzuUV-#2zfpqs3=^kk9LJwMJD-;`RFo!7))}2t9$@TN=&qgUfIuj4Br`bd>Pi5jSHjT%NGwfd@8oH28Kh2$k+*@!F^^@eIRfu{OqE3JN4)1O=?(Ke&N<!X6X2~yvBG<Cj*YeVXgtW~>$7k6Ap2|2sonfA7CzspV9Qr}h*z0Vuk!K^vT7FT=yiD0J-OMyPOsJ7NNy=Z<V^F=|lqrv>Nz(iUWVy9QPpT+Gwao;r1^?Y=QJwL4UEDO}g7LP!FPt~iXMJP^6o`feqfW!V>f?rHs>YPpzCy+uU)@rPd;Eo^AeO&uV&L<$fe<sqU!K2wDdg#ntX|Zh<qIR0hM`Lop$obDx@bb~al{@+Y#vG^cumC-2uf6>IppPwn2nrz^66vGrKiG38us6K*6p4}raXJN_k}n*Fnv9WB}JCPjPgmUBL!Gyyzy6Em6_V?mSG7qdPxt1te(uA1x&r!QHQ?e$xJCB2ALV-WkIO#fWOn#4n0>J2H|BV`m)nJ-}2#&cHHBO2bu*v9{95TYuEiC>85#PbC#sNyQ}KY8;J5r1JRck*E$j9NwtmLPtj-*ziDOgplc^T+qILz)e6b=XhTh=n`?cyM+V$dTuno+t4<5<<!m_IvJT&`CwfLt-7&H(CJJD83E89IBTS!_a<-(wrv9Syv<3wDEdIGemwb}uZ70o&ly(xpXSd>5#Xn`7Usc9&D>@b>s0B{@xRO0CHzYydWqa<L{FZLy)P8>MG9h{lEh<myZn2|3>D?MZ61sy2!GN%T$*y-MRy@<NLx8eCGAtMrsyoLgs8;{ECO#%?*F^h7Pv-5(52<O<|B#ZR>io~BX&v7hVz_V}Jkr4}-&^4FH5^9UQPklQy^PX`7f~7=UJGxLDT%~Cv2r>ls7t~E%V2SQ79zAr#6d?0DQw67ci`;epg%1SJT=AEn!5~J^X<q+r*?=@Kk#Io<au&YdDhvDK+q^}#~%Q;SBW0RXmyX)V^T)^Btk3MScW^Cbrq#aX-!NGu0W|BC)yt|1>}}0{g^KxHZ%-pjo$fXN`Z_0gjrDufaq`j1Nr+kkiSayKmRz$-;AN>{sQEWQUrvpF!$SORk^!^1KbcVbdKdn{8SH1vuH0amK+pmV1<JD1NNyHs#W8QegaYw60!5qmpnjxts?oOYmk-RXtCWutBU{W2N4c)v-@hI`9(+Z(YOThDeldVSs4<@CNb{1Y*6lMGt8&$++0(+?{hgds-R{vV<#s&u}3f4zgKqbqlgR_&Gr><vg^B=@E$ur<dA(ZA-uDggRbw{vF$GVur3xH+2vs4j95@r%i8hY8Q|;n9UES@v7gep_HHq9yLO#Xq&M`NKdWG9H*Pj_jQbpPdT2TCyz2OGHDx>?17}7pOA{vPA{gp+?;bWid#mX?Jr|402$5B#l&1!X#pGm5+p)SEq^VcCuLV?fa@g^WLwnOuse42%o(c#1FYa2Gs$%62;~rSo>Zn6s?<8}gd*V8^^jcAk)^DR2T&U_;X}K;&;Ul2wb6eC5_&C~<`|+Nn{yfCor;Pi^zMaCsE^JUQx@X=r?+3%zV>2Pr$AboGn}pxb;xuqWJ*p3$ik$m9XZ#`29~yn@;!#6&)i|=h+64N?S@>(Ak8Z#_2<VL$n@Rd*J?pN?3jxB}oEhd!ML<vl;x>xr4>v{n4j<W@hAXI8+EIxA%>L<pv-@@AZMT$x?Iv9bGGen$d2l+yO`np5Psg96z*i>)GE+U~kNE#fZ{q34{r%pc2t|VI2r#m%5sejrxJ4-Jxu96clvK*6NJt&(xM2I}==3jwDQw}@*@xaemZv<ratj<nl!e%j2RV+8?CBy{fZ;g%7Qj+cx}<;U?&rdPy)C|zXkpJ#Gon)=#96Te6y-||;;rP9>UT*{mMm0klc)>YWS4boNU_b-DV{SoW8>twsJpU#(nJE~%%Hf}f!?IDbq|d+4>*DE3pCUMQOXdd+=DL%P!0#q*OMO=kp^iq{S5eVoI#;nvWS_|q#MLHi(K&HP<TO<j8#(fFuu|x!k-&YwQ&?9GRk===Wf_y;K-gXD({AIsW@>sX}KIUVuQ@(fJHi2Y;;jbC!?EWV78#weizNh!tIaS%B`}&Mu3l!G|;|AZj(M}aH+`sMMS%Q{dUA?4+=nkDv~XL`YyF3w$)Z+;uE4fM`0a~SH>QCbFMNh(L~NKb{Qus+XL0~Ni1}r7CKNs_OZ#2I8YG>%Hu$xu9)aRB^)R~YkBO~N<y_-#GGgD;c_-Ox|GD4_k^Tgc~ee&fU-G2@uzmN#~<6pzIPjx-0b{n7yECOn{_wSBdT4N&qi#;W5kxOH`;#D*g+;7A-0T#e=B0E%@zMaY<)RmE8W`MGW_)WIU%3G&)l8LzDI#3aqx(}_K0DwUF^cM+O3I$t%-VTqK*YU)QD$2;^P>A<y7{t>9-r9tb`4zYpp}>rOxJdJR3FsF#Odjk*+@ke-#F|)@!A?N)r%{*aG^r%;Qe~hB%t50{Z~4sbi>wtTDi;Wd}V}wQ-<oquwmt7AqOIt+7G`TOKn<tX?tQ^}tJfo;^DR<ypss9f6cgx4clGoo<;(wQc0jIGIC-`WwNQ-h*5Edce|R6Jxhtz^l^7@D~T|Nqxpv!S-<J(8hxlaqRTaFNa+~*`_Zqud;2xXdN<ILGF(dV`Z}OXS;gh(4id_=le{<&Me|R_9RrP4?oZ%wu|aeo#c)-32YwXOG-o=lXi}0t4Zw8;hu-g(^$M$gNY;i%0BAEYmjLmN301&Y$#k88CY3f(Z^%oeo6=}W%r%ejVMUDHW?u*!<5Ik=LTz2vE{498FbpQS?KV&q%yCR!r3zBl!0}GuH7$oCjBf^M3Y9@+Omx|Wt*fjLfO!VCY^aL0u{LMf9DLWHDEZ_N%LW5(H1R4uq2L1_c=c9zIvsq6lB}$JYp-4ev78nrk6KD)95@H99VL=n+PvflcY&gPKYjaWRe0WWhp&0uPn@&97d#(9v|5?(Nj&C{T8^cH9PITv}&~Jgj*D#>4}z7W|Qy@qnUE`t>NhzbyAhkjj?~H@o4&6tro<VV#1v!1kNo`qZ(6P%G|9Xk^eLbJP(M558_c{-B$|^i!xiVYH%2v^?V+trduyI4Yy8YDrkqV2B>W~+NC140cwXBzOg;A2~o4OI5?~-LM=7E*wpwUtAUc*L3q0qt-W3RT26#h(;A(o;~t>CJgRpbIWEG&EX;t;G-bI6KrZ`lNxV$OAq#mB)`aB2MOD$equ$^L^@dE=CBp@rijX+q$f(iGfgj9!RdjH42y$TPCZF4+4y>~j)^hHyup~_hFOfVYI=w5M-W8SvB?z(;?RdGe0h_=r-Enj5aKPhW9l#a$9rWBV(fC@jOU80!=>{#ea<^HIJ$GHF0>TMhnyG+mt%yi>O-uzmq@84BrPIjDPo<$8Ln_ys=FGBAIPSkGDq>I{S^PC!8r1iTNH=*BUs|3;j`wGIKUKMCCVLMjbpK2i-vLB>Fkbf<dAqXnt?C#CZLKlu{TaOBoC@m_p!V4@5)}JPIs_UoM%0U8kmnk5uAs%lh!t<$G1;v%-#Oxj7%K>t3FtBm{_0Nra%ZFoTwySE1s?e2hz1c^;DQM_s-HU562zF;0VF&aXb%OV3lbBt?21WdMrMtO+TFg>01wByJxU>_H>4sQX*Sqfm9(giK++i81dwNn3RmtFugdmQ5?MYo8McEw3{ba9nE-QNbqYxZF@w1&jYdH;<D%mTDc~=$x)Lpg6+(g%giaiuCL%71%D3?3FM3Qb5kpJB{5Ez%2oW*2nBmdXsR(_s4XoqlV8H4{+zKxv%f#-kC1V|qy9sPXJe1hQA^s+6rb=8Hm<J*0STRv@(&;Q*#p5VKke%ZRb7|J1Z{{N5GsgOPlQBV*94OdHMXu%a4~hd4t;<881EJLdxwggC^(8U2P=ac&(#>3^n<*r6q|;Ehb0p>=4$$T0lbf<nrT{RhX=9P(JZpx9^6?$*Iaj#n%r+vjktoj`)$l+h>NxarkPye{GL~j{>!(&8TM5D2edvG!V8m4WEhw2Gk~2hdW_$($WV&QTDLY4(19gLoRl`msj^zWJlHHz(NvobopPa-hux34;)g$d1!SJ;AS2GY@!Z+4yg8}sS+@>Nb&;?1cero2FM5fm&;3W}2^(}cQ%grH?gZd0I5XDm_M}Ur=$F=}0N9BJpqz80!fhh!%YV25S_T0gDm~{}#g`cw3k)@sP=CLoq8m{sN9CUg^qBjsV3ZHDs^9mys0YgQ>&dVO2x|<p98nNH`s9~w){q;--q?(XxqC;KIc-?nI3W1MusL1WPLbvCN-JT&T<xqK?w@u(3nI4C@b_HT;hRvDD=3odB)9QIPF_cPA6{wl$WTz1w#SD|P!c&SoC3WSH7vT<$vg2pI9_siZC#`kP0@ttKOzW5YE7{lQN&fcS=N|NS=GuBa*Vfm$wzOnRY{DY;S~*y(-YRE%Lx)#yW!-@C35sV>5o7d2<(<{V5HCq+mtkQtb}0z=zb-eKnILC%xfv%_wXRfZ;;gNAI^g~ju(O8JK5L)V#ZDCtZuai8R&Q0isS9#NJ8X*MycCC(XHV9h9n}b%?oByw)FSBNnIYoXebDlkP)jIGys41{f#we|2AATHsy966%93_b>83YY?+R{b#!ggl14HRDu<hm0MxKt~F|>qSRUY6+$ngUndPM(_PtzyiZVK{c@$h5NYvT&o=)UU#JTXzbQ-{@R`H4x|bso^Z5o9MnOibU-pg_wrb+X)(jBiJC{tVt;Po}&FLv`<TNr|)EIs`z1A}Ke)VFybD(3DKwWGeE-?mMFx02AUOX|_WG5yPg}i1FL$7g)qSY8=fKY{BwDu`eegC1TT~ik=iR`dZsEscWh!F`qRz!e`EFW{J8+X3?uxB0pL3jPOuf&PpTl)z&*xKeOPXah0`$C&Ix_$LvON(1dpd3Z&qzUc2^{B7qy~rY2<vHv8@7qp#=PA*e?XRhEanrG0IWiNap&V|Y8rzb)(mFyfe3cRf#=mskFMfPa4FS)AqP{7)W!2j*gj+y*H<@`A_-Dp&7L2x#NV9{k;zfoTqQzI9k@@1@s9y&Y<$$2)`yLq^H<4p`68@QX=#u1Iu7Bszr;i-zo|nI?8OhQ~$Jx~m=^(Ujn;=gOSFQKq28pjs|2M8(zawX=F}{SnMx7Sn7c_4Ar-mX(BLilZ#+dM(QutrMG&p^63!WV5Z7CZ3(#B)j|rCdzn5NZ*f#8dHEMIx}s8HPr-bg0&3DWmRKI$k~~Zh@4<`e4q+wX8P8HJnGo<FPP_HCq{q9Jdbc;tcSSi4^8(FdGnP-mL^|_Z27A9+~H1B@tI4zcMmZ#(fEo0pV%cyD(snD7{f!NA^Oi6C*n}dV+qQdN+L`AA-!+Qr=v^`*+M>@Dn#(AeLTshXUf<KdSXhOlS5yLszOq9#b`?n!~vQvrp*HzqkufkOfLCM+G-{pHFFx>F?#~D@T@AJ_Go$PmS{aRj6<Bv0|C)?bBALN1{k!ED^eJw%ROh+17+L#iF1^VsCTMyJ&M7F2SS#7t&Re>zj=))DXC@n0Wi-q(#@W#M%nZQ01D@t#B<VQwSkI5lz1j99-I90G|nU2#8M#R>}0q&$4-JdE76adXUukaMa)nM5Nk>>J7kgrR4l~V>r8S;TD}8CkUsXPZZTsevMP@GS{|A0GH|t>W(FYVJXHxjx}!a&ux$D&km%1O`7;UrOmaVSq{BomE4TD<3(Cw{$~y1If$-p-8t{0L{Xs67@OwP~YoC{gk(QaEc9afsADv3rVdBwzd}?CQBBP{BEhk7>?G?E06cwO8DvSy~{Hs2D>#O@71Ojd&RlaYQvVjXw(*b>$Q%DKy4}o<8l0&^+YqQIP<UW)@s>4ogmN|5?%#xJBLhzFTNv6(ZytZTzO$`z7$S5HaN<>z~AA5hUb=DIrgIFWR>Y&F_D*2eo%rnHnKc85JBMyjPKwgpAQV{TRf_Y_(->l`_CYWcYpLJ|3J?BDk77~2U;(#Sa@+QtJJ6O)*q3^}frt*x~M4^2K5$GTxMe^I|6RR=~dfA3!lP~qOwbPO>cCc}Z85t*53`us(%7Nl#QOnkJi*ikd8AYh;bB=vUOZ)N}pKFF$b0sB;@PRUs)AnkP87b!CA5T?ZOhsSZMWfuja;h0|eQ&TTI=V%U*%@WvP(HB5Cfj&p`ff0eP<RM^bhJ$|pA1;WD((^y1_VceVj+z8yCcI)PZp74uJGvGM9meTlvRqEOj-`NXnH2&=gb8|)AFV9U~<&$vs1!&I@mJxvzWcy<iC7GRPh%ybW-*g@!>Xvh?N{SR)h)H>;f~0-ep6PR}fv1ul5}}+!H)c?S7N94kt9d2rjzff+zOCnF^zN(1z)dpX3pmx2^Q$QyvmmVL)Wtk}Q!9>8U&YTa23G4Ad2%H2cOqFW793Agk`}Rc%`Akykf{P>~cjWr%~;51S!8*%!&k7VB{8>MsE4d9$7IY2X{^rZ0CP^e{8>ys20BOi@ycY8s2@{^|iGv?o*&=Ti_sA~JDL6u@jJNFF&Bj`M5D4525H_P3K3s{<fl&Gx%<*6rUwq$ksfvxF+r@l2#8CQ}23qJ;Zi68u1U9{@B4O^;@4G%3%O(@^a|>05)O*FoONv~aj&fa_D+#WCG<+UEIF)QP_C4X{U{MPE91ZA0bJuqhX>9#Vo2h*OF;Uy_mI-G`5Muy@+G?r&k>LudPk`&+7wz1-OscI%aur)3p>6Ly*-H0D8Ym1g?bxe_%NC)6mwIkSdKk)E`i7-rO3#FoTa(jKT0Vob1;v@T7G{ynPrw;Wlg(<uYjEm)?E4|;A_a&qUe29N()Z?AfPonbpJs%bmDwl4?c>5_H`pOK_vSvlYJCQ;hmeBURbwKCA<)=siX{k1(aJ9NI@w5s1BoEe;jZxy~=30u6e8t?F=`!2)3-E+QTjE$!}Vwmbos~IKdyV=gO1WSB@EC14j`2$Pd=0^Km#b=psW6dRBOjMx#qZ(9ySlp0WMX&JvcU$6Qcxpt(%p+qak#__eQ?F{q4Bu<<cGfWyfVZJxl*}G76X*KXKzD(q?&B16YP^H>BdL5kRUIKoCp_W0HcV;e){_H9%TMF%yiRD@&iu%?s8YjRpNiyirzr5T+dCEko!{i-pa0$d3V;3Qzkf|kxPcWb`E2CKF#-_1aK7T#1-7`CU9S0>`_brCJ^JFX6_In4p*J9-%P5(jp3vPnu68_vyErblgS<QQcN=l$sAw8F6zoqF>@-Sz;AIk#BLYVOX=S|hMAta2_F7g6s4guiPJc6fF?}yr)*0IF*t3#tTH<EPI(S!c#x%42HWyqOF_mq)fw4AaMF_Vs-#pDDDd3>(=L<{G7Fo^&GuyvKWP)dMp=RQ~^CaCo3p!3@iDs&gF^<fmE!%S~eJVAw0+<1|WApT<BK}zr4@9t1C4$w=Q!`G4l?mg=bT?jsk?goJ>z!reo<Y|}o?Ty_?HHNJAQ@E48MJ!m$zK%^HUYNEj$C3-E*-dXXu_m!ObPsIryZrq*3GzA3jg;|=;g@<LE4`^*0}s%n(?Qt@ogf{FiuqI&Qme2PTJN<;pTVX7t~^RP$e|fpbT|{VXrpMH8w6b^`~V7HNBusoHPoN=2JuhFfslerZJ%#^W7?Af9L0@3~U>5%2y)mM1NRld6sZH>IZqwksOS~D-PT)Tb}LeI%sWG*0S|`{LV5@{KJQlN#I!9H=VpzJday?eGfU`nMv1HQRC$f;HH~D9?If+7@e7${fvI)eK*6G?`Cwb?q-9oQgMrJQqo$gt%?84-HfNZIo`$<h~Q-~I3zId1~VDP{v-s>U|Br4CZF^z!zb^dz{n2VUFUmFY;WhBNv@#fc*?c+m<B+S({;84vw|)nq-s|pml~2_%kM2gV$8NyPIeyNsBz3L0XMlUH#6}8(o2LP4l}kq+s8a?R-rHleJA$7uFcuJ%hr?aa^q-pYBopguCL0ZV1_chH>G0|6dWk(GVD7<UUjXC=C~35CJ*DWkw^4o&{ewtrzU+En!do)nQEgr6d#Ibp+%j)+9SHa(g<&4z{|+vsGEf8E+e1ocQG7_RXa&nMhe11x)xTu*gjpuXpmb?lGsm+Xwg({yjkm<!;#D4aLVS8S_i+ISxlFlqJxH2u%Hdn0+qtBAu;Hi(c11=binb=Gc25Z6!d3$PQmC-xu`qkx_avTuDDx_Ds+S>FAZ?JJmf|mt_y-|C@x7KGTfyz%Rs0_L0_rzP3x^YH>zN6s})YFFdmH+9uKB%Vz#AYe;Xkf+F{!?h+<${U76{JiF9alN1Zn1gOK9M#Z(qyYK&cn1(X>h>>P(DR#E8ntg6Cd?X)S6%9QsD6W2V?>`z^f#uJtNC0U;Ia$VcuSl_8EgYGP8$2lkmZKy0`t1QvfQxA+Es!T6%xL>O*dkwZ+U$Q;4x~|?mN}iHThBn|88}v4H%WBn~rM1MXU_CtX%Bxp+XHf49>YV}a{9O`fUWnZ1xQXer5@*E$-Q~rU7~LDEfPNc_50Ga-C5iz^0SSN=H?(Th@&5XRGBfvCF&P{2RB?(^8In-KH?+OF1bSSD($xO#Y;F)hGz>j{(FG{i@ET-Qc3P-YdMYsI%~5lgs2@h)<tu~`x;fSILbzL(9wN2$5MpGI8359wi*Q;=KSdkS!j+$-k$^Y7p3+E+LISTt0>dNmG;78Matsp^>@^wHtm{MdNZ@B8*AVEq1<}UuxSKz!R$uLPxPH7AaQcGMK9U3=+D_o=S-`0jPUN-x{CPTT2vg~XCOR{CIUUycr040d)JcoI`(*b|^uPEdk54d8ZVQ<T9e3&3`jnnSN@i)DMJ?F#t@)3^B`klRH?7m?oYtPKYMk~BBd6hvTXetwQD2xp07R5^w^{7&X}uOCUC;9#rSaqC(03RPjYD61Z2e(B=@Y=c(L}cs?ugNV)7X>p^kFz(>v}#9*|T&La*iy_F@)>4THH6TWm&_cM&}Wq^)sE$FW%GW9!M?CoVIb{HwdO|XY<sIqUM+iqU#L_sn5S{OjS#-K3$8gd~E~u3cLEg-uU-5z*nThs7>`9W2csGGpXqw9k+{inn87BGL0gW`8YCJ)<I<A6$z0>Vz^Oc!bdq=j7-{uR37V2H0K;Z6b29sqc&}=B(~}OPYFo;5Wkkk9nOm9{A%UG&hDBr6T$0L;;>B57k5VB`~q?F;js5FqjBa6aLeZmMF!G<KOxWOhCG!w8|!{4<hfSuOaGdppVbf9BrLvgLgo;n(WC`t#_b<eCeyDfP^vX-W0~iMd_NbEj4-!N91*@Mj#xfFoQS<}qCXM!Wa{ZBP_+9$^_$<PeiLpq;0~nnb*9N&HUbCVv4kbj5RcbreQ%j1%T(=1L$r4%Gz<Fo-NVdciZ*k(Z@%}0abvtq^bCGA8D)~By%rl^jC>@IV=dt3CaP=3{LpZzO^Q9GivmM>r0<I1JYLV}X~;m7<+Zr)+)m($qk8uMTY44-p-?jlgQh_k<OLV2otohqV-=nagW3X(OOokf5DyLclcE50UvUqHG%XxDHKQ|AJ4=zW#iBYPOFUy&<J7$OhAq+piC8NMJ;B-IX(hEVowzBQ{vn@5nE7mdI_sj=<Ev_2?~mTTZ`fv&+Fus0t%%oFj@Q<If4t_&7$26V3c58sh0e@%_R|N<g*sd{N2SZk{z9PEayY(PqWac>+Ikpf{3-SP_)^dORH<iw<<<ZBFCCxdzbZESQx5vva*znsyrO#e1F`!9u^U0`fQCjS*Mr!_ZUkqFJYk5m<3g7E42a$01%+1tD@`T_FPhX!VGPCIo+k2OL_xrujeR-`IO#G?tcg=a_yqV-P{;vvxJY9LHGO$cicAP>B2lPOhy!nF$+h#>5l?5Cy6))F<HP6!C`pw(!!--E-oYzkd^OQ7+)6Se(&G%$ls$+LQG{b>F6GW#W_GI`Ppr%EtMkCGE}CoW+MJLu;l537+|2N;GYnCNZ=IoLvzpW18SuLO*Q9y(w@gyDqcB$FUY10HmEdzHj&2arh9tahAufv2@U*de)XuEHUsc0-y?IyL3N6X%AN=Mo!f*bGiho&DY;o3a0dDq>@DYmhejzG;BXCn>;%S&nX|TP`a_H+mVh=o4A<KcS_ybR9rQyfKgtPRCLH%R~KP5f*$ssMt#>O)VsIR@TEUB(?RAkk!g^{SQ#VR3j<5QgxpPNECT<CyAe96c=uM_dVtju|o&OE7rcB;0N$y14yZ(6-wRARX`!s6S8HngdGT(+X)&RoxNe|lR@_9!PHUik~7aQrtOg+p`ky!!(f{gMoUn`-SA8z9Lb(JLG2B4>I`<xmnwz%t$3K{xB6a5-CQaApp=*OZb({p%nw(YC!FH`ERrXdQ*I^&4#*EYFT>E0-0=IUFW=GWoqfO_BoHax~hV`LvxF?m&O#pRe<VW|?XS-f6e85ExDngobtoOri2}j~R@I%*DYl7h7ud@4#Hlg9aVtbX@q;IrbGWN>-y(19zdqC_VB`MwPgatCBE)J*;-7fY2$SdpMG4y&h_nbM4Vr77Z)Gi#!DOVo|$p${}U_P!&nes770>kUT;E{PVy6{U0bRWIz")))

if __name__=='__main__':
 for j,nc,nb,remaining in [(2,74,24,22),(3,17,2,8)]:
  c=cores(j,0);assert len(c)==nc;rec=RECORDS[str(j)]
  out={};bad=0
  for n,E in enumerate(c):
   if str(n)not in rec:
    assert exact(E,j,0,None)=='core';bad+=1;continue
   got=profile(E,rec[str(n)],j)
   if got:out[n]=len(got)
  assert bad==nb and len(out)==remaining
  print('PASS:',j,'cores',nc,'immediate',bad,'additional excluded',nc-bad-len(out),'residual profiles',sum(out.values()),out)

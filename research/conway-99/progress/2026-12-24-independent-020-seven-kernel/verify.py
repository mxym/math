
from itertools import combinations as C,permutations as P,product
from functools import cache
from collections import Counter
import sys
m0=[53,77,83,106,154,166,169,212];X=tuple(tuple(t>>j&1 for j in range(8)) for t in m0)
def ids(z):
 while z:
  s=z&-z;yield s.bit_length()-1;z-=s
mask=lambda it:sum(1<<i for i in it)
def ren(v,p):return mask(i for i,j in enumerate(p)if v>>j&1)
@cache
def shuff(rows,c):
 best=None;maps=[]
 for h in P(range(c)):
  vals=tuple(ren(v,h)for v in rows);kk=tuple(sorted(vals))
  if best is None or kk<best:best=kk;maps=[]
  if best!=kk:continue
  for g in P(range(len(rows))):
   if tuple(vals[k]for k in g)==kk:maps.append((g,h))
 return best,tuple(maps)
@cache
def kernel(N,K):
 rows=tuple(mask(i for i,j in enumerate(K)if X[k][j])for k in N)
 deg=[u.bit_count()for u in rows]+[sum(X[k][j]for k in N)for j in K]
 co=sum((4-d)*(3-d)//2 for d in deg)
 return co,shuff(rows,len(K))
def pat0():
 d=Counter()
 for sp in (2,3):
  for N in C(range(8),sp):
   for K in C(range(8),6-sp):
    co,(p,rr)=kernel(N,K)
    if co<=30:d[co,p]+=1
 return sorted(d)
pats=pat0();print('all C8 root patterns by normalized positive/negative ',pats,flush=True)
@cache
def rcodes(p):
 return tuple(ren(i,p)for i in range(256))
def opt(S,I):
 sp=len(S);sn=6-sp;a=8-sp;b=8-sn
 mats=set();n=0
 for N in C(range(8),sp):
  for K in C(range(8),sn):
   co,(pp,pairmap)=kernel(N,K)
   if co!=I or pp!=S:continue
   CP=tuple(j for j in range(8)if j not in K);RP=tuple(i for i in range(8)if i not in N)
   for nn,kk in pairmap:
    n+=1;rows=tuple(N[i]for i in nn)+RP
    best=None;first=tuple(K[j]for j in kk)
    for last in P(CP):
     bits=rcodes(first+last)
     v=tuple(bits[m0[i]]for i in rows);k=v[:sp]+tuple(sorted(v[sp:]))
     if best is None or k<best:best=k
    mats.add(best)
 return n,sorted(mats)
def go(idx):
 cost,S=pats[idx];sp=len(S);sn=6-sp;a=8-sp;b=8-sn;nr,mats=opt(S,cost)
 print('start',idx,(cost,S),nr,len(mats),flush=True)
 Fp=tuple(range(6,6+a));Fn=tuple(range(6+a,16));Hp=tuple(range(16,16+a));Hn=tuple(range(16+a,26));J=(1<<6)-1
 def embed(m,side):
  R=tuple(range(sp))+(Fp if not side else Hp);C0=tuple(range(sp,6))+(Fn if not side else Hn);E=[0]*26
  for l,i in enumerate(R):
   E[i]|=mask(C0[j]for j in ids(m[l]))
   for j in ids(m[l]):E[C0[j]]|=1<<i
  return E
 def bad(E):
  for i in range(26):
   for j in range(i):
    if (E[i]&E[j]).bit_count()>2-(E[i]>>j&1):return True
  return False
 @cache
 def matrices(rr,cc):
  p=len(rr);n=len(cc);good=[]
  def f(i,vv,rows):
   if i==p:
    if not any(vv):good.append(tuple(rows))
    return
   for ar in C([j for j in range(n)if vv[j]],rr[i]):
    z=vv.copy()
    for j in ar:z[j]-=1
    f(i+1,z,rows+[ar])
  f(0,list(cc),[]);return good
 def seen(E0,I,K,R,C0):
  S0=[]
  for ma in matrices(R,C0):
   E=[0]*26
   for i,ss in enumerate(ma):
    for j in ss:E[I[i]]|=1<<K[j];E[K[j]]|=1<<I[i]
   if not bad([z|t for z,t in zip(E,E0)]):S0.append(E)
  return S0
 def gen(m,n,eD):
  E0=tuple(i|j for i,j in zip(embed(m,0),embed(n,1)))
  if bad(E0):return
  ks=[(E0[i]&J).bit_count()for i in range(26)]
  if max(ks[6:])>2:return
  par=product(Fp,Hn,Fn,Hp)if eD==1 else[(-1,)*4]
  for x,y,u,v in par:
   E=E0 if not eD else list(E0);k=ks.copy()
   if eD:
    for i,j in [(x,y),(u,v)]:E[i]|=1<<j;E[j]|=1<<i;k[i]+=1;k[j]+=1
    if max(k[6:])>2 or bad(E):continue
   reject=False
   for block in (Fp+Fn,Hp+Hn):
    hi=mask(i for i in block if k[i]==2)
    if any(E[i]&hi for i in ids(hi)):
     reject=True;break
   if reject:continue
   groups=[]
   for AA,BB in [(Fp,Hp),(Fn,Hn)]:
    gg=seen(E,AA,BB,tuple(k[i]for i in AA),tuple(k[j]for j in BB))
    if not gg:break
    groups.append(gg)
   if len(groups)<2:continue
   for f,h in product(*groups):
    ed=tuple(u|v|w for u,v,w in zip(E,f,h))
    if not bad(ed):yield ed
 out=[]
 for i,m in enumerate(mats):
  for j,h in enumerate(mats[i:],i):
   for E in gen(m,h,int(sys.argv[2])):out.append((i,j,E))
 print('pattern',idx,'cost',cost,'signed',sp,sn,'mats',len(mats),'true mothers',len(out),flush=True)
 return out


# Canonical colored graph word; individualize a tie and refine exhaustively.
def canon(E,sp):
 a=8-sp;sn=6-sp;groups=(tuple(range(sp)),tuple(range(sp,6)),tuple(range(6,6+a)),tuple(range(6+a,16)),tuple(range(16,16+a)),tuple(range(16+a,26)))
 def atom(G):
  while True:
   H=[];bs=[mask(x)for x in G]
   for g in G:
    if len(g)==1:H.append(g);continue
    t={}
    for v in g:t.setdefault(tuple((b&E[v]).bit_count()for b in bs),[]).append(v)
    H.extend(tuple(t[k])for k in sorted(t))
   if len(H)==len(G):break
   G=tuple(H)
  if len(G)==26:
   p=tuple(x[0]for x in G)
   return tuple(ren(E[v],p)for v in p),p
  i=min((i for i in range(len(G)) if len(G[i])>1),key=lambda j:len(G[j]))
  return min(atom(G[:i]+((v,),tuple(w for w in G[i] if w!=v))+G[i+1:]) for v in G[i])
 a0=[]
 for arr in ((0,1,2,3,4,5),(0,1,4,5,2,3),(1,0,3,2,5,4),(1,0,5,4,3,2)):
  # all nonempty current mothers balanced 3+3; general unbalanced orientations should keep split consistent.
  if sp!=sn and arr[0]!=0:continue
  k,p=atom(tuple(groups[i]for i in arr))
  a0.append(k)
 return min(a0)


from math import comb
import base64,zlib,json
unpack=lambda x:json.loads(zlib.decompress(base64.b85decode(x)))
ps=[(i,j)for j in range(26)for i in range(j+1)];rm=[1<<i|1<<j for i,j in ps]
@cache
def extwords():
 @cache
 def cc(n,k):return tuple(mask(a)for a in C(range(n),k))
 V=[];ts=[]
 for i,j in product(range(3),repeat=2):
  for t,u in product(range(max(i,j),3),repeat=2):
   for x in product(*(cc(n,k)for n,k in zip((3,3,5,5,5,5),(i,j,t-i,t-j,u-i,u-j)))):
    V.append(sum(v<<sh for v,sh in zip(x,(0,3,6,11,16,21))));ts.append((t,u))
 n=len(V);sz=(n+7)//8;B=[bytearray(sz)for i in range(26)];flags=[[bytearray(sz)for t in range(3)]for s in (0,1)]
 for k,v in enumerate(V):
  j=k//8;u=1<<(k%8)
  for i in ids(v):B[i][j]|=u
  for s in (0,1):flags[s][ts[k][s]][j]|=u
 b=tuple(int.from_bytes(i,'little')for i in B);h=tuple(tuple(int.from_bytes(m,'little')for m in g)for g in flags)
 return V,ts,b,h
def prep(E):
 V,T,B,H=extwords();n=len(V);ava=(1<<n)-1;rhs=[];extra=[]
 for i,j in ps:
  v=14-E[i].bit_count()if i==j else 2-(E[i]>>j&1)-(E[i]&E[j]).bit_count();assert v>=0
  rhs.append(v)
  if not v:ava&=~(B[i]&B[j])
 for i in range(26):
  ge1=ge2=ge3=0
  for j in ids(E[i]):
   u=B[j];ge3|=ge2&u;ge2|=ge1&u;ge1|=u
  ava&=~(ge3|ge2&B[i])
 for s,(r,o)in enumerate(((6,16),(16,6))):
  P=7|mask(range(r,r+5));N=56|mask(range(r+5,r+10));h=[(E[i]&P).bit_count()for i in range(o,o+10)]
  assert h==[(E[i]&N).bit_count()for i in range(o,o+10)]
  high=mask(i for i,k in enumerate(h,o)if k==2);zero=mask(i for i,k in enumerate(h,o)if not k)
  for i in ids(high):
   assert not E[i]&high;ava&=~(H[s][2]&B[i])
  rem=zero
  while rem:
   bag=rem&-rem;front=bag
   while front:
    i=(front&-front).bit_length()-1;front^=1<<i;le=E[i]&zero&~bag;bag|=le;front|=le
   rem&=~bag
   if sum((E[i]&bag).bit_count()for i in ids(bag))!=2*(bag.bit_count()-1):return None
   for i,j in C(ids(bag),2):ava&=~(H[s][0]&B[i]&B[j])
  for t,tot in ((0,11),(2,8)):
   extra.append((s,t,None));rhs.append(tot-h.count(t))
  for i,t in enumerate(h,o):
   extra.append((s,None,i));rhs.append(3*t-2-(E[i]&zero).bit_count()+(E[i]&high).bit_count())
 return [(V[j],*T[j])for j in ids(ava)],rhs,extra
def check(d,r):
 tag,p=r
 if tag=='forest':assert d is None;return
 words,ba,extra=d
 if tag=='words0':assert not words;return
 assert words
 if tag=='tri':
  more=[mask(a)for a in C(range(26),3)]
  more=[vv for vv in more if any(z&vv==vv for z,_,_ in words)]
  off=len(ba);ba=ba+[1]*len(more)
 else:more=[];off=len(ba)
 if tag=='direct':p={abs(p)-1:(1 if p>0 else -1)}
 else:assert tag in ('cut','tri')
 pp=[(int(j),v)for j,v in p.items()];assert all(0<=j<len(ba)and isinstance(w,int)and(j<off or w>=0)for j,w in pp)
 sig=[];ex=[]
 for j,w in pp:
  if j<len(ps):sig.append((rm[j],w))
  elif j>=off:sig.append((more[j-off],w))
  else:ex.append((*extra[j-len(ps)],w))
 def price(word):
  z,t,h=word;hs=(t,h);v=sum(w for m,w in sig if z&m==m)
  for s,k,i,w in ex:
   if i is None:v+=w*(hs[s]==k)
   else:v+=w*((z>>i)&1)*((hs[s]==0)-(hs[s]==2))
  return v
 gap=73*min(map(price,words))-sum(w*ba[j]for j,w in pp)
 assert gap>0,(tag,gap)
def getdecks(words,E,s):
 g=6+10*s;pp=tuple(range(3))+tuple(range(g,g+5));nn=tuple(range(3,6))+tuple(range(g+5,g+10));old=mask(pp+nn)
 def deficit(P):
  po=[]
  for i,j in C(P,2):
   u=2-(E[i]&E[j]).bit_count();assert u in (0,1)
   if u:po.append(mask((i,j)))
  return set(po)
 po,no=deficit(pp),deficit(nn);assert len(po)==len(no)
 need={mask((i,j)):2-(E[i]>>j&1)-(E[i]&E[j]).bit_count()for i in pp for j in nn}
 vs={z&old for z,t,h in words if (t,h)[s]==2}
 lss={p:[(n,p|n,[mask((i,j))for i in ids(p)for j in ids(n)])for n in sorted(no)if (p|n)in vs]for p in po}
 P0=sorted(po,key=lambda p:(len(lss[p]),p));out=[]
 def rec(k,used,rem,ww):
  if k==len(P0):out.append(frozenset(ww));return
  for n,w,bb in lss[P0[k]]:
   if n in used or any(not rem[b]for b in bb):continue
   dd=rem.copy()
   for b in bb:dd[b]-=1
   rec(k+1,used|{n},dd,ww+[w])
 rec(0,set(),need,[]);return old,out
def repair(E,d,rr):
 k,s,pr,second=rr;w,b,ex=d;decks=[getdecks(w,E,j)for j in (0,1)];assert s==min(range(2),key=lambda j:len(decks[j][1]))
 def filt(w,s,i):
  mm,dd=decks[s];D=dd[i]
  return [row for row in w if row[1+s]!=2 or row[0]&mm in D]
 assert len(pr)==len(decks[s][1]);later=dict(second)
 for i,r in enumerate(pr):
  q=filt(w,s,i)
  if r[0]!='hold':check((q,b,ex),r);continue
  assert len(q)==r[1] and len(later[i])==len(decks[1-s][1])
  for j,rx in enumerate(later[i]):check((filt(q,1-s,j),b,ex),rx)

PACS={"1":"c-rk*OOx9m4E`@UXJ-)NxqoG6Pum`P?X;&(|9fqa2w;Ol?4+5UJsAS%@k!`G-ri2%e*FCY@#}Pcktp8Jy?Hs+w!eFH-k(;xL8u+4YthBsru&p0qy05~n(4>yY5eD;;q(gU6QDZ1zDxtuIQ{T9+kpaU2~60FR#aO+Lfj%f@Dj5_t@543jt_v9(?Cuqt!)tn=}1Nr1U$3597@`uas@xg&&-UZ57Z>u_|-IblUCC@3ewW(Y2KqPCvnuQb3A7veMJnF3S^9pKO0A1AD3sn_4L88%c?-b>bPlEYx;QF3j)F%L}UfPKuAIlkOzwF2+Hul@_=AulbfhGkPHbS@KN-DRDhX<4j6?mDI4q^zLLP>@2m+<1GX75KB$tXk<6$Gak4}}UXh<+&jOm|0!;%c77o$#{@JsFH6jF_5Spn35k>p~XZm~t!a~{+fS(6Sknm9X@m+Z|)MB2=gsA*=z}yr=2z^^RR<L8m(_nAfW5SVx6!L**7lSB7l*Q4l^n5FXOXt%8#!5mR=MDfVg)@{kH)j#@Y@uVkMRj~bUotVP^8v0LF$iGcYh)_u*LLhvZiLEFdp4!nhUE%2NGqPaQJU&1U!tMunk5o?#`Or~CV<Z<faVQkV^H*Edt&P@B)d`$ttlXFL!T$RCMB6XWI+&D2}{lik~v5f2}p%h*KqnsK9_`9I-eZ&!mR*wWq_)IjP=5hnGYb*y~>}t6{u}9kk2?9c&Z7tTl$9XcIQvNSYh+uBpLzytF?VZ(_F?A@U7U+0f##<?zlV$Zxd^NX{qC)&I^GnXtggXu8EeIr+OEBBj`7YY)Qc<xg$tCt=Lj<&(U~9MNmzgIclr)h7w*6LwRh0vlL*&R81PU!^uxVTpT!E*U-n}eT}+DK(f~?Cf#kB)b;tzmMie43Tufo(TguBTn?6WN678Jdt}fx)f%O&;8!+BWvb%`2+QRuhc?9zLYf?9ehGU39^*=tmHz7awPXDDg2t}&oLEqzM?Ogp5}|s{CBwPEheG8=j!4gFD>pbjAuV2|HX}Hz0qGUcagySGLXZR(F8TWuBQSqm-4?go-p<l2ERwL-;<yLC_`I6l=0@Plnl9H*uIO$!drZr`!h46xgW2Hd?2;shOJ>jw_uGWwZci7DvR~h&nYfw9othi{@Pm&KX9PR_dC^HZ4y!hmQ?)<}ylzo`^q3M|Z?pfx;@?@6C@C#1>xi^9TRPY-Pwf}a?KDHv+!N5`nc$M|VWaO*`CmU}Dk>;?T|OuB|8wnzW|>9~cdYk+P1&Mv","2":"c-rk$%?`pK41SlMSwd-nu~%7knmc$kdNRJdLvU`m1uiBUccMREKicq>wuQs-H1uZ>6}nFB?svHTWwft=#zBJuh%GdgH;f(ww`B#}!jdNh9|)@g02N2Wm-uta)G7oVMlPuXIhpN#6xxMPB-i>QOsIG=>g=#DU-FEcIP^<#0MeAq9uc#|X5YIIe{5TdU;o1h)G`%WHj~$7ay{B|iNAdfMVs~q+Uf2Co8$K","3":"c-rk$%?`pK41SlMSwd-nu~%7knmc$kdNRJdLvU`m1uiBUccMREKicq>wuQs-H1uZ>6}nFB?svHTWwft=#zBJuh%GdgH;f(ww`B#}!jdNh9|)@g02N2Wm-uta)G7oVMlPuXIhpN#6xxMPB-i>QOsIG=>g=#DU-FEcIP^<#0MeAq9uc#|X5YIIe{5TdU;o1h)G`%WHj~$7ay{B|iNAdfMVs~q+Uf2Co8$K","4":"c-rk(%WfMn4Ez_LZ9pXT+Wbn8Q&OM>3KS^XQ;~nKNDkNDb-ZyLB<P_hQ6fc=6n92@f4_VD{cE@XvnzFXccA^Ql8=;zK+g~R*`f}Mq2MBFVVb9JKfgQ<<$<W*GJpN-c?Wa*7?0S|x?6IVRo<bYDZxa}omGB)8nG3`=Jk}6=6YUL>C>o>`H5{ILgLgI!P4Z;7@Cnbgw_y1@sW|AWGLzjMO&14qRXX$$x$^2Aa!M9oAz^|dlZ~nxR=w*8IiT~$kq+Pn+?J^14rY8=QmkE(`gaqcH6F_S~lS=AHoft7uWXoMn?Bt=*B1&%T`4e_pr6)nhrWfBK&{;`SZA=fi{%J^^J=u{>>cP7`rd$fk6k}?}~yF4?)q1@))Zt?9(3``sh#@>%IB9LBSZO>h_edfrvxMyF1P^S~P8@Fk-kN#SPWu;os&8in^emMA0#}l*uisVxS2Kfg1KUI5lL|kzK(8r;O7Wr*ZCx%n@CeO1E>lvLC}WG&TFCI>n}z+*UzPHCj9yWwvO(()CMG)2JWo=VW8X#ki$t>^c_@QN(kR%<w68S2U@VJufLpP&7t8M=G`}W9g`&GVqxfSQ+20owNkn>=5AKw+2|<Q@~~2iHgoB`mzhEP*vwN+{K(}q<7P?mkbGW3aTaW7Qw>mMc3AcLC3kC@bikS^eZ^h{nkV08q;}R>UNdiX}IweT5b6JDRKUY`TBLy{S6VF6Ai=ptdq~X3O!BDod}`3maY9#yUiU-C!PDe26RP|0>svUB>~#Iz82j;0Ys;YR;thDaVRW^9@wwopUl#a<{?#I&@8%Bf)3(-TMnwI5DeUU#9R`hR!_a!UPHYO))?dD2TZ{_$|4%$q~NPip4b;ipTN4q_(ew|jEuaDXIyB=&@aN)G<_2^ebYty_UUtQjxLmjg@Q0ipL-mnlS^=okxhk--m$Mt5d2xB))Vf6rV;|um@L8}aq?PllDN<`;fgIGo*B(3ElOtOrXl%nL&u}hg^mD>`E(^m*W?mH4@cUICPcQzYc7Oqjo%8&8o0Grg0)!SJt$097_|`*@4@IriC(o!D8_3Up22GcUxz6br)<S|&83P%JV^UAzW(_BwA&BwCzG;#&P(pEquudATh@#+o1}8ZPv`s5?q7^-(Ay~x^>!9pkMnQ|y=*wxq|eVS<<0IN{sPQ6A=&"}
EX=unpack('c-p;N%dX`}Zv2;8*9DZ!cmGObR^x>Y7%*UrSH}Fi#b5-LI(6F~!*DmyP?k<g$_E*YVDkR{dnwn?>*w#k|M=^F{O!lj|NK$ckKew^&mV2Xbv9o4Z?nlpXHOgD$8Ua}7q1rAHF2%D|M$QA%x{#t!}1P4ezS3Rxc}MiFW#3g|2IC}?kBt7S@)gcZ@6y^|MvZ)f1&!d^4fU6<HZ=OUopacH#WYouDHJ%x~=HF@VWcC;@5rQ_U5<Bb;a-H@_F{VQ3_sHd>;6v#0!fVd)VNYi%-(K)Qi`9DC4>tn65w6d=j{`;w_`cY|9w2KxHg`XzGiYF&Z=8yNZ9&pW?KN&&#izPuV?sVq$m0d}2OY^NIOT%qqIX9{2mpR!fY<YJA5khhi-zWS9rK`1rrf+%&jf)+^sUVi2&E>W_{5rSTV^_4Y=rn2md-zR(v2<Uh?=c=LUaZ!V6)ZOz}ZTm0K6>#wgqHy=~IuqEAFlTX)c$BSzz`q8&CZuJ;xEiv<2mL9W9tr`QWwey;<ZrrKbXq&amzH4tBQ;#jGee+v`%UuWexB9Z6uNwny#PYza{MoRC)4gIxZug<fhT*1FdV@Y(=%U{_byZ`1>)lwN!T}bJ@8#ux3X<IKn*N6S1v3yOmblRWh%L272j8c8LJc7Zd*hHZ!kz#yGXQ3C=ri!8X$A+bwCKI!?TZcuN4x*M*C&8nK3<@J8=gC7sRxuyK}l}f)TT{B3SM(!3i_rmmPS};`gUjEuGhKE`E}5_06UAQ<Hi`MvxqvvnklRSl+cjNmUER&mjb#ttOdFR&LmV^^fD`Q7&H2|_3tpq7Yo=k1vzLCIs<wFR|Gw7OTM*%BY>p`N9@26G#CSbC(($#G)K`Q8w9clXl)ZMUziiPLaV#Nd;)vCp@<RQ1H9q;174=k#T&K0!6kP$Fa@nQr~pH{-sn3V&{1L-FHpga%^SWl=t_jGzB1o~3a?ublAzK%8$be@%gfK{)<D#Rj@L){uD0GEBM$hWN_gQpf~$WH1rBkHgcw!?K{>Qaz|rg~p^^dNyD|DN)n9QNWgt%td~vh^{!C54I0L`qL;0#fVQS21$BYK?Wyj10@nr{J838XN(4`Vx2I<P+GK^dXBd84Vld6Ro!jP&JvV;sH5Bb_e1n)D9eSGYqAw$bJxQw{2ctT?<+tg^7Cjr7lKQ<k{(&4N2!n7Hi?(J_eN3)W|!sy+DVQP>?RI&*CTTe_*Jv_V8k^Su}W@B1F>^-iXH(&%?Zad_y?k9!o2L>?cq(cr_X*h#%vC_phJ#2g%C;!0cKf<P4!^`Rmqq~e=wv4qex%P*(E6k3{FslxK9A_Q*D+4WX>;8x}TKu|$gww&!U|)OXboSDGs)Y|svUs~VL;nGeT`DJwpB(cPYH<Uv8xeDREQ5FOArA%HTg&|L0AyRd-R~goBBD7C7lqxr<sxyb#fu`mUJS3%xL>(I)r)##k?{sM(&fhQpd7z-HSRI_*h`;`*h4=JjRcGy<Hg+Z%9%e-4%27v&->)RdeVLG;|meDIwuZ6)5-jumxLvBYJh0WGhj13J4M(Tu|2L9zC7Zz;a03av_hx*cA@-`ne8F1fcLm{*iN9m+>}~=*uA=Y1nniP$`DKNIdDU`zIPvk=G$eyolZZ;FOs26N`?sj{^g!g-=A|M!$-o((4CtPxWI@PHxYOdv)Na+a;3Dy!2*2KB9?^qu=rv?i#t+K0)H>$Na&J#^t)#8xfbO}(u7N~vx_g_1t1LYNp`NBAV4V^lMO&Bo^LX@fGphWVkOQY;<wE^;11EE4OiJPBncXz5tl?sxlRZnt08q;;<CKD7h{zj$BTgGB9p&kML>>Qa|GGTGX}oh(;>z^btv36x56GgdhoMD@BqwlHVMpW3cfc{CdS-G7$5^i-`HuzczOU%otpu83VB+l3bqk)tX5(U23fGt!-zU~NAP|;0avR4boVG<l(HW!@T&xf*V|_23WJ@3t0}me{fY9OcvX;9a0?iVfOSu<NG||0<dnhdtWAmsEM9?IjzYH3(I{#JPlc9nkdUY-0fBBT0czwKz9s#kXC4p$fj4Rp19u|^avXp`D3Obx4LpnoR_rH%a25h#*+s;pU^^gQn&P7sq2eScwnMx~y_B)3UcUUZfsa%8SSRr@9)O~m35_#3j{g{nv<oHiXcG=T+hw_3rtPw4yMh??B?Z))aCM3-O=BA7UIYOv-qLe9gAbI1)VhhO9VB6>F}1D83E-;$+%9f!-2|`j;Yp+*!N7>8EEfnn{G+*HrVR@sg8pl1V*$JP6{s68iT#ucGo*k9MOO(ZfeJI*f?w=D(?M+sfaf3rfAuK{2I>f+0LASR7LP6#ICrLm0GXBB9-s@vs<MgDa3D_D*h~<?>Z`}U+6BqYDlz%1_7rwdc2lDRzWKD7Izr3x*Gj}8d^d@|(TLv@-H__+5`<V;U^%*Z1VuMQP;?8LR_kXfrUjCV7jETp$p$MSyAZJ@j{=ojV6uq?rqGM%On4^syZ`C(+i$~ZjcFE3;zyR3&{_nf-)F*%60u$nn{GnRM%=Un%Y-?CkWi*61tLBr3^73iQ6Syi<m7a5qgzYv*hzv0pByAz$Pj-d=~DHW+)Z?bX$=#rNm7$cM*PL(HgcNGpqf&nbc813ml!gcv~m&3Yo-~R(wekE6NM0iNCNSaNmAs@KT0*(V@O3Q{|MlPVcR0dUl_7Wn93_LDl6bdL{dzcpJ^&$dLipQcTQQ*iweqUgO!>KRLn9%oNk}=Oa3iS7QdncmOnig^OAf)fZ_DwWFYar8U0j&I}krqaIYd>{X^_Q+BH$K9%R$^%$QDv8eFOA;xk(!<k5KL5OhsvGGGK?Rv*evoEzR=+o#6El*%Jff(_y4PB{=OD=sv}gz!=~nu$CKSV5uQ`%2bxk@T2^-=q8D)~WmAP7YwDnth}nf}ihE2)xL|>WiWJuSG!0a~^EvWjgw4p*iegpF*VoefK4S_w^_|Wn_K3gT)}kSIMMQ#wKNKQpP4_%%h?$k^*KT0X1}I6wwD#%s3C|!Z&>6CD`JXQp6@jY*NI4y{hC7ZctF4N=|YJ30|nex46SJ_j8<7q~A=98s8<!xWppzfQhXhdK);}b=33~x0ciykR)0|YOYe}bzbEcAR3?<6w-k*{VnpEWZNZe$85-l$io}K2vXcdqp0EFcYU7hJ|w`F0tN@c!-&R!*qP`X*OT%3o(0%D|3yRxvabUJ?Z9+|trTEI`s+xTl`5XlPW-e#VgYsp2u5m(Bgr7DAfxgT0PEz|(%YqQ<m>6`>EBA|kXM-8-E_2a5(|ruzKKPn3tCEs4`$Jl)E~@YGcH^_e0YL>d(QnDjn*;`Awz9qyRtnUbLt$TeaiyK3ZL*#z5omR`(JJg^Z%XvmZMg|G^C)3>ofS}0chs^_oa1U-0t<8^gcvU%Nm7JWx|aIisT(Qf&rslN2b9yT!9Z^%>qRx(IoSHQxGzFX0}SEHVerMQk;W7W3R@MdEg0uBpYbqkk$|~kxY=^Bdvg50r6Mzp3Z={ltrkY<q60Gz;xzOr{FVRTxRqbl}Cz;=aENBvn!%aRy*W&&3zdDRQ?iumTE8-bK7u%y&3UvVv9f*S<b0rN%z|R=_treUd&p0+=C*&!o!*1lz?Ays;Lu6V*rF=4FWWh!s{$DZgn-b&bM7k6~?$sVTR0ZdOqz1u2?&BmtTr|$f!;(NQAwjV7D0TiV~Kv;I;Ck(!r^}4=-ETafCEjHgwZUrr)H9D-w}B&aFzFhYGkp!xx?^JfUXry2yhUV-{3u5aFFMswqe<B1XRynyw5@SLPiLwMyKmI$f#PCy!m>&ynk;W_e_)sUYB@PPN0UM|>YnJl+R(gP61E!51rxT-6i1SD=4*u4;_DvEyh@CcAZ*x6i{oWAtit?W{R6MK7t_M*nVd?;*9Dytm2U2i<)zzA3B?`ZzqVbDIJ~ktTD1Gt~tkzc$rLB~*d0c>stv?RI!&QTQ5}TQhnk5=*EHSaL`BB?auuE74FiG#>dieKLqAJyF4~4*Flc&f~+TXIT9ZZrF}8q^UXv)P$rH4mn}^-lFe~U(O0FJx_@$bPh6^o>vF;qmCYpyb-QdRXCt>BI8mc>)%8V$FD91?^`^j+=oCnDRlcqqF4FZV0viKw-$r)yW%KEN%0$RIuyD+VwH+iXZZ)oOZ{HMf6AlV$x@Q+1xeY`zZAKMdU6SqD|o|Xgi7;}2L)H?Cs*hUHT-nZx05@BMJw_YTDD~jIry0McX>e+tdMq?M32(4MW<Y^GuoybgEy$;e@Xc;RWXy%vBPTb(_K-#Bjv-<JgJ}SqZ~pUI`bPBIbKonqA*!en8>MB2@qyRGVxK>;}2<~ZeVJkc4i?j>;Z4C3>W63R)l#VPW3RWw2v2MRPIixI?J82gF%10L7zoyxe>YEU5og+yl0ZAe4ivzZs?c1*#8R&&dLwkFO!Ao<zHI<9%}A!^H&KE1L;wVNI7&Uy>^s1^mnO)Zysqeq+SF#Rb*|3w`9S_su#(-cErOb5Ev)fRmFr9S5v`E%Dm1i3tW6QRp}ruuIYfE>Ms^s1u#K@87$A*qcRVm$zse1o-ywz&}CGt=h3@tQKd7F-lOpDEJ+(GdLg=J$;ZoTtD>8%wi7;};aMxU+EG8#72}%NrSL=%F0&<2PpYAY#jm4!w4C|UMpxLM__5^^oA_~@o8)PUyrh0A&H7ZdNJ!d#2}u@A!LnJpqO*$1$TeuggT<jNK38E1p+$)aB`+&uR;5ZC%16`}QEMNxtg$P@1+oq3(3I3jLmaHtVu=<@#tMtY7`;|XCvT|E%N=La+#Z!A7ADeFWpINEXfyAJnk{x{QU7L5M$#sKSh~T*3^K-Ak1xf-q0m=Paz^VuO;r4=l64IlBp%%CxWiw<>W0GCR@gG~t3f)Yql`g&RQ|1=EUVhVt}4S<l^JdtAFh0q(;#Fks}W~r|NL+N`cFT8*4f<}e?LvJjT1pKNPM2Oo#oxp^B4Sn7#L5zzpJ$TKYiw@G<%ht{evU<+rR&d;unt@EK9h>B4-qq;Up1o)59%QQOP_D(kfvclSM&Osmw{2d9p2Z*va=SCU^076B27(V$B<Jou_CD@~m}wGqNJ3$gNdq#N(JQ;T2hwq9<R$ChjO106&jg94s7uGxBU5J8bgRsI0_c!&c5wrw(Ya_^@OVRD>gZYiS%S<s5*iYP--sPFqz>HiRFhzbF}5EwNP>VVPH{6mnHj%*3sVP8h6wzzY`1bdC(9*{qSsLNY-Qy5{PcRxeO!=#*iJXm3Tvts_;{K14$fivotNpcvMv&!*%9*bGIxA=ojMAdGziP*GwY=Tuouu#`w084FF44&AHH7An_@)dh@)RfuHC8u5Z|nOZqvDt_C%gB3{Py>%GaDFM3*#Bs+ltmCh>?pIF`z7dT+DYFM~czlB;?Z3g2>;2avstgcgCutJV+8;%(M%_Vf^yj?!f1Z`~B<ElIt&Ho>XJnD%$l3^dO2x~IZnO{dVj1kCgaJ%;9(uI$WO#OBjHra=A?K%Lc#bv`W0V6rPdV&4?MMhx$+!@xlJvfcC6*nh9LZGbOJ~<(C&r_<kAeybZtc-2+sYxpO@F;crK@=KCN6nWVh5FOS%9iy49VtR`Nv0kWL!s?h9ITBL_9N6S+_Bt`VGs!RbdfT5#AKyjo9~FRnknkIB#(|UMD#E+XkK7?1OuoK;~11+INy&wHU0vsMJf3mS^hipysS5Az_UYrb4=;!=b9`rIfnkf5|s=<fv>Doje~PA4%Gy49p|N?MzerBUA?e{TETmEC2');XS={q[0]:q for q in EX}
# sign-reversal/template identity
tr=tuple(mask(i for i in range(8) if X[i][j])for j in range(8));assert any(sorted(ren(v,q)for v in tr)==sorted(m0) for q in P(range(8)))
sys.argv=['verify','all','0'];assert len(pats)==39 and pats[0]==(4,(3,5,7))
for idx in range(1,len(pats)):
 out=go(idx);ex=[0,3924,159,159,279][idx]if idx<=4 else 0;assert len(out)==ex
 if idx>4:continue
 canonE=sorted({canon(E,len(pats[idx][1]))for _,_,E in out});rs=unpack(PACS[str(idx)]);assert len(canonE)==len(rs)==[0,357,95,95,142][idx]
 for i,(E,r)in enumerate(zip(canonE,rs)):
  d=prep(E)
  if r[0]=='hold':assert idx==4 and i in XS and len(d[0])==r[1];repair(E,d,XS[i])
  else:check(d,r)
 print('PASS complete actual source-board class',idx,len(out),len(canonE),flush=True)
print('PASS every independent non-J7 decomposed ordinary 020 excluded; no rank or auxiliary absence.')

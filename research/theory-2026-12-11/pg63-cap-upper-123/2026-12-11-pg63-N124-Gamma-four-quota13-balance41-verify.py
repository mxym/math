#!/usr/bin/env python3
"""Integer certificate for the PG(6,3) bound 134. Python 3.10+, stdlib.
External geometric theorems are enumerated in the accompanying proof.
Do not run with -O: successful replay checks exact assertions.
"""
from itertools import product, combinations, combinations_with_replacement
from math import comb
from collections import Counter
from functools import lru_cache

n = 135
V = list(product(range(3), repeat=5))
S6 = list(product(range(3), repeat=6))
def scale(a, u): return tuple(a*x % 3 for x in u)
def add(u, v, a=1): return tuple((x+a*y) % 3 for x,y in zip(u,v))
def dot(u, v): return sum(x*y for x,y in zip(u,v)) % 3
def norm(u): return scale(next(x for x in u if x), u)
def projective(s): return [a for a in s if any(a) and next(x for x in a if x)==1]
def cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(
        norm(add(a,b,s)) in Z for a,b in combinations(X,2) for s in (1,2))
def affine_cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(scale(2,add(a,b)) in Z for a,b in combinations(X,2))
def rank3(rows):
    A=[list(v) for v in rows]; k=0
    for j in range(len(A[0])):
        r=next((l for l in range(k,len(A)) if A[l][j]),None)
        if r is None: continue
        A[r],A[k]=A[k],A[r]
        A[k]=scale(A[k][j],A[k])
        for l in range(k+1,len(A)):
            if A[l][j]: A[l]=add(A[l],A[k],-A[l][j])
        k+=1
    return k
def quadratic_rows(X):
    return [tuple(a[i]*a[j]%3 for i in range(5) for j in range(i,5)) for a in X]
T=set("123 124 245 345 135 146 156 236 256 346".split())
def supp(a):return ''.join(str(i+1) for i,x in enumerate(a) if x)
P6=projective(S6)
Hill=[a for a in P6 if supp(a) in T or all(a) and a.count(1)%2==0]
assert len(Hill)==56 and cap(Hill) and all(dot(a,a)==0 for a in Hill)


# Normalize a quadric with the literal q restriction; V coordinates omit p's first nonzero index.
def model(p):
 j=next(i for i,a in enumerate(p) if a)
 strip=lambda a:a[:j]+a[j+1:]
 ins=lambda y,t:y[:j]+((t-dot(p[:j]+p[j+1:],y))%3,)+y[j:]
 X=sorted({norm(strip(a)) for a in Hill if not dot(p,a)})
 A=sorted({strip(scale(dot(p,a),a)) for a in Hill if dot(p,a)})
 U=sorted(u for u in V if not dot(ins(u,1),ins(u,1)))
 assert len(X)==20 and len(A)==36 and set(A)<=set(U)
 return X,A,U
def bits(s):
 while s:
  b=s&-s;s^=b
  yield b.bit_length()-1


from itertools import permutations
import random
X,A,_=model((0,0,0,1,1,1));IV={a:i for i,a in enumerate(V)}
maps=set()
for p in permutations(range(5)):
 def f(v):return tuple(v[j] for j in p)
 for s in product((1,2),repeat=5):
  q=lambda v:tuple(z*w%3 for z,w in zip(f(v),s))
  if {q(v) for v in A}!=set(A):continue
  if {norm(q(x)) for x in X}!=set(X):continue
  maps.add(tuple(IV[q(v)] for v in V))
print('affine linear maps',len(maps),flush=True)
W=set();orb=[]
for u,v in product(range(243),repeat=2):
 if (u,v) in W:continue
 O={(z[u],z[v]) for z in maps}
 assert (u,v) in O and not W&O
 W|=O;orb.append((u,v,len(O)))
assert len(W)==243**2
print('pair-shift orbits',len(orb),flush=True)
D=[{s:[] for s in product((1,2),repeat=2)} for _ in V]
for i,a in enumerate(A):
 for j,b in enumerate(A):
  for k,c in enumerate(A):
   for u,v in product((1,2),repeat=2):
    z=IV[add(add(a,b,u),c,v)]
    D[z][u,v].append((i,j,k))
r=random.Random(20261211)
import sys
g=39
weights={tuple(map(int,e[1:5])):(int(e[5]),e[6]) for e in [["CERT39","0","0","1","2","2832","0102050t06130g030j030y0o0z0v130f140i160517051b0l1n0a1u0j240w250j2a152c022l082m0d2p03330c350z3t0p3u083v053z0e40054217450l480d4b0j4k0p4v0c540b560o5f055g0b5h035k0c5n0o5r085z0867056c0f6d076g026k076n0y6q0p6y0w6z0t750b7b047t0l7w0d7z0v850g880p8j0c8m0o960t9c099d0y9j0d9m0a9s0x9v0e9y0ia00jaf12ah01an0mas1jb20eb40fb905ba0jbh12bm08bn03bv0jbx02ca0ecf08cg0lcj03cl08cp12cu0id912dh1rdm0qdq0pem0det0uev03ew0ef01rf10of21jf31mf41rf506f619f70uf812f90ofb1pfc1efd0pfe16ff1dfg18fh1mfj0tfk06fl1jfm0kfo1rfp0nfq02fr0yfs07ft1ofw0ify16"],["CERT39","0","0","2","2","2834","0013011f031b0414051f061r0710080e0a120b130c190e0s0g1r0i010j1e0k0o0l130m0z0n070o1r0q1r0r170s0h0t030u1b0w0v0y1r0z1g1p081q081t091u0e2a0z2d0v2f012h0i2r0i2w0d2x0c300m310s350d3e103j0o3u033v083w0c4d0k4n074q0r4s0i4t024v0c4x0g540o560k570j5c0v5h0n5k025l0l5n0g5u095z02610o6g0c6n0w6q0r6r036z0b7004750n7b0c7p0r7q187r057z0o800g820m89098c0i8h0r8i0z8w0c920v9b029h0c9j0g9n0w9s0a9y17a009aa13b00cbh03bk0ebl0vbq0obv0gc00oca07ce01cf0pch10cq06d006d50ddc13dn0bdq0sdx0ze110ed0hem1aeq10et0bev0cf308fc0vfh0nfj0hfy0b"],["CERT39","0","1","2","2","2843","001r010j02120306040q051r061r071i091k0a1j0b0q0c0o0d1e0e020g1e0h0z0i150j1r0k060l1h0n120o060q0s0r1k0t0c0u0p0w0d0x0k0y1q0z131418160q1b0v1p021q071u012a112d132k0e2u082z0132023307350d3j1f3n013r0e3v0m3z09450p4n1d4r034t0l4w12540a560d580f5c0j5g0n5h0d5n015z0o6e056g0j6h016z0g700l7b0x7c0s7i077m087o057q077s067t0j7w01800d890k8a018c068f178i078j068l0a8m078w069109960g9d1e9j049k029n0k9v179w0za007a70ea803aa0naj0oal0vaq06b00ub20bb91lbo01bq08c101cb11cf1lcj0sck0gcl0jcv07dh1ldn0adv0gdx1be10pea0zed05ek0wew01f313fb0pfh07fj0efr01"],["CERT39","0","9","2","2","2841","010f0218031r041r051r060m070r080f09130a120b140c0f0d0d0f0t0g180h0h0j1i0k100l0t0m090n1r0o060p0f0q1m0r140s1r0u1m0v090w130y160z0q11091b0c1p0j230d240q2d0o2m0k2z0z321a35043e0j3i013m0r3n0j3v093z0c400c4209481i4h0i4k0d4n1c5409560l58075c055l105n0h5y0a5z0r691i6c0c6g0n6n0j700m740q75097b087i057m0n7p087q057w097x0b7z0m820w880j8f048h0i8j0h8m068r0h8w0r9c0f9d0a9m059o0e9z06a00sac0oaj18al0jas0lb516b917bp0ec51ccg05cj0kcq0nd018d105da0bdb1adc06dh0edn07dp17e10oe40fe50me70hek11eo08eq0lev05f00jf304fh05ft0lfy0f"],["CERT39","0","33","2","1","2834","000j011q0310041r051r061r071009090a100c130d1a0e1g0g1d0h0j0i0q0j1c0l1r0m120o0k0p1n0q0l0r1r0t0w0u0o0x180y1r1104131317011b161t0c1w04231n2d0k2e082k0l2r032z0b320f351c3v0f3w0p3z0k420r440g4d0j4h044n024t145c185h0j5k0j5l0h5v0f5w0c6g0l6i0q6z0f7b0o7c0f7f0b7o0k7s0l7w0k840g860588088d0n8h0l8i118r028u0f9604970l990k9j0o9w1r9y0h9z0da713ac0raj0jav0baw0pb20eb501b917bt0rcc05ce0ecf0dcj09cl1ccq0hcv0hcz0bd012d60odd0edg02dh0pdu0fdx10e104e20bea04ed17eg01eq16fh0rfj10fm04fo0aft0m"],["CERT39","0","43","2","2","2835","000y010s020b031q041j051r061l070q081d091q0a120b1n0c160d0i0f0x0g1c0i0p0j0t0l1e0m0b0n0a0o0f0p0q0q0u0r040s150u1r0y1r0z14130s1b0z1p011u0624012a042m0s2u0f2z0u350l3j1n3l0d3v1g3z0t400n440d4508480f4h0x4n0n51055408560p5c0l5h0j5l0c5n135p0f691g6d046g037011750e7b0p7o017p097q0a7s0c7w0l810c850z880u8h0x8i0h8l0y8q04990a9d049j019n049o049s1n9v0g9y0s9z01a70ma80cac1caq0has01av04b00lb208b90lbk0nbv06c00dc401ca04ch0tcv0fcz07d004d50xd605dc0ydh0vdn02dp0bdt05dv0be00je903ea12ed05eg0peh05ek0bep0feq0aet0wf00mf308f50bf603ff07fh14fp14"],["CERT39","0","131","2","1","2833","0003011r021d03040411051r061r0717081609190a0x0b0k0c1r0d0n0f050g120h0g0j1r0l1a0m0g0n100o0q0p0g0q1a0t160u1r0w0a0x1r0y1h110d131a1b0e240f25042d0i2h0q2l03300239023b053c1d3j0p3t1c3z0s40084206440c48074d1b4h0a4k0a4w0h561d580l5h115n0l5y0m5z0h6c0c6g1a6n0q7b0l7o0u7t0a7u037z11860e881d8i1b8m0c8n03920h990g9d0r9j0z9k0b9v0l9w0q9x0b9z03a00eaa04aj1has0aav0nb20vb90ebh0cc00dce07cf0acg0hch0ccl0hd406d50cd60rd91adb0bdh0pdp0udq0gdu19e20ae51be705e801ea1bek0fel0lew0hf310f90kfb01fo09"],["CERT39","4","8","1","1","2840","06060a010u090y020z0l160r1b0s1n0q1q0s1t041u131w031z0l230f24032a172d0n2f0m2l0b2m082r0t2u0c320s33093j103t0n3u053v0m3w0h4201440m4b0f4k064t094v085c0v5h0q5l075z0s61086g19701375017b0n7f0x7i0a7o0p7z0o800x8506860c880g8d068f078h0e920t9c0s9j139n019r169s0f9x0za01la11qa21ra30ua41ra505a71ra81raa0uac1rae0kaf0iag03ah14ai01aj14al1ram05an1lao0zaq14ar0ias13at0yau1cav0zaw0gax0kay13az0kb20obv1cca0sce17ch05ck08cq0gd006d50od913da0edd0ndq0tdu01dw09dx17e40cea0ked08el0feo0ket0fev0iew0ef31bfg0afj0cfp0sfr06"],["CERT39","40","80","1","1","2834","010m060j07070q190r070u0i1301140g1b071n091p0i1q0k1u0d24122a152l1k2r0k2u092x18330a3e0q3l053t034414450c4b084n0j4q0b4r0a4s0k4v06580x5c0k5n0b5z016d0b6g1k6n056y036z1o750g7b197r0l7s0k7w067z068207890s8d078f0p8h018i0j8j0p9207990j9d1f9s0l9w0t9x0j9z08a00ua117a215a310a41ra507a612a71ra81qa919aa1gac1maf1eag0iah0paj17ak1fam0xan0jao0pap03aq1kar0fas1rat0aau1kav1iaw0oax0cb001b205b90kbh0cbo04bp0tbt06c007ce0ccf0icg0dch0hcv09d00nd50ed609d901da0pdb08dd0bde0hdh0xdt18dx0le10ce30je907ea0bek07em0zeo03ev03f90xfb0afp06ft1afy0s"],["CERT39","110","217","1","1","2836","030h0507060h0d030g0g0j0d0q0o0u0513171b0d1n0k1t0g1u0r230o24032h102r0j2s042w08320i3j0f3r0i400h420p4401450j48044b1a4k1a4n034q084t0f4v0k4x09510258025h0i5l185u085w04690j6d0n6g0d6n0k6t0f700n71067409750c7b107f0r7i0i7t0w7w0180148808890c8d178h078l0t9d0f9m029n0v9v0a9w099x039y14a01na113a21ra30ra40ja50ha613a712a80raa1eab1cac0jad1bae07af1rai19aj1ral17am0nan1rao1caq11ar0yas1rau0dav1caw0dax13b008b20gb40fb904bl10bo0fc510cf1acg04cv0hd00vd50idc0gdm09dt10dw0red0fek1iep18et0bev0tfd0hfh0pfk0ofm03ft0ofw02"],["CERT39","119","235","1","1","2839","0304040e0q0p0r1214031b0d1p041u152309240n2a0j2d0u2f012h0n2r0p2u0e2z0h3001330j350a3c0e3l0b3m1f3v0s3w074001420648114h0w4s1d4t034v0b580b5c045h025k0n5l0x5z0y6c0r6i0k6n176r076z0c750d7m0w7o0v7w0n840d8501860b880n8i038m0u8n0t9104920j94089j0v9n0w9s0u9v0xa018a11ra21ga41ra60ta71ra81oa90maa1rac1fad0mae0jaf18ag1eah08aj1ral1ram11an0lao1raq0jas1rat0vau0kav0qax0vb207b40fba02bk0jbo02bv0ac00wcc03ce1ccj0ccl0jcq0jcu0acv17d40od506da18dd02dh0qdq0wdu07e10xe507ek17ep0jeq0kf20uf409f905fo0bfy0p"],["CERT39","122","241","1","1","2836","0q0n0r0i0s0l0y0z130h1b151n011q1f1u081v08240v2a0n2m092n0y2r012u1l2z01330f35063c013j183l0j3p0d3t0c3u0p400c480a4d064n024r0k4w0f510b560n581c5c0f5n015z0r69016d0m6q0h7002730a7b0m7i0h7o127t0n7z0680098201850o8d128i0a8l0k8m078o0d8w0i97039h089k019n1e9s1c9t039w0b9y11a01ga114a31ra41qa601a719a81qaa1rab1aac1qad09ae1aag14ah1rai02aj04al15am1aan12aq12as1hat19au1hav1rax17ay0cb910bk0mbl01bo0ibp0rc001c50kce0jcf0hch0rcp03cq13d00od50fd90nda0gdc0ddm0hdn0pdp0edu09e10aea0wek0bet10ev01ew0cf306f90qfh0pfo0pft0b"]]}
assert len(weights)==12
seenW=set();z36="0123456789abcdefghijklmnopqrstuvwxyz"
val=lambda t:int(t,36)

class TooMany(Exception):pass
def cover40(R,best,limit=20000,quota=13):
 P0=[sum(1<<(36*k+l) for k,l in zip(bb,U)) for bb,U in R]
 M=[sum(1<<(36*k+l) for k,l in zip(bb,U)) for bb,U in best]
 Q=[((1<<36)-1)<<(36*k) for k in range(4)]
 N=[(1<<a)|(1<<b) for e in M for a,b in combinations(tuple(bits(e)),2)]
 MO=sum(M)
 FULL=(1<<144)-1
 nodes=0
 def run(T,F,P,N,kQ):
  nonlocal nodes
  nodes+=1
  if nodes>limit:raise TooMany()
  while True:
   st=T,F
   if T&F:return None
   for q,qt in zip(Q,kQ):
    n=(T&q).bit_count()
    if n>qt:return None
    if n==qt:F|=q&~T
   a=b=0
   for W in P:
    if W&T:continue
    U=W&~F
    if not U:return None
    if U.bit_count()==1:T|=U
    elif not a or U.bit_count()<a.bit_count():a=U
   for W in N:
    if W&F:continue
    U=W&~T
    if not U:return None
    if U.bit_count()==1:F|=U
    elif not b or U.bit_count()<b.bit_count():b=U
   if st==(T,F):break
  if not a and not b:
   assert all(W&T for W in P) and not any(W&T==W for W in N)
   assert T.bit_count()==len(best) and all((T&q).bit_count()<=qt for q,qt in zip(Q,kQ))
   return T
  if not b or a and a.bit_count()<=b.bit_count():
   for j in bits(a):
    x=1<<j;r=run(T|x,F,P,N,kQ)
    if r is not None:return r
    F|=x
  else:
   for j in bits(b):
    x=1<<j;r=run(T,F|x,P,N,kQ)
    if r is not None:return r
    T|=x
  return None
 try:
  if len(best)==40:return run(0,FULL^MO,P0,N,[quota]*4),nodes
  assert len(best)==39
  for i in range(144):
   x=1<<i
   P=[W for W in P0 if not W&x]
   NN=N
   if MO&x:
    B=next(y for y in M if y&x)
    P.append(B^x)
    NN=[a for a in N if not a&x]
   kQ=[quota-(x&q!=0) for q in Q]
   r=run(0,(FULL^MO)|x,P,NN,kQ)
   if r is not None:return r|x,nodes
  return None,nodes
 except TooMany:return -1,nodes

lo,hi=map(int,sys.argv[1:]) if len(sys.argv)>1 else (0,len(orb))
M=Counter();bad=[];actual=Counter();nodes=0;worst=40
for t,(i,j,w) in enumerate(orb):
 if not lo<=t<hi:continue
 u,v=V[i],V[j]
 y=IV[scale(2,add(u,v))];z=IV[add(v,u,-1)]
 for sg,tg in product((1,2),repeat=2):
  a=3-sg;b=3-tg
  E=[]
  for bb,data in [((0,1,2),D[i][1,a]),((0,1,3),D[j][2,b]),((0,2,3),D[y][sg,tg]),((1,2,3),D[z][sg,b])]:
   for U in data:
    E.append((sum(1<<(36*k+l) for k,l in zip(bb,U)),bb,U))
  best=[];n=0
  for q in range(900):
   r.shuffle(E);s=0;L=[]
   for e,bb,U in E:
    if s&e:continue
    s|=e;L.append((bb,U))
   if len(L)>len(best):best=L
   if len(best)>=g:break
  if 39<=len(best)<=40:
   alt=random.Random(2398493+16*i+713*j+5679*sg+927395*tg)
   H=list(E)
   for z0 in range(100):
    alt.shuffle(H);S=0;L=[]
    for e,bb,U in H:
     if S&e:continue
     S|=e;L.append((bb,U))
    if len(L)>len(best):best=L
    if len(best)>=41:break
  n=len(best);M[n]+=1;worst=min(worst,n)
  R=[(bb,tuple(U)) for bb,data in [((0,1,2),D[i][1,a]),((0,1,3),D[j][2,b]),((0,2,3),D[y][sg,tg]),((1,2,3),D[z][sg,b])] for U in data]
  if n in (39,40):
   c,k=cover40(R,best);nodes+=k
   actual[str(c is None) if c!=-1 else 'timeout']+=1
   if c is not None:
    print('N124 4H balanced equality candidate',i,j,sg,tg,k,list(bits(c)) if c>=0 else [],flush=True)
    bad.append((i,j,sg,tg,c))
  if n<g:
   q=(i,j,sg,tg);assert q in weights and q not in seenW
   seenW.add(q);want,W=weights[q];assert len(W)%4==0
   cnt=Counter();total=0;vis=set()
   B0=[A,A,[add(u,x,sg) for x in A],[add(v,x,tg) for x in A]]
   # Recreate the same canonical order of all actual edges, before the shuffle.
   R=[(bb,tuple(U)) for bb,data in [((0,1,2),D[i][1,a]),((0,1,3),D[j][2,b]),((0,2,3),D[y][sg,tg]),((1,2,3),D[z][sg,b])] for U in data]
   for h in range(0,len(W),4):
    q0,m=val(W[h:h+2]),val(W[h+2:h+4]);assert q0<len(R) and q0 not in vis and 0<m<=64
    vis.add(q0);bb,U=R[q0]
    a0,a1,a2=[B0[k][l] for k,l in zip(bb,U)]
    assert ({(0,1,2):lambda:add(a0,a1)==a2,(0,1,3):lambda:add(a0,a1,-1)==a2,
             (0,2,3):lambda:add(add(a0,a1),a2)==(0,0,0,0,0),
             (1,2,3):lambda:add(a0,a1)==a2}[bb])()
    for e in zip(bb,U):cnt[e]+=m
    total+=m
   assert max(cnt.values())<=64 and total==want>40*64
  marks=set()
  B=[A,A,[add(u,x,sg) for x in A],[add(v,x,tg) for x in A]]
  for bb,U in best:
   H=list(zip(bb,U));assert len(H)==3 and not (set(H)&marks);marks.update(H)
   a0,a1,a2=[B[k][l] for k,l in H]
   assert ({(0,1,2):lambda:add(a0,a1)==a2,(0,1,3):lambda:add(a0,a1,-1)==a2,
             (0,2,3):lambda:add(add(a0,a1),a2)==(0,0,0,0,0),
             (1,2,3):lambda:add(a0,a1)==a2}[bb])()
 if t%100==99:print('4H progress',t+1,'worst',worst,'bad',len(bad),flush=True)
if lo==0 and hi==len(orb):assert seenW==set(weights)
assert not bad and actual.get("timeout",0)==0 and actual.get("True",0)==M[39]+M[40]
print('N124 4H quota13 balance41 exact',lo,hi,len(orb),M,worst,len(bad),actual,nodes,flush=True)

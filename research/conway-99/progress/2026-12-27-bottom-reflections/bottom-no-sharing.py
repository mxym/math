#!/usr/bin/env python3
"""Exclude the last shared bottom-reflection recipient. Python 3 and NumPy; integer arithmetic only. No solver or external file."""
from itertools import combinations,product
from collections import Counter
# Physical row bit masks of the canonical 25-site T boards, as in 4095b4ee.
AB={101:[8064,942472,1541664,15239682,18949248,30429444,129024,2067,32803,16397,8213,201,65633,1106,610,332,4180,6,6,10,36,24,40,40,48],160:[8064,942468,7505410,11610272,21055744,25989640,128000,32779,1043,8229,325,16409,65633,586,2130,228,4184,6,34,34,12,12,20,40,48],211:[135040,291200,3846160,29397664,13190404,20253704,125440,2059,8211,16457,32817,225,65550,326,594,1100,4208,5,34,20,36,36,24,24,40]}
def pop(s):
 while s:
  t=s&-s;s-=t;yield t.bit_length()-1
def colors(A,e):
 Y=[1 if i<7 else -1 for i in range(25)]
 R=[3*(e>>i&1)-(A[i]&e).bit_count()-Y[i] for i in range(25)]
 P=[i for i,v in enumerate(R)if v==1]
 assert set(R)<=set((-1,0,1)) and len(P)==7
 edges=[(1<<i)|(1<<j)for i,j in combinations(P,2)if A[i]>>j&1]
 assert len(edges)==2 and e in edges
 f=next(s for s in edges if s!=e)
 X=[Y[i]+3*((f>>i&1)-(e>>i&1))-(A[i]&f).bit_count()+(A[i]&e).bit_count()for i in range(25)]
 assert set(X)<=set((-1,0,1))
 result=[]
 for order,C in enumerate((R,X)):
  S=[i for i,t in enumerate(C)if t!=0]
  adj=[sum((A[i]>>j&1)<<k for k,j in enumerate(S))for i in S]
  col=[(Y[i]+(3*(e>>i&1)if order else 0),C[i]+(3*(f>>i&1)if order else 0))for i in S]
  result.append((adj,col,S))
 return f,result
def isos(U,V):
 g,c,s=U;f,b,t=V
 cls=sorted(set(c))
 sig=lambda row,colors:(tuple(sum(1 for j,v in enumerate(colors)if v==k and(row>>j&1))for k in cls))
 b=[v[::-1]for v in b];cc=[(k,sig(row,c))for k,row in zip(c,g)];bc=[(k,sig(row,b))for k,row in zip(b,f)]
 if Counter(cc)!=Counter(bc):return
 pos=[tuple(k for k,d in enumerate(bc)if d==e)for e in cc]
 o=sorted(range(len(c)),key=lambda i:len(pos[i]));tup=[]
 def rec(k,m):
  if k==len(o):
   yield tuple((s[a],t[u]) for a,u in zip(o,tup));return
  i=o[k]
  for j in pos[i]:
   if m>>j&1 or any((g[i]>>a&1)!=(f[j]>>u&1)for a,u in zip(o,tup)):continue
   tup.append(j);yield from rec(k+1,m|1<<j);tup.pop()
 yield from rec(0,0)

def merge(I,J,iso):
 A=AB[I[0]];B=AB[J[0]]
 ix={b:a for a,b in iso};off=25
 for j in range(25):
  if j not in ix:ix[j]=off;off+=1
 F=list(A)+[0]*(off-25)
 for j in range(25):
  for k in pop(B[j]):F[ix[j]]|=1<<ix[k]
 return F,ix

tables=[{},{}]
for k,A in AB.items():
 assert len(A)==25 and all((A[i]>>j&1)==(A[j]>>i&1)for i in range(25)for j in range(25))
 edges=list((i,j) for i,j in combinations(range(7),2)if A[i]>>j&1);assert len(edges)==2
 for p,q in edges:
  _,res=colors(A,(1<<p)|(1<<q))
  for o,C in enumerate(res):tables[o][k,p,q]=C
for o,table in enumerate(tables):
 counts=Counter();keepers=Counter()
 for (i,s),(j,t) in product(table.items(),repeat=2):
  assert len(s[2])==(9 if o else 13)
  for iso in isos(s,t):
   F,_=merge(i,j,iso)
   assert len(F)==(41 if o else 37)
   m=max((F[u]&F[v]).bit_count()+(F[u]>>v&1)for u,v in combinations(range(len(F)),2))
   counts[m]+=1
   if m<=2:keepers[i[0],j[0]]+=1
 if o:
  assert counts=={2:288,3:96} and keepers=={(101,101):72,(160,160):72,(101,160):72,(160,101):72}
 else:assert counts=={3:32} and not keepers
 print(('two steps' if o else 'one step'),dict(counts),dict(keepers))
print('PASS: no B-B edge, no B-X-B path through 211')

def allm(A):
 conflict=[0]*25
 for i,j in combinations(range(25),2):
  if (A[i]&A[j]).bit_count()==2-(A[i]>>j&1):
   conflict[i]|=1<<j;conflict[j]|=1<<i
 def visit(m,o,k):
  if k==0:
   if all((r&m).bit_count()+(m>>j&1)<=2 for j,r in enumerate(A)):yield m
   return
  while o:
   b=o&-o;o-=b
   yield from visit(m|b,o&~conflict[b.bit_length()-1],k-1)
 out=[]
 for p in range(128):
  if p.bit_count()>3:continue
  ban=0
  for s in pop(p):ban|=conflict[s]
  if ban&p:continue
  out.extend(visit(p,((1<<25)-128)&~ban,p.bit_count()+2))
 return sorted(out)


def capsets(tt):
 index,*uv=tt;A=AB[index];e=sum(1<<a for a in uv);YY=sum(1<<i for i in range(7))
 Z=[3*(e>>u&1)-(e&A[u]).bit_count()-(1 if u<7 else -1)for u in range(25)]
 pp=list(i for i in range(25)if Z[i]==1);N=[i for i,v in enumerate(Z)if v==-1]
 pm=sum(1<<u for u in pp);ix={x:i for i,x in enumerate(pp)};pivs=[ix[u]for u in uv]
 pack=lambda m:sum((m>>u&1)<<i for u,i in ix.items())
 Q={tuple(sorted((i,j))):2-(A[a]>>b&1)-(A[a]&A[b]).bit_count()for (i,a),(j,b)in combinations(enumerate(pp),2)}
 kn=[pack(A[u]&pm)for u in N]
 choices=[(m,pack(m&pm)) for m in allm(A)if (m&e).bit_count()==1 and (m&127).bit_count()<=2 and 2<=(m&pm).bit_count()<=7 and (m&sum(1<<u for u in N)).bit_count()<=(m&pm).bit_count()-2]

 def gen(uu):
  v=uv[uu];C=sorted((m,mask)for m,mask in choices if m>>v&1)
  req=[2-(A[v]>>w&1)-(A[v]&A[w]).bit_count()if w!=v else 6 for w in range(25)]
  bits=[sum(1<<i for i,(m,mask)in enumerate(C)if m>>w&1)for w in range(25)]
  cap=[(m&A[v]).bit_count()for m,_ in C];assert max(cap)<=1
  compat=[sum(1<<i for i,(a,x)in enumerate(C)if (a&m).bit_count()<=2)for m,_ in C]
  d=list(req);o=(1<<len(C))-1;bag=[];out={};nc=0;ng=0
  qs={uv:1<<k for k,uv in enumerate(combinations(range(25),2))};lims=sum(v for (w,x),v in qs.items()if 2-(A[w]>>x&1)-(A[w]&A[x]).bit_count()==1)
  cpm=[sum(qs[s]for s in combinations(pop(m),2))for m,_ in C]
  def match(S):
   if not S:yield ();return
   k=S[0]
   for g in S[1:]:
    if (C[k][0]&C[g][0]).bit_count()==1:
     for nn in match([j for j in S if j not in(k,g)]):yield ((k,g),)+nn
  def expand(zz):
   F=list(A)+[C[k][0]for k in zz];pos={k:25+t for t,k in enumerate(zz)}
   for k in zz:
    for w in pop(C[k][0]):F[w]|=1<<pos[k]
   for mt in match([k for k in zz if not cap[k]]):
    E=F.copy()
    for x,y in mt:E[pos[x]]|=1<<pos[y];E[pos[y]]|=1<<pos[x]
    if all((E[a]&E[b]).bit_count()+(E[a]>>b&1)<=2 for b in range(25,31)for a in range(b)):
     yield tuple(E[u] for u in range(25,31))

  def pp(z):
   while z:b=z&-z;yield b.bit_length()-1;z-=b
  def perfect(S):
   if not S:return True
   k=S[0]
   return any((C[k][0]&C[g][0]).bit_count()==1 and perfect([j for j in S if j not in (k,g)])for g in S[1:])
  def pick(av,u1=0,u2=0):
   nonlocal nc,ng
   if len(bag)==6:
    if any(d):return
    q0=tuple(sorted(C[k][1]for k in bag));t=tuple(sorted(bag));q1=tuple(C[k][0] for k in t)
    for ee in expand(t):
     out.setdefault(q0,[]).append((u1,u2,q1,ee));ng+=1
    nc+=1;return
   if not av:return
   sel=-1;nt=10**9
   for w in range(25):
    if w==v:continue
    cw=d[w]
    if cw:
     n=(av&bits[w]).bit_count()
     if cw>n:return
     score=n if cw==1 else n*(n-1)//2
     if score<nt:sel=w;nt=score
   if sel<0:return
   need=d[sel];opts=list(pp(av&bits[sel]));pv=av&~bits[sel]
   for ss in combinations(opts,need):
    if need==2 and not(compat[ss[0]]>>ss[1]&1):continue
    good=True;ds=[];av2=pv;v1,v2=u1,u2
    for k in ss:
     if cpm[k]&(v2|(v1&lims)):good=False
     v2|=v1&cpm[k];v1|=cpm[k]
     av2&=compat[k]
     for q in pp(C[k][0]):
      ds.append(q);d[q]-=1
      if d[q]<0:good=False
      if not d[q]:av2&=~bits[q]
    if good:
     bag.extend(ss);pick(av2,v1,v2);del bag[-need:]
    for q in ds:d[q]+=1
  pick(o);print('cover',index,v,len(out),nc,ng,flush=True)
  return out
 L,R=gen(0),gen(1);wins=[];dist=Counter();tups=Counter();examples={}
 lims0=sum(1<<k for k,(w,x)in enumerate(combinations(range(25),2))if 2-(A[w]>>x&1)-(A[w]&A[x]).bit_count()==1)
 rm0={s:1-bool(A[pp[s[0]]]>>pp[s[1]]&1) for s in Q}
 for a,b in product(L,R):
  bags=a+b
  rr=dict(Q);u=0
  for c in bags:
   for t in combinations(pop(c),2):rr[t]-=1
  if min(rr.values())<0:continue
  if sum(rr.values()) not in (0,1):continue
  h=1-sum(rr.values())
  assert h in (0,1)
  actualh=sum((c.bit_count()-2)*(c.bit_count()-3)//2 for c in bags if c.bit_count()>=4)
  if actualh!=h:print("H alternative",h,actualh,tt,a,b,flush=True);raise Exception
  B=[]
  for i,j in combinations(range(7),2):
   sig=[w for w in list(kn)+list(bags)if w>>i&w>>j&1]
   if len(sig)==2 and min(w.bit_count()for w in sig)==2:B.append((i,j))
  ok=False
  for u1,u2,ms1,ee1 in L[a]:
   for v1,v2,ms2,ee2 in R[b]:
    if u2&v1 or v2&u1 or u1&v1&lims0:continue
    if any((s&t).bit_count()>2 for s in ms1 for t in ms2):continue
    ok=True;break
   if ok:break
  if not ok:continue
  if index==101 and len(B)==4:
   f=next(z for z in combinations(range(7),2)if A[pp[z[0]]]>>pp[z[1]]&1 and set(z)!=set(pivs))
   if set(B)=={tuple(sorted((u,v)))for u,v in product(pivs,f)}:
    wins.append((A,pp,list(kn),L[a],R[b]))
  dist[h,len(B)]+=1;examples.setdefault((h,len(B)),(a,b));tups[h,len(B),sum(Q[t] for t in Q if set(t).issubset(pivs))]+=1
 print('sing',tt,(len(L),len(R)),dist,flush=True)
 assert len(wins)==1;return wins[0]


A,P,kn,cL,cR=capsets((101,1,3))
from collections import defaultdict
in2out={1:12,3:16,6:19,10:10,12:1,16:3,19:6,20:20,24:24}
ix=dict(in2out)
for i in range(25):
 if i not in ix:ix[i]=25+sum(i0<i and i0 not in in2out for i0 in range(25))
domA=tuple(range(25));domB=tuple(ix[u]for u in domA)
def tag(rows,priv):
 return sum(1<<priv[k]for k in P if rows>>k&1)
e=(1<<1)|(1<<3)
Z=[3*(e>>i&1)-(e&A[i]).bit_count()-(1 if i<7 else -1)for i in range(25)]
gmap={}
for D in [domA,domB]:
 for i in range(25):
  if Z[i]==-1:
   v=tag(A[i],D);assert gmap.get(v,D[i])==D[i];gmap[v]=D[i]
for _,_,masks,_ in cL[:1]+cR[:1]:
 for m in masks:
  t=tag(m,domA)
  if t not in gmap:gmap[t]=len(set(gmap.values()))-10+41
assert len(gmap)==18 and set(range(41,49))<=set(gmap.values())
def local(act,D):
 maps=[]
 for u1,u2,ms,ee in act:
  dd=list(D)+[gmap[tag(m,D)]for m in ms]
  assert len(set(dd))==31
  knownpos={tuple(sorted((D[i],D[j]))):A[i]>>j&1 for i,j in combinations(range(25),2)}
  for i,m in enumerate(ee):
   for k in range(25+i):
    kk=tuple(sorted((dd[25+i],dd[k])));assert kk not in knownpos
    knownpos[kk]=m>>k&1
  maps.append((dd,knownpos))
 return maps
import numpy as np
def psd(Q):
 # Fraction-free symmetric Schur complements, always with positive divisor.
 M=Q.tolist();last=1
 while M:
  p=M[0][0]
  if p<0:return False
  if not p:
   if any(M[0]):return False
   M=[r[1:] for r in M[1:]];continue
  c=M[0][1:];M=[[(p*x-r[0]*y)//last for x,y in zip(r[1:],c)]for r in M[1:]];last=p
 return True
def exact_R(Q,L):
 n=len(Q)
 B=[[L*int(Q[i,j])+(i==j) for j in range(n)]+[int(i==j) for j in range(n)]for i in range(n)]
 den=1
 for k in range(n):
  a=B[k];p=a[k];assert p>0
  for i in range(n):
   if k==i:continue
   g=B[i][k];B[i]=[(p*v-g*u)//den for v,u in zip(B[i],a)];B[i][k]=0
  den=p
 assert all(B[i][j]==den*(i==j)for i in range(n)for j in range(n))
 # Each B is 1 mod L on the diagonal and zero off it; its determinant is odd.
 assert den%2
 def rnd(a):return (2*a+den)//(2*den)
 return np.array([[rnd(L**2*x) for x in r[n:]]for r in B],dtype=np.int64)

def doit():
 AF={tuple(sorted((D[i],D[j]))):A[i]>>j&1 for D in [domA,domB]for i,j in combinations(range(25),2)}
 ms=[local(c,D)for D in (domA,domB)for c in (cL,cR)]
 def hit(F):
  return any((F[i]&F[j]).bit_count()+(F[i]>>j&1)>2 for i,j in combinations(range(len(F)),2))
 def join(g,h):
  if any(k in g and g[k]!=w for k,w in h.items()):return
  s={**g,**h};F=[0]*49
  for (i,j),w in s.items():
   if w:F[i]|=1<<j;F[j]|=1<<i
  if hit(F):return
  return s
 out=[]
 for a in ms:
  res=[]
  for d,v in a:
   a1=join(AF,v)
   if a1:res.append(v)
  out.append(res)
 print('single hoop',[(len(a),len(b))for a,b in zip(ms,out)],flush=True)

 ol=[]
 for opts in out:
  known=0;vs=[]
  for k,o in enumerate(opts):
   mask=sum(1<<(a*49+b)for a,b in o)
   if k:assert mask==known
   known=mask
   vs.append(sum(1<<(a*49+b)for (a,b),s in o.items()if s))
  ol.append((known,vs))

 import numpy as np,itertools
 import time
 bit=np.arange(49,dtype=np.uint64);pair=np.triu_indices(49,1);x=pair[0];y=pair[1];bitY=bit[y,None]
 def torows(out0):
  F=[0]*49
  for k,b in out0.items():
   if b:
    a,c=k;F[a]|=1<<c;F[c]|=1<<a
  return F
 base=np.array(torows(AF),dtype=np.uint64)
 vec=[np.array([torows(o)for o in os],dtype=np.uint64)|base for os in out]
 # For any list of partial diagrams test known adjacency, every real pair upper,
 # and the central negatives having at most their certified 0/1 negative degrees.
 Ztags=sorted(gmap);zm=sum(1<<v for v in gmap.values());nz0=[gmap[t]for t in Ztags if t.bit_count()==2];nz1=[gmap[t]for t in Ztags if t.bit_count()==3]
 def allowed(F):
  good=np.ones(F.shape[0],dtype=bool)
  a=F[:,nz0]&np.uint64(zm);good&=np.all(a==0,axis=1)
  a=F[:,nz1]&np.uint64(zm);good&=np.all((a&(a-1))==0,axis=1)
  ff=F.T.copy()
  for lo in range(0,len(x),96):
   uu=x[lo:lo+96];vv=y[lo:lo+96];cc=ff[uu]&ff[vv];dd=cc&(cc-1);over=dd&(dd-1)
   adj=(ff[uu]>>bit[vv,None])&1
   good&=np.all(((over==0)&((adj==0)|(dd==0))),axis=0)
   if not good.any():break
  return good
 AF0=torows(AF);pos49=sum(1<<w for w in P);pairs={}
 for i,j in [(0,1),(2,3)]:
  s,t=vec[i],vec[j];ki=[]
  for a in range(len(s)):
   FF=s[a]|t;valid=allowed(FF)
   if (i,j)in [(0,1),(2,3)]:
    DD=domA if i==0 else domB
    for w in DD:
     forneg=(2+4*Z[DD.index(w)]+(int(AF0[w])&pos49).bit_count())
     v=FF[:,w]&np.uint64(zm);wcount=np.zeros(len(v),np.uint8)
     for k in range(9):
      wcount+=(v!=0).astype(np.uint8);v&=v-1
     valid&=(wcount==forneg)
   k=np.flatnonzero(valid);ki.append(sum(1<<int(w)for w in k))
  pairs[i,j]=ki;print('compatible',i,j,sum(v.bit_count()for v in ki),len(ki),flush=True)

 mustset=set(gmap.values());Aids=[w for w in gmap.values() if w in nz1]
 def pairID(i,j):return 1<<(min(i,j)*49+max(i,j))
 znmask=sum(pairID(i,j)for i,j in combinations(mustset,2))
 def matchK(fd):
  if not fd:yield 0;return
  v=fd[0]
  for j,w in enumerate(fd[1:]):
   for rest in matchK(fd[1:j+1]+fd[j+2:]):yield rest|pairID(v,w)
 my=list(matchK(sorted(Aids)))
 afc=sum(pairID(i,j)for (i,j),a in AF.items()if a)
 afK=sum(pairID(i,j)for (i,j),a in AF.items())
 ways=[]
 for g1,g2 in ((0,1),(2,3)):
  K=(afK|ol[g1][0]|ol[g2][0])&znmask
  table={}
  for n,m in enumerate(my):table.setdefault(m&K,[]).append(n)
  c1=Counter();wx=[];tags=Counter()
  for i,av in enumerate(pairs[g1,g2]):
   for j in pop(av):
    X=(afc|ol[g1][1][i]|ol[g2][1][j])&znmask;tags[X]+=1
    opts=table.get(X,[])
    if opts:c1.update(opts);wx.append((i,j,tuple(opts)))
  print('central rank',g1,len(tags),len(c1),len(wx),sum(c1.values()),flush=True);ways.append(wx)
 one=set(k for _,_,kk in ways[0]for k in kk);two=set(k for _,_,kk in ways[1]for k in kk)
 print('samecentral',len(one&two),flush=True)
 assert (len(one),len(two),len(one&two))==(2,2,1)
 oldR=next(iter(one&two));am=my[oldR];C=[0]*49
 for tag,k in gmap.items():
  for u in pop(tag):C[k]|=1<<u;C[u]|=1<<k
 for a,b in combinations(P,2):
  if AF[a,b] if a<b else AF[b,a]:C[a]|=1<<b;C[b]|=1<<a
 for a,b in combinations(sorted(gmap.values()),2):
  if am&pairID(a,b):C[a]|=1<<b;C[b]|=1<<a
 rr=P+sorted(gmap.values());rows=[sum(1<<k for k,u in enumerate(rr)if C[x]>>u&1)for x in rr]
 assert rows==[2043906,31510529,58240,25824400,7605000,4408576,17925632,12,1076,16777300,360,24,3,5,65574,1048646,16481,4194345,17,9,32849,18,131122,10,586]
 print('unique central 25-board:',rows,flush=True)

 facts=[]
 # Two reflected sources are isomorphic; evaluate Y plus entire middle field only.
 im=tuple(sorted(set(domA)|set(rr)));assert len(im)==37
 ids=np.array(im);vpos=np.arange(49,dtype=np.uint64);ull=np.uint64
 ix0=np.array([i for i,j,opts in ways[0]if oldR in opts]);ix1=np.array([j for i,j,opts in ways[0]if oldR in opts]);G0=(vec[0][ix0]|vec[1][ix1])|np.array(C,dtype=np.uint64)
 group=[]
 vv=[((1 if i<7 else -1)+3*(i in (1,3)),)*2 for i in range(25)];L0=list(range(25))
 for iso0 in isos((A,vv,L0),(A,vv,L0)):
  g=dict(iso0);assert all(g[q]==q for q in set(rr)&set(L0))
  group.append(tuple(im.index(g.get(k,k))for k in im))
 assert len(group)==4 and len(G0)==4160
 def enc(adj):
  return tuple(map(bytes,adj))
 def conj(adj,g):
  return enc(adj[np.ix_(g,g)])
 countP=Counter();seen=set()
 for k,rg in enumerate(G0):
  adj=((rg[ids,None]>>vpos[ids][None,:])&1).astype(np.int8)
  code=enc(adj)
  assert code not in seen;seen.add(code)
  orbit={conj(adj,g)for g in group}
  if code!=min(orbit):continue
  countP['rep']+=1;countP['lrep']+=len(orbit)
  if np.max((adj@adj+adj)*(1-np.eye(37,dtype=np.int64)))>2:continue
  qq=27*np.eye(37,dtype=np.int64)+1-9*adj
  if not psd(qq):continue
  countP['p']+=1;countP['lp']+=len(orbit)
  facts.append((int(ix0[k]),int(ix1[k]),[int(q)for q in rg]))
 assert (countP['rep'],countP['lrep'],countP['p'],countP['lp'])==(1040,4160,346,1384)
 print('37-site orbit counts:',dict(countP),flush=True)
 if not facts:return
 # combine both 25-vertex restrictions for a further zero; no need to know the second bottom root.
 ABY=AB[101];AZ=rows;SM1=allm(ABY);SM2=allm(AZ)
 ypm=127;zpm=sum(1<<u for u in P);m37=sum(1<<u for u in im);ov=set(domA)&set(rr);ovm=sum(1<<u for u in ov)
 dm={}
 for m in SM2:
  q=sum(1<<rr[k]for k in pop(m));dm.setdefault(q&ovm,[]).append(q)
 masks0=[m|q for m in SM1 if (m&127).bit_count()<=2 for q in dm.get(m&ovm,())if (q&zpm).bit_count()<=2]
 # Distinct true 125 zero-neighbour equations across 13 marked sites are included by construction.
 print('all base options',len(masks0),flush=True)

 # Classify central 25 masks of all named exterior Z-zeroes on this half; swap the two bottom charts via known root automorphism.
 zm=sum(1<<u for u in rr);Xex=[u for u in domA if not zm>>u&1];assert len(Xex)==12
 tr={u:v for v,u in ix.items()if u in P};assert len(tr)==7
 for t,k in gmap.items():tr[k]=gmap[sum(1<<tr[v]for v in pop(t))]
 def swap(m):return sum(1<<tr[u]for u in pop(m))
 assert all(tr[tr[k]]==k and swap(C[k]&zm)==(C[tr[k]]&zm)for k in rr)
 proj=[m&zm for m in masks0];types=sorted(set(proj)|{swap(k)for k in proj});ixT={w:k for k,w in enumerate(types)}
 pmx=np.array([sum(1<<u for u in pop(m)if u in im)for m in masks0],np.uint64);b37=len(facts)
 mp=[sum(1<<i for i,u in enumerate(im)if m>>u&1)for m in masks0];Mbits=[int.from_bytes(np.packbits(np.array([(m>>i)&1 for m in mp],dtype=np.uint8),bitorder='little').tobytes(),'little')for i in range(37)];allbits=(1<<len(mp))-1
 pq=list(combinations(range(37),2));mpairs={(u,v):Mbits[u]&Mbits[v]for u,v in pq}
 wnp=(1-9*((np.array(mp,np.uint64)[:,None]>>np.arange(37,dtype=np.uint64))&1).astype(np.int64));nmP=Counter()
 allowed=[];dmd=[];keyA=[]
 baseI=None
 for zz,(i,j,g) in enumerate(facts):
  F=[sum((g[u]>>v&1)<<y for y,v in enumerate(im))for u in im];rm=0;need=[]
  for a,t in enumerate(F):
   b=c=d=0
   for w in pop(t):d|=c&Mbits[w];c|=b&Mbits[w];b|=Mbits[w]
   rm|=d|c&Mbits[a]
  for a,b in pq:
   rem=2-(F[a]>>b&1)-(F[a]&F[b]).bit_count()
   if not rem:rm|=mpairs[a,b]
   else:need.append(mpairs[a,b])
  av=allbits^rm
  if any(not av&q for q in need):continue
  nmP['dom']+=1
  ok=np.unpackbits(np.frombuffer(av.to_bytes((len(mp)+7)//8,'little'),dtype=np.uint8),bitorder='little')[:len(mp)]
  idx=np.flatnonzero(ok);AA=np.array([[(m>>b)&1 for b in range(37)]for m in F])
  G=27*np.eye(37,dtype=np.int64)+1-9*AA;L=1024
  R=exact_R(G,L);assert 37*28*int(abs(R).max())<2**60
  GR=G@R;assert 37*int(abs(R).max())*int(abs(GR).max())<2**60
  Zg=L*(R+R.T)-R.T@GR
  assert int(abs(Zg).max())*(37*8)**2<2**62
  mat=wnp[idx];valid=((mat@Zg)*mat).sum(axis=1)<=28*L*L
  idx=idx[valid];bitvec=np.zeros(len(mp),np.uint8);bitvec[idx]=1;av=int.from_bytes(np.packbits(bitvec,bitorder='little').tobytes(),'little')
  if any(not av&q for q in need):continue
  nmP['local']+=1
  tt=set(proj[int(k)]for k in idx);gv=[g[v]&zm for v in Xex];qm={swap(k)for k in gv}
  if not qm<=ixT.keys():continue
  allowed.append(sum(1<<ixT[k] for k in tt));dmd.append(sum(1<<ixT[k]for k in qm));keyA.append((i,j))
 print('halfdemand',nmP,len(allowed),len(set(allowed)),len(set(dmd)),flush=True)
 good=[];dd=Counter()
 for a,ss in enumerate(allowed):
  can=[]
  for b,tt in enumerate(dmd):
   if ss&tt!=tt:continue
   dd['one']+=1
   if allowed[b]&dmd[a]!=dmd[a]:continue
   dd['both']+=1;can.append(b)
  good.append(can)
 print('37+1 one-way oriented containments:',int(dd['one']),'mutual:',int(dd['both']),flush=True)
 assert nmP['dom']==305 and nmP['local']==145 and len(allowed)==145 and not dd['both'] and dd['one']==15
 print('PASS no physical shared 101/101 bottom-reflection recipient')
doit()

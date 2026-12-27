#!/usr/bin/env python3
"""Final two tight recipients of a bottom-160 arrow. Exact. Requires NumPy for int64 batch arithmetic. Supply the published tight-decks.cjs output on standard input; optional single target 135 or 147."""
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
 if len(edges)!=2 or e not in edges:return None,None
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


import sys,json
oldB=set(AB)
arr=json.loads([s for s in sys.stdin if s.startswith('[[')][-1]);AB.update(enumerate(arr))
tb={}
for ix,A in AB.items():
 for x,y in combinations(range(7),2):
  if not(A[x]>>y&1):continue
  other,table=colors(A,1<<x|1<<y)
  if table and len(table[0][2])==13:tb[ix,x,y]=table[0]
def pop(x):
 while x:
  b=x&-x;yield b.bit_length()-1;x-=b
def sew(I,J,iso):
 A=AB[I[0]];B=AB[J[0]]
 ix={j:i for i,j in iso};priv=[k for k in range(25)if k not in ix];ix.update({k:25+i for i,k in enumerate(priv)})
 t=[k for k in range(25)if k not in dict(iso)]
 F=list(A)+[0]*12
 for i in range(25):
  for j in pop(B[i]):F[ix[i]]|=1<<ix[j]
 S=tuple(I[1:]);assert all((F[u]).bit_count()==14 for u in S)
 def debit(x,v):
  return 2-((F[v]>>x)&1)-(F[x]&F[v]).bit_count()
 l=list(t);r=list(range(25,37))
 l0=[[x for x in l if (F[u]>>x)&1]for u in S];r0=[[x for x in r if(F[u]>>x)&1]for u in S]
 need={(lkey,rkey): ([debit(x,S[rkey])for x in l0[lkey]],[debit(y,S[lkey])for y in r0[rkey]])for lkey,rkey in product(range(2),repeat=2)}
 return F,ix,l0,r0,need

def variants(I,J,iso,limit=-1):
 F,ix,ls,rs,need=sew(I,J,iso); stats=Counter()
 def room(x,y):
  if (F[x]&F[y]).bit_count()>1:return False
  if any((F[v]&F[y]).bit_count()+(F[v]>>y&1)>=2 for v in pop(F[x])):return False
  if any((F[v]&F[x]).bit_count()+(F[v]>>x&1)>=2 for v in pop(F[y])):return False
  return True
 def push(x,y):
  F[x]^=1<<y;F[y]^=1<<x
 bins=[]
 for a,b in sorted(need):
  assert all(v in(0,1)for ss in need[a,b]for v in ss) and sum(need[a,b][0])==sum(need[a,b][1])
  l=[i for i,k in zip(ls[a],need[a,b][0])if k];r=set(i for i,k in zip(rs[b],need[a,b][1]) if k);bins.extend((i,r,a,b)for i in l)
 used=set();fd=[]
 # Graph PSD rank<=38 automatically, later exact complement-neighbor test.
 def rec(todo):
  if not todo:
   stats['complete']+=1;yield tuple(F);return
  dom=[]
  for i,r,a,b in todo:
   d=[j for j in r if(j,a,b)not in used and room(i,j)]
   if not d:return
   dom.append(d)
  t=min(range(len(todo)),key=lambda k:len(dom[k]));i,_,a,b=todo[t];to=todo[:t]+todo[t+1:]
  for j in dom[t]:
   push(i,j);used.add((j,a,b));yield from rec(to);used.remove((j,a,b));push(i,j)
   if limit>=0 and stats['complete']>=limit:return
 if all((F[i]&F[j]).bit_count()+(F[i]>>j&1)<=2 for i,j in combinations(range(37),2)):yield from rec(bins)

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


import numpy as np
import base64,zlib,pathlib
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
def rooted(A,e):
 t=[(1 if i<7 else -1)+3*(e>>i&1)for i in range(25)];return A,[(x,x)for x in t],list(range(25))
def isocharts(k,j):
 out=[]
 for iso in isos(tb[k],tb[j]):
  F,ix=merge(k,j,iso)
  if all((F[a]&F[b]).bit_count()+(F[a]>>b&1)<=2 for a,b in combinations(range(37),2)):out.append(frozenset(iso))
 return out
def pivot_equivalent(index):
 j=(index,1,2);k=(160,1,2);l=(160,3,5)
 s,t=isocharts(k,j),isocharts(l,j);assert len(s)==len(t)==1
 we=[dict(x)for x in isos(rooted(AB[160],6),rooted(AB[160],40))]
 assert any(frozenset((g[a],b)for a,b in s[0])==t[0]for g in we)
for idx in (135,147):pivot_equivalent(idx)
prices={}
base=pathlib.Path(__file__).resolve().parent if '__file__' in globals() else pathlib.Path('.')
for p in sorted(base.glob('last-two-prices-*.b85')):
 for line in p.read_text().splitlines():
  if not line.strip():continue
  ti,ji,ncol,rhs,data=line.split()
  k=int(ti),int(ji);assert k not in prices
  prices[k]=(int(ncol),int(rhs),json.loads(zlib.decompress(base64.b85decode(data))))
assert len(prices)==52
targets=set(map(int,sys.argv[1:])) or {135,147};assert targets<={135,147}
done=set()
from collections import defaultdict
res=defaultdict(Counter);recv=defaultdict(set);n=0
for i,s in tb.items():
 if i[0]not in oldB:continue
 for j,t in tb.items():
  for iso in isos(s,t):
   F,ix=merge(i,j,iso);mx=max((F[x]&F[y]).bit_count()+(F[x]>>y&1)for x,y in combinations(range(len(F)),2))
   res[i,j[0]][mx]+=1
   if mx<=2:
    if j[0]not in targets or i!=(160,1,2):n+=1;continue
    t=__import__('time').time();
    ix=merge(i,j,iso)[1]; e=(1<<i[1])|(1<<i[2]);y=[1 if a<7 else -1 if a<25 else 0 for a in range(37)];v=[0]*37
    for j0 in range(25):v[ix[j0]]=1 if j0<7 else -1
    def local(F):
     for z,col in [(a,y)for a in range(25,37)]+[(a,v)for a in range(25)if a not in set(ix.values())]:
      if sum(col[w]for w in pop(F[z]))!=-2:return False
     return True

    from collections import defaultdict
    ds={}
    G=dict(iso);U=sum(1<<a for a in G)
    for w in allm(AB[j[0]]):
     rr=sum(1<<ix[u]for u in pop(w))
     if not rr&e:ds.setdefault(rr&U,[]).append(rr)
    ms=[a|b for a in allm(AB[i[0]]) if not a&e for b in ds.get(a&U,())]

    # Missing k=2 zero of Y disjoint from both pivots of Y->Z (#160), necessarily exterior to first support union.
    FF,ikk=merge(i,j,iso);allC=tuple(pop(U))
    def sup(g):return [(a,b)for a,b in combinations(g,2) if 2-(FF[a]>>b&1)-(FF[a]&FF[b]).bit_count()>0 and not(e>>a&1 or e>>b&1)]
    yp=list(range(7));zp=[ix[k]for k in range(7)];ys=sup(yp);zs=sup(zp)
    def possible(m):
     if any((m&g).bit_count()+(m>>a&1)>2 for a,g in enumerate(FF)):return False
     return all((FF[a]&FF[b]).bit_count()+(FF[a]>>b&1)<=1 for a,b in combinations(pop(m),2))

    assert ys==[(4,5)] and zs==[(11,12)] and all(2-(FF[a]>>b&1)-(FF[a]&FF[b]).bit_count()==1 for a,b in ys+zs)
    a,b=ys[0];u,v=zs[0];left=[m for m in ms if m>>a&m>>b&1 and possible(m)];right=[m for m in ms if m>>u&m>>v&1 and possible(m)]
    ext=[]
    for aa in left:
     for bb in right:
      if aa==bb:ext.append([aa]);continue
      # If either vertex already solves both quotas, a different second solvers cannot exist.
      if (aa>>u&aa>>v&1) or (bb>>a&bb>>b&1):continue
      for edge in (0,1):
       ff=list(FF)+[aa|(edge<<38),bb|(edge<<37)]
       for k in range(37):ff[k]|=((aa>>k&1)<<37)|((bb>>k&1)<<38)
       if all((ff[k]&ff[l]).bit_count()+(ff[k]>>l&1)<=2 for k,l in combinations(range(39),2)):ext.append([aa,bb,edge])

    assert (len(left),len(right),len(ext))==(2,16,20) and all(len(s)==3 and s[2]==0 for s in ext)
    def autos(key):
     A=AB[key[0]];piv=sum(1<<a for a in key[1:]);L=list(range(25));col=[(1 if a<7 else -1)+3*(piv>>a&1)for a in L];T=A,[(w,w)for w in col],L
     return [dict(z)for z in isos(T,T)]
    aut=autos(i);but=autos(j);GP=[]
    for aa,bb in product(aut,but):
     if any(aa[x]!=ix[bb[y]]for x,y in iso):continue
     pp=dict(aa);pp.update((ix[q],ix[bb[q]])for q in range(25));GP.append(tuple(pp[u]for u in range(37)))

    assert len(GP)==16
    def tr(m,g):return sum(1<<g[w]for w in pop(m))
    privL=sorted(set(range(25))-set(ix.values()))
    crossidx={(a,b):12*i+(b-25)for i,a in enumerate(privL)for b in range(25,37)}
    gpbits=[{(a,b):1<<crossidx[g[a],g[b]]for a,b in crossidx}for g in GP]
    def codeF(F):
     edges=[(u,k)for u in privL for k in pop(F[u]&~((1<<25)-1))]
     cc=sum(1<<crossidx[t]for t in edges)
     vals=[sum(v[t]for t in edges)for v in gpbits]
     if min(vals)!=cc:return []
     return [gg for gg,w in zip(GP,vals)if w==cc]
    checked=set();full39=0;ct=Counter();Fsize=39;others=[m|h<<37 for m in ms if (m&sum(1<<u for u in yp)).bit_count()<=1 and (m&sum(1<<u for u in zp)).bit_count()<=1 for h in range(4)]
    masks=[int.from_bytes(bytes(sum((others[8*k+t]>>u&1)<<t for t in range(min(8,len(others)-8*k))) for k in range((len(others)+7)//8)),'little')for u in range(39)]
    allcols=(1<<len(others))-1
    W0=np.array([[1-9*(m>>u&1)for u in range(39)]for m in others],dtype=np.int8)
    def extend(ff):
     dead=0;needs=[]
     for k in range(39):
      a=b=c0=0
      for w in pop(ff[k]):c0|=b&masks[w];b|=a&masks[w];a|=masks[w]
      dead |=c0|(b&masks[k])
      for w in range(k):
       m=masks[k]&masks[w]
       if (ff[k]&ff[w]).bit_count()+(ff[k]>>w&1)==2:dead|=m
       else:needs.append(m)
     alive=allcols^dead
     if any(not(v&alive)for v in needs):return False,0

     nn=np.frombuffer(alive.to_bytes((len(others)+7)//8,'little'),dtype=np.uint8);sel=np.flatnonzero(np.unpackbits(nn,bitorder='little')[:len(others)])
     Q=np.array([[27*(u==v)+1-9*(ff[u]>>v&1)for v in range(39)]for u in range(39)],dtype=np.int64)
     L=1024;R=exact_R(Q,L)
     assert 39*28*int(abs(R).max())<2**60
     Q1=Q@R
     assert int(abs(R).max())*39*int(abs(Q1).max())<2**60
     G=L*(R+R.T)-R.T@Q1
     assert int(abs(G).max())*(39*8)**2<2**60
     mat=W0[sel].astype(np.int64);ok=((mat@G)*mat).sum(axis=1)<=28*L**2
     
     if not ok.any():return False,0
     ok0=np.zeros(len(others),np.uint8);ok0[sel[ok]]=1;alive=int.from_bytes(np.packbits(ok0,bitorder='little').tobytes(),'little')
     if any(not(v&alive)for v in needs):return False,int(ok.sum())
     ct['probe']+=1
     sel=sel[ok];mats=W0[sel]!=1
     rhs=[60]+[14-ff[u].bit_count()for u in range(39)]+[2-(ff[u]>>v&1)-(ff[u]&ff[v]).bit_count()for u,v in combinations(range(39),2)]

     M=np.array([np.ones(len(sel),bool)]+[mats[:,u]for u in range(39)]+[mats[:,u]&mats[:,v]for u,v in combinations(range(39),2)],dtype=np.int8)
     expected,fee,price=prices[j[0],jid];assert len(sel)==expected
     z=np.zeros(len(rhs),np.int64);assert len({a for a,b in price})==len(price)
     for a,b in price:assert 0<=a<len(z)and abs(b)<2**35;z[a]=b
     assert int((M.T@z).min())>=0 and int(z@np.array(rhs,dtype=np.int64))==fee<0
     checked.add(jid);ct['cols']+=len(sel)
     return False,-2

    fid=-1;jid=-1
    for F in variants(i,j,iso):
     fid+=1
     # Read missing positive pairs and both already spanned k2 sites from every actual closure.
     for pp,ss,defect in [(yp,set(range(25)),ys),(zp,set(ix.values()),zs)]:
      pm=sum(1<<u for u in pp);rr=[(a,b,2-(F[a]>>b&1)-(F[a]&F[b]).bit_count())for a,b in combinations(sorted(pp),2)if (F[a]&F[b]).bit_count()+(F[a]>>b&1)<2]
      assert rr==[(defect[0][0],defect[0][1],1)]
      assert sorted((pm&F[v]).bit_count()for v in set(range(37))-ss)==[1]*11+[2]
     stabilizer=codeF(F)
     if not stabilizer:continue
     ct['canon37']+=1
     G=np.array([[27*(a==b)+1-9*(F[a]>>b&1)for b in range(37)]for a in range(37)],dtype=np.int64)
     if not psd(G):ct['real37']+=1;continue
     ct['pos37']+=1
     for aa,bb,edge in ext:
      if (aa,bb)!=min((tr(aa,g),tr(bb,g))for g in stabilizer):continue
      ff=list(F)+[aa|(edge<<38),bb|(edge<<37)]
      for k in range(37):ff[k]|=((aa>>k&1)<<37)|((bb>>k&1)<<38)
      if any((ff[k]&ff[l]).bit_count()+(ff[k]>>l&1)>2 for k,l in combinations(range(39),2)):continue
      ct['dom39']+=1;full39+=len(GP)//sum(tr(aa,g)==aa and tr(bb,g)==bb for g in stabilizer)
      g0=np.array([[1-9*(m>>k&1)for m in (aa,bb)]for k in range(37)],dtype=np.int64)
      if not psd(np.block([[G,g0],[g0.T,np.array([[28,1-9*edge],[1-9*edge,28]])]]).astype(np.int64)):ct['real39']+=1
      else:
       jid+=1;ct['pos39']+=1
       okay,co=extend(ff)
       if okay:ct['eligible']+=1;ct['cols']+=co
       else:ct['strict' if co==-2 else 'empty']+=1


    assert fid+1==2304 and full39=={135:3008,147:5376}[j[0]]
    assert checked=={k for (t,k) in prices if t==j[0]} and ct['pos37']=={135:66,147:100}[j[0]] and ct['pos39']=={135:26,147:70}[j[0]] and ct['eligible']==0
    done.add(j[0])
    print('spectra',i,j,ct,flush=True)
    r=0
    print('BOARD',n,i,j,r,round(__import__('time').time()-t,3),flush=True);n+=1
    if r:recv[i].add(j[0])
print('table',len(tb),'raw',sum(sum(v.values())for v in res.values()),'possible',n)
for i,n in recv.items(): print(i,len(n),sorted(n))
assert done==targets
print('PASS final tight recipients excluded',sorted(done))

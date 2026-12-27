#!/usr/bin/env python3
"""Exact signed-board test for one and two successive positive-edge reflections. No dependencies."""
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
  d=list(req);o=(1<<len(C))-1;bag=[];out=set();nc=0
  def pp(z):
   while z:b=z&-z;yield b.bit_length()-1;z-=b
  def perfect(S):
   if not S:return True
   k=S[0]
   return any((C[k][0]&C[g][0]).bit_count()==1 and perfect([j for j in S if j not in (k,g)])for g in S[1:])
  def pick(av):
   nonlocal nc
   if len(bag)==6:
    if any(d)or not perfect([p for p in bag if not cap[p]]):return
    nc+=1;out.add(tuple(sorted(C[k][1]for k in bag)));return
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
    good=True;ds=[];av2=pv
    for k in ss:
     av2&=compat[k]
     for q in pp(C[k][0]):
      ds.append(q);d[q]-=1
      if d[q]<0:good=False
      if not d[q]:av2&=~bits[q]
    if good:
     bag.extend(ss);pick(av2);del bag[-need:]
    for q in ds:d[q]+=1
  pick(o);print('cover',index,v,len(out),nc,flush=True)
  return out
 L,R=gen(0),gen(1);dist=Counter();tups=Counter();examples={}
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
  assert actualh==h
  B=[]
  for i,j in combinations(range(7),2):
   sig=[w for w in list(kn)+list(bags)if w>>i&w>>j&1]
   if len(sig)==2 and min(w.bit_count()for w in sig)==2:B.append((i,j))
  dist[h,len(B)]+=1;examples.setdefault((h,len(B)),(a,b));tups[h,len(B),sum(Q[t] for t in Q if set(t).issubset(pivs))]+=1
 expected={101:{(0,5):15,(0,6):9,(0,4):2},160:{(0,5):19,(0,6):7,(0,4):7,(0,2):1},211:{(0,6):5,(0,5):4,(0,4):3,(0,7):2,(1,6):2,(1,8):2}}
 assert dist==expected[index]
 print('sing',tt,(len(L),len(R)),dist,flush=True)
for i in sorted(tables[0]):capsets(i)

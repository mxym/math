#!/usr/bin/env python3
"""Rank 38: exclude sixteen Fano lines through one true vertex. Zhang, Yongxian.
Only exact integer operations; Python 3.10+ standard library. About one minute.
"""
from itertools import product,combinations
from collections import Counter
from math import prod
from time import monotonic
Z=(0,0,0,0);y=(1,1,0,0);F=list(product(range(7),repeat=4))
def Q(a,b):
 x,y,z,w=(v-j for v,j in zip(a,b));return (x*y+z*z+w*w)%7
allowed=(1,2,4);C=[v for v in F if Q(v,Z)in allowed and Q(v,y)in allowed]
E0=[sum(1<<j for j,b in enumerate(C)if Q(a,b)in allowed)for a in C];print(len(C),Counter(a.bit_count()for a in E0),flush=True)
order=sorted(range(len(C)),key=lambda i:(E0[i].bit_count(),i),reverse=True);C=[C[i]for i in order];E=[sum(1<<j for j,b in enumerate(C)if Q(a,b)in allowed)for a in C];best=0;count=0;t0=monotonic()

threshold=15;h=Counter();family=[];node=0
def rec(P,S):
 global node;node+=1
 if len(S)+2==threshold:
  family.append(tuple(S));return
 if P.bit_count()+len(S)+2<threshold:return
 cols=[];names=[];left=P;color=0
 while left:
  q=left;color+=1
  while q:
   b=q&-q;i=b.bit_length()-1;left^=b;q&=~(b|E[i]);cols.append(color);names.append(i)
 for k in range(len(names)-1,-1,-1):
  if cols[k]+len(S)+2<threshold:return
  i=names[k];rec(P&E[i],S+[i]);P^=1<<i
rec((1<<len(C))-1,[])
print('affine target',threshold,'cliques',len(family),'nodes',node,'sec',round(monotonic()-t0,2),flush=True)

def ortho_action():
 idx={t:i for i,t in enumerate(C)}
 def refl(x,c):
  dot=(x[0]*c[1]+x[1]*c[0]+2*x[2]*c[2]+2*x[3]*c[3])%7
  t=dot*pow(Q(c,Z),-1,7)%7
  return tuple((u-t*v)%7 for u,v in zip(x,c))
 def norm(c):return next(i for i in c if i)
 Vs=[(i,-i%7,j,k)for i,j,k in product(range(7),repeat=3)if (i or j or k)]
 roots=[v for v in Vs if norm(v)==1 and Q(v,Z)!=0]
 G=[tuple(idx[refl(v,c)]for v in C)for c in roots]+[tuple(idx[tuple((a-b)%7 for a,b in zip(y,v))]for v in C)]
 sets={tuple(sorted(xs))for xs in family};reps=[]
 while sets:
  v=min(sets);o={v};todo=[v]
  while todo:
   z0=todo.pop()
   for p in G:
    u=tuple(sorted(p[i]for i in z0))
    if u not in o:o.add(u);todo.append(u)
  assert o<=sets;sets-=o;reps.append(([Z,y]+[C[i]for i in v],len(o)))
 print('true isometry orbit sizes',sorted(len_ for t,len_ in reps),flush=True)
 return reps
true_reps=ortho_action()
LOG={1:0,2:1,4:2}
def Q(a,b):x,y,z,w=((v-q)%7 for v,q in zip(a,b));return (x*y+z*z+w*w)%7
def metric(P):return [[0]*16]+[[0]+[LOG[Q(a,b)]if i!=j else 0 for j,b in enumerate(P)]for i,a in enumerate(P)]
def gauge_maps(H,T,one=False):
 # T[pi(i),pi(j)] + g_i + g_j = H[i,j]. Fix image of infinity and its gauge c first.
 invariants=[sorted([H[i][j]for j in range(1,16)if j!=i])for i in range(16)]
 for b0 in range(16):
  for c in range(3):
   # Given pi(0)=b0, H[0,i]=0 implies g_i=-T[b0,pi(i)]-c. Compare remaining colored complete graph.
   switch=[(-x-c)%3 for x in T[b0]];switch[b0]=c
   B=[[(T[i][j]+switch[i]+switch[j])%3 for j in range(16)]for i in range(16)]
   inv=[sorted(B[i][j]for j in range(16)if j!=i and j!=b0)for i in range(16)]
   opts={i:{j for j in range(16)if j!=b0 and inv[j]==invariants[i]}for i in range(1,16)}
   def rec(k,o):
    if not o:
     p=[k[i]for i in range(16)];yield p, [switch[j]for j in p];return
    i=min(o,key=lambda i:len(o[i]))
    for j in o[i]:
     oo={u:{v for v in vals if v!=j and B[j][v]==H[i][u]}for u,vals in o.items()if u!=i}
     if all(oo.values()):yield from rec({**k,i:j},oo)
   yield from rec({0:b0},opts)
def transform(P):
 H=metric(P);G=list(gauge_maps(H,H))
 assert all(all((H[v[i]][v[j]]+s[i]+s[j])%3==H[i][j]for i in range(16)for j in range(i))for v,s in G)
 print('gauge group',len(G),flush=True)
 return H,G


fixed=[(0, 0, 0, 0), (1, 1, 0, 0), (0, 3, 4, 4), (0, 3, 3, 3), (2, 1, 1, 6), (0, 6, 1, 1), (0, 6, 6, 6), (4, 2, 2, 5), (1, 6, 1, 6), (2, 3, 1, 1), (2, 3, 6, 6), (5, 0, 5, 2), (2, 6, 1, 4), (2, 6, 3, 6), (5, 3, 0, 0)]
assert len(family)==1176 and sorted(n for _,n in true_reps)==[112,168,224,336,336]
H,G=transform(fixed);assert len(G)==1920
for P,n in true_reps:
 T=metric(P);gauge=next(gauge_maps(H,T),None);assert gauge is not None
 pi,sw=gauge
 assert all((T[pi[i]][pi[j]]+sw[i]+sw[j])%3==H[i][j]for i in range(16)for j in range(i))

def gaugeorbits(G):
 # Split a base-3 digit string into four four-digit blocks. Each lookup is the
 # exact transformed digit contribution of its four indices, not a hash.
 from array import array
 nn=3**16;seen=bytearray(nn);R=[];pw=[3**i for i in range(16)]
 LUT=[[]for _ in range(4)]
 for k in range(4):
  for t in range(81):
   a=[t//3**j%3 for j in range(4)]
   LUT[k].append(array('I',(sum(((s[4*k+j]+a[j])%3)*pw[p[4*k+j]]for j in range(4)) for p,s in G)))
 a,b,c,d=LUT
 for j in range(nn):
  if seen[j]:continue
  R.append(j)
  for i0,i1,i2,i3 in zip(a[j%81],b[j//81%81],c[j//6561%81],d[j//531441]):
   seen[i0+i1+i2+i3]=1
 assert len(R)==30522 and seen.count(1)==nn
 return R
def priceok(M,i):
 D=[j for j in range(16)if M[i][j]==4];seen=set()
 for j in D:
  if j in seen:continue
  colors={j:0};queue=[j]
  while queue:
   u=queue.pop()
   for v in D:
    if M[u][v]!=1:continue
    if v in colors:
     if colors[v]==colors[u]:return False
    else:colors[v]=1-colors[u];queue.append(v)
  for z in [0,1]:
   part=[k for k,v in colors.items()if v==z]
   if len(part)>2 or any(M[u][v]!=4 for u,v in combinations(part,2)):return False
  seen.update(colors)
 return True
orbits=gaugeorbits(G);n1=0;remain=[]
for x in orbits:
 b=[x//3**i%3 for i in range(16)]
 M=[[14 if i==j else (1,2,4)[(H[i][j]+b[i]+b[j])%3]for j in range(16)]for i in range(16)]
 m=Counter(M[i][j]for i,j in combinations(range(16),2))
 if m[2]+3*m[4]<176:continue
 n1+=1
 if all(priceok(M,i)for i in range(16)):remain.append((x,M,m))
print('phase reps',len(orbits),'count bound',n1,'local pair supports',[x for x,_,_ in remain],flush=True)
assert n1==4388 and [x for x,_,_ in remain]==[28657727,43006634]
for (x,M,m),price in zip(remain,[(-16,3,2,-2),(0,-5,6,-2)]):
 forbid=[sum(1<<j for j in range(16)if M[i][j]==1)for i in range(16)]
 four=[sum(1<<j for j in range(16)if M[i][j]==4)for i in range(16)]
 p0,p1,p4,p2=price;cols=set()
 for t in range(1<<16):
  ix=[i for i in range(16)if t>>i&1]
  if any(t&forbid[i]for i in ix):continue
  h=len(ix);a=sum((four[i]&t).bit_count()for i in ix)//2;k=h*(h-1)//2-a
  assert p0+p1*h+p4*a+p2*k<=0;cols.add((h,a,k))
 u=m[2]-(60-m[4]);gap=14*p0+64*p1+(2*m[4])*p4+u*p2
 print('end',x,dict(m),len(cols),'neighbor max',u,'integer gap',gap,flush=True)
 assert len(cols)==70 and gap==({28657727:8,43006634:40}[x])
print('PASS')

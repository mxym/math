from itertools import combinations,product
from collections import Counter

def make_splits():
 from itertools import combinations,permutations,product
 from collections import Counter,defaultdict


 V=set(range(7));mx=lambda X:sum(1<<j for j in X);parts=list(map(frozenset,combinations(V,4)))
 def eij(i,j):return (j-i)%7 not in{0,1,3}
 S=[(a,b)for a in parts for b in parts if sum(eij(i,j)for i in a for j in b)==7]
 F=[]
 for P in permutations(range(7)):
  q=tuple(next((j for j in range(7)if all(eij(i,k)==eij(P[i],j)for i in range(7))),-1)for k in range(7))
  if min(q)>=0:F.append((P,q))

 # All compatible unordered pairs of distinct split labels constitute one orbit.
 pairs={frozenset((x,y))for x,y in combinations(S,2)if len(x[0]-y[0])==len(x[1]-y[1])==1}
 A,B=S[0];C,D=next((c,d)for c,d in S if len(c-A)==len(d-B)==1)
 orbit=set()
 for p,q in F:
  for sw in (False,True):
   def part(a,b):
    return (frozenset((-q[j])%7 for j in b),frozenset((-p[i])%7 for i in a))if sw else(frozenset(p[i]for i in a),frozenset(q[j]for j in b))
   orbit.add(frozenset((part(A,B),part(C,D))))
 assert len(F)==168 and len(S)==28 and len(pairs)==84 and orbit==pairs
 tt=[]
 for T0 in combinations(product(A&C,B&D),4):
  T=frozenset(T0);l=Counter(i for i,j in T);r=Counter(j for i,j in T)
  if len(l)!=3 or len(r)!=3:continue
  if any(sum(eij(i,j)for j in h)<l[i]for i in l for h in (B,D))or any(sum(eij(i,j)for i in h)<r[j]for j in r for h in(A,C)):continue
  tt.append(T)
 assert len(tt)==5
 return A,B,C,D,tt

def make_decompositions(info):
 from itertools import combinations,permutations,product
 from collections import Counter,defaultdict

 V=set(range(8));W7=set(range(7));q=info;A,B,C,D,T=q;u,=A-C;v2,=B-D;u2,=C-A;v,=D-B
 cores=[(53,77,83,106,154,166,169,212)];Ct=Counter();rep=[]
 for wm in cores:
  W=list(wm);Wc=lambda I:sum(1<<i for i in I)
  def edge(i,j):return W[j]>>i&1
  def adj(sg,i,j):return edge(i,j)if sg==0 else edge(j,i)
  group=[]
  for p in permutations(range(8)):
   ww=[Wc(p[i]for i in V if w>>i&1)for w in W];s=set(ww)
   if s==set(W):group.append((p,tuple(W.index(w)for w in ww)))
  seen=set()
  for I in permutations(V,2):
   for J in permutations(V,2):
    if (I,J)in seen:continue
    if any(edge(i,j)!=(a==b)for a,i in enumerate(I)for b,j in enumerate(J)):continue
    # Ii = u (r+), v2 (r-); Jj = v (r-), u2 (r+)
    seen.update((tuple(p[i]for i in I),tuple(q[j]for j in J))for p,q in group)
    def options(I,J,s):
     for N in combinations(V-set(J),3):
      if not all(sum(adj(s,i,j)for j in N)==2 for i in I):continue
      P=tuple(sorted(V-set(J)-set(N)));yield N,P
    for (N1fl,P2),(N2fl,P1) in product(options(I,J,0),options(J,I,1)):
     N1,N2=set(N1fl),set(N2fl);Ct['choices']+=1
     for double1,double2 in product(P1,P2):
      o1=dict((i,sum(edge(i,j)for j in N1)+1+int(i==double1)-3)for i in P1)
      o2=dict((j,sum(edge(i,j)for i in N2)+1+int(j==double2)-3)for j in P2)
      if not set(o1.values())<={0,1}or not set(o2.values())<={0,1}:continue
      w1=[i for i in P1 if o1[i]];w2=[j for j in P2 if o2[j]];k=len(w1)
      if k!=len(w2)or k>2 or (k==2 and(double1 not in w1 or double2 not in w2)):continue
      if any(edge(i,j)for i in w1 for j in w2):continue
      # All W stations miss the entire Fano support incl the 4 signed pivots.
      if any(edge(i,j)for i in w1 for j in J)or any(edge(i,j)for i in I for j in w2):continue
      Ct['Wgates',k]+=1;rep.append((wm,I,J,N1fl,N2fl,P1,P2,double1,double2,w1,w2))
  return rep

def embed(info,cores):
 from itertools import combinations,permutations,product
 import collections
 from functools import cache
 V7=set(range(7));V8=set(range(8));A,B,C,D,Ts=info;u,=A-C;v2,=B-D;u2,=C-A;v,=D-B
 def E(i,j):return (j-i)%7 not in (0,1,3)
 Ct=collections.Counter()
 def edge(Z,i,j):
  Z[i]|=1<<j;Z[j]|=1<<i
 def valid(Z):return all((Z[i]&Z[j]).bit_count()+((Z[i]>>j)&1)<=2 for i,a in enumerate(Z)for j in range(i))
 def labelN(S,R,T,i0,j0,I,J,N,adj):
  aa=collections.Counter({i:sum(E(i,j)for j in R)for i in S});bb=collections.Counter({j:sum(E(i,j)for i in S)for j in R})
  aa.subtract(i for i,j in T);bb.subtract(j for i,j in T)
  assert aa.pop(i0)==bb.pop(j0)==2;ii,=aa.elements();jj,=bb.elements()
  return {n:(i0 if adj(I,n)else ii,j0 if adj(J,n)else jj)for n in N}
 def poslabels(I,J,N1,N2,P1,P2,W1,W2,tH,adj):
  # tH names common TT slots 16,17; each may be W or H1, with exactly k=len(W1) H1
  RR=V7-(A|C);CC=V7-(B|D);XY=list(range(16,16+tH))
  U=set(P1)-set(W1);V=set(P2)-set(W2)
  def labs(tags,xy,zj,zv,private,r):
   yes=[k for k in tags if zv(k)];assert len(yes)==1;t,=yes
   for q in permutations(r):
    d=dict(zip(sorted(set(tags)-{t})+xy,q));d[t]=private;yield d
  def glue(X,Y,xy):
   return [{**a,**b}for a in X for b in Y if all(a[z]==b[z]for z in xy)]
  R=glue(list(labs(U,XY,J[1],lambda i:adj(i,J[1]),u2,RR)),list(labs([8+j for j in V],XY,I[0],lambda j:adj(I[0],j-8),u,RR)),XY)
  K=glue(list(labs(U,XY,J[0],lambda i:adj(i,J[0]),v,CC)),list(labs([8+j for j in V],XY,I[1],lambda j:adj(I[1],j-8),v2,CC)),XY)
  for z,w in product(R,K):yield {i:(a,w[i])for i,a in z.items()}
 store=[];old=0
 for num,(wc,I,J,N1,N2,P1,P2,D1,D2,W1,W2) in enumerate(cores):
  def M(i,j):return wc[j]>>i&1
  for tc,T in enumerate(Ts):
   N1labs=labelN(A,B,T,u,v2,I[0],I[1],N1,M);N2labs=labelN(C,D,T,u2,v,J[1],J[0],N2,lambda j,i:M(i,j))
   core={('d',i):i for i in range(16)};fi={u:I[0],7+v2:I[1],u2:8+J[1],7+v:8+J[0]};q=16
   for i in range(14):
    if i not in fi:fi[i]=q;q+=1
   assert q==26
   for pl in poslabels(I,J,N1,N2,P1,P2,W1,W2,len(W1),M):
    Z=[0]*26
    for i in range(8):
     for j in range(8):
      if M(i,j):edge(Z,i,8+j)
    for i in range(7):
     for j in range(7):
      if E(i,j):edge(Z,fi[i],fi[7+j])
    all_lab={**{i:l for i,l in pl.items()if i<16},**N2labs,**{8+n:l for n,l in N1labs.items()}}
    for n,(i,j)in all_lab.items():edge(Z,n,fi[i]);edge(Z,n,fi[7+j])
    if not valid(Z):continue
    Ct['basic']+=1
    # Possible non-support core masks on the marked Fano points, used for exact d-H2 overlay/zero forest.
    if any(max((Z[s]&255).bit_count(),((Z[s]>>8)&255).bit_count())>2 or (Z[s]&255).bit_count()!=((Z[s]>>8)&255).bit_count()for s in range(16,26)):continue
    Ct['core']+=1
    z=Z+[0]*5
    for t,(i,j)in enumerate(sorted(T)):edge(z,26,27+t);edge(z,27+t,fi[i]);edge(z,27+t,fi[7+j])
    if not valid(z):continue
    Ct['fanoT']+=1
    oldt=sorted(T);Psub=[p for p in combinations(range(4),2)if oldt[p[0]][0]!=oldt[p[1]][0]and oldt[p[0]][1]!=oldt[p[1]][1]];assert len(Psub)==4
    for tc1,tc2 in permutations(Psub,2):
     common=[s for s in Psub if s not in (tc1,tc2)]
     den=[2-sum(t in s for s in common)for t in range(4)]
     def contact(allP,du,tt):
      rr=sorted(set(allP)-{du});single=[t for t in range(4)for _ in range(den[t]-int(t in tt))]
      if len(single)!=2:return
      for assign in set(permutations(single)):
       yield {du:tt,**{i:(lb,)for i,lb in zip(rr,assign)}}
     for cu,cv in product(contact(P1,D1,tc1),contact(P2,D2,tc2)):
      Z0=z[:]
      for i,tt in cu.items():
       for t in tt:edge(Z0,27+t,i)
      for j,tt in cv.items():
       for t in tt:edge(Z0,27+t,8+j)
      if not valid(Z0):continue
      Ct['allT']+=1;store.append((num,tc,pl,Z0,tuple(common)))
 print('partial graph passes:',dict(Ct));return store

def add_shared(info,cores,stored):
 from itertools import combinations,permutations,product
 from collections import Counter
 V8=set(range(8));V16=set(range(16))
 A,B,C,D,Ts=info;u,=A-C;v2,=B-D;u2,=C-A;v,=D-B
 def edge(Z,i,j):Z[i]|=1<<j;Z[j]|=1<<i
 def valid(Z):return all((Z[i]&Z[j]).bit_count()+((Z[i]>>j)&1)<=2 for i,a in enumerate(Z)for j in range(i))
 def mk(S):return sum(1<<i for i in S)
 tabs={};Cts=Counter();res=[];surv=[]
 for kk,(nr,tc,pl,Z0,con)in enumerate(stored):
  wc,I,J,N1,N2,P1,P2,D1,D2,W1,W2=cores[nr]
  ol=1
  if not ol:continue
  Cts['pre']+=1;fi={u:I[0],7+v2:I[1],u2:8+J[1],7+v:8+J[0]};o=16
  for i in range(14):
   if i not in fi:fi[i]=o;o+=1
  for mm in ([[]] if not W1 else permutations((0,1),len(W1))):
   pshared={w:pl[16+i]for i,w in enumerate(mm)}
   def opts(k):
    # each common TT site sees its two T parents, plus one N1 and one N2 when Fano H1,
    # or two of each if Fano W. Never sees either d-signed support outside those N.
    r=1 if k in pshared else 2
    for a in combinations(N1,r):
     for b in combinations(N2,r):yield tuple(8+j for j in a)+tuple(b)
   for q1,q2 in product(opts(0),opts(1)):
    Z=Z0+[0]*2
    for k,qq in enumerate((q1,q2)):
     s=31+k
     for i in qq:edge(Z,s,i)
     for t in con[k]:edge(Z,s,27+t)
     if k in pshared:
      i,j=pshared[k];edge(Z,s,fi[i]);edge(Z,s,fi[7+j])
    if not valid(Z):continue
    Cts['C']+=1;ok=1
    if not ok:continue
    Cts['overlay']+=1;res.append((kk,Z,tuple(pshared),ok))
 print('anchored 33-site histories:',Cts['C']);return res

def reject(Z,W):
 V=range(8);M=lambda i,j: (W[j]>>i)&1
 D=[(i,j)for i,j in combinations(V,2)if sum(M(i,k)*M(j,k)for k in V)==1]
 E=[(i,j)for i,j in combinations(V,2)if (W[i]&W[j]).bit_count()==1]
 qs=Counter()
 for z in Z[16:]:
  x=tuple(i for i in V if z>>i&1);y=tuple(i for i in V if z>>(8+i)&1)
  assert len(x)==len(y)<=2
  qs.update(product(x,y))
  if len(x)==2:D.remove(x);E.remove(y)
 assert len(D)==len(E)==6
 for a in D:
  if not any(all(qs[i,j]<2-M(i,j)for i in a for j in b)and all(sum(M(i,j)for j in b)<=1 for i in a)and all(sum(M(i,j)for i in a)<=1 for j in b)for b in E):
   return True
 return False

info=make_splits();cores=make_decompositions(info);olds=embed(info,cores);final=add_shared(info,cores,olds)
W=(53,77,83,106,154,166,169,212);print('5 Fano negative-contact patterns;',len(cores),'signed 016 decompositions;',len(olds),'31-site histories;',len(final),'33-site histories')
assert final and all(reject(Z,W)for _,Z,_,_ in final)
print('PASS: every remaining positive deficiency cycle has a required height-two station with no possible negative edge.')


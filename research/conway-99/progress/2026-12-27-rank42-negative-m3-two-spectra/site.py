from collections import defaultdict
from itertools import combinations
def model(key,D,trip=None,full=True):
 C,F,U,s,col,yes,no,G=D;p=14;O=list(range(15,23));H=sorted(s);N=H+O;R=key[3];u,v=key[9:11];nu=sum(key[16][:2]);var=[];lo=[];hi=[];K={};rows={};ed=lambda a,b:(min(a,b),max(a,b))
 def V(lbl,L,U):
  if lbl in K:return K[lbl]
  K[lbl]=len(var);var.append(lbl);lo.append(L);hi.append(U);return len(var)-1
 zero=V(('zero',),0,0)
 def E(a,b):
  if a==b:return zero
  k=ed(a,b)
  return V(('E',*k),int(k in yes),int(k not in no))
 def P(a,b):
  k=ed(a,b);sc=s[a if b==p else b]if p in k else None
  return V(('P',*k),sc if sc!=None else -2,sc if sc!=None else 2 if a==b==0 else 1)
 def TV(x,which):
  if which=='V':
   l,h=(1,1)if x in(u,v,R)else(-1,-1)if x==p else(0,0)if x in U else(-1,0)
  else:
   l,h=(1,1)if x in(2,3)else(1-nu,1-nu)if x==0 else(nu-1,nu-1)if x==1 else(-1,1 if nu==1 else 0)
  return V((which,x),l,h)
 def rr(lst,L,U):
  q={};s0=0
  for k,n in lst:
   j=n
   if lo[j]==hi[j]:s0+=k*lo[j];continue
   q[j]=q.get(j,0)+k
  t=tuple(sorted((j,k)for j,k in q.items()if k));L-=s0;U-=s0
  a,b=rows.get(t,(-100000,100000));rows[t]=(max(a,L),min(b,U))
 def eq(l,v):rr(l,v,v)
 for i in range(4):
  for j in range(i+1):
   for a,b,c,d in [(C[i],C[j],F[i],F[j])]+([(C[i],F[j],F[i],C[j])]if i!=j else[]):
    eq([(1,E(x,y))for x in a for y in b]+[(-1,E(x,y))for x in c for y in d],0)
 for i in H:
  for c,f in zip(C,F):
   for a,b in ((c,f),(f,c)):
    eq([(1,P(i,x))for x in a]+[(1,E(i,x))for x in b],3*int(i in b))
  for w,a,b in [('V',2,v),('V',3,u),('T',u,3),('T',v,2)]:
   eq([(1,TV(i,w)),(-1,P(i,a)),(1,E(i,b))],3*int(i==b))
   # Explicit low-field sums append word combos as extra rows for bounds propagation.
  for a,b in list(zip(C,F))+list(zip(F,C)):
   for w,x,y in (('V',2,v),('V',3,u),('T',u,3),('T',v,2)):
    eq([(1,TV(j,w))for j in a]+[(1,E(j,y))for j in a]+[(1,E(j,x))for j in b],3*int(y in a)+3*int(x in b))
  for x in (0,1,2,3):eq([(1,P(R,x))],1)
  # commutation with p when some physical anchors unnamed: those P entries each lie [-2,1]; y=z still its outside entries bounded.
  missing=10-len(U);base=len(G[i]&set(O[4:]))-4*s[i]-2
  rr([(1,P(i,x)) for x in U],base-missing,base+2*missing)
 for i in H:
  pos=[x for x in H if s[x]==1];neg=[x for x in H if s[x]==-1]+O[4:];signed=s[i];endpoint=signed==-1 and(i==p or i in U)
  lb,ub=(0,0)if signed==1 else(3,3)if endpoint else(2,2)if signed==-1 else(0,2)
  rr([(1,E(i,j))for j in pos],lb-(6-len(pos)),ub)
  rr([(1,E(i,j))for j in neg],lb+4*signed+2-(17-len(neg)),ub+4*signed+2)
  # neutral common of p,q has B=0: if q mate explicitly named can be forced at once
 for q in U:
  if s[q]!=-1:continue
  for x in G[p]&G[q]:
   if s.get(x,0)==0:
    for j in H:
     if s[j]==1:eq([(1,E(x,j))],0)
 for i in N:
  for j in N:
   if i==j:continue
   rr([(1,E(i,j))]+[(1,E(j,x))for x in G[i]],0,2)
 # exact A*V at p and C/F known coordinates with an ordinary offset: use occupancy among negative sites only as lower bounds via conditional.
 # Exact positive degree = 8 in V field; each true one of 3 pos sites U1,U2,R has no positive neighbors.
 for i,j in combinations((u,v,R),2):eq([(1,E(i,j))],0)
 if not full:return rows,lo,hi,var
 # Actual ordinary coordinates of the two new fields. The named ordinary H-neighborhoods are complete.
 oids=list(range(15,23)); flip={15+i:19+i for i in range(4)};flip.update({19+i:15+i for i in range(4)})
 sf={**dict(zip(oids[:4],C)),**dict(zip(oids[4:],F))};allv=H+oids
 hvar={i:V(('h',i),10 if i==p else 7 if i in (u,v)or(i in (2,3) and nu!=1)else 6 if i in(2,3)else 0,10 if i==p else 14-len(G[i]&set(oids)))for i in H}
 for i in H:
  rr([(1,hvar[i])]+[(-1,E(i,x))for x in H],0,36-len(H))
 delta=V(('delta',),-1,2)
 for i,j in ((u,2),(v,3)):eq([(1,hvar[i]),(-1,hvar[j]),(-1,delta)],0)
 eq([(1,hvar[0]),(1,hvar[1]),(-1,hvar[R]),(-1,delta)],10)
 def andv(A,B):
  if A==B:return A
  if lo[A]==hi[A]:return B if lo[A]else zero
  if lo[B]==hi[B]:return A if lo[B]else zero
  z=V(('and',min(A,B),max(A,B)),0,1)
  rr([(1,z),(-1,A)],-1,0);rr([(1,z),(-1,B)],-1,0);rr([(1,z),(-1,A),(-1,B)],-1,0)
  return z
 def types(w):
  Xpos=([u,v,R]if w=='V' else[2,3,0]if nu==0 else[2,3,1]if nu==2 else[2,3,trip])
  ap={};ns={};val={}
  for x in allv:
   if x in oids:
    X,Y=(2,v)if w=='V'else(u,3)
    s0=-int(X in sf[flip[x]])-int(Y in sf[x])
    sig=V(('ovalue',w,x),s0,s0)
    if s0 not in (-1,0):eq([],1)
   else:sig=TV(x,w)
   s1=int(x in Xpos);ap[x]=s1
   if x not in oids:rr([(1,sig)],1 if s1 else -1,1 if s1 else 0)
   ns[x]=V(('neg',w,x),0,0 if s1 else 1)
   eq([(1,ns[x]),(1,sig)],s1)
   val[x]=sig
  for x in allv:
   plus=[E(x,i)if i in H else V(('unseenedge',w,x),0,0 if x in oids else 1)for i in Xpos]
   if x in Xpos:
    for y in plus:eq([(1,y)],0)
   tot=[(1,y)for y in plus]+[(4,val[x])]
   # d^- = d^+ + 4 field + 4. Outside named H/O can add at most all remaining negatives.
   nz={i:andv(E(x,i),ns[i])for i in allv}
   rr(tot+[(-1,nz[i])for i in allv],-4,21)
   rr(tot+[(-1,nz[i])for i in allv]+[(1,ns[i])for i in allv],-4,21)
   if x in oids:
    # Exact unlisted negatives among ordinary positions: 28-h_U2-h_b1 minus the named O ones.
    rr(tot+[(-1,nz[i])for i in allv]+[(1,ns[i])for i in oids]+[(1,hvar[v]),(1,hvar[2])], -100,24)
  if w=='T':
   # All s values outside X are 0 except for F1..F4, where they are -1. Up to 6/13 unlisted +/minus in X remain.
   known=sum(1 for x in H if s[x]==1);kn=sum(1 for x in H if s[x]==-1)
   expr=[(s[x],val[x])for x in H]+[(-1,val[x])for x in oids[4:]]
   # For a fixed positive set, there is at most one outside positive T. Positive sites of s outside H contribute in [-1,0], except that third +; negative sites similarly.
   rr(expr,-3-(13-kn)-int(44 in Xpos),-3+(6-known)+int(44 in Xpos))
  return ns,val
 nsV,vV=types('V');nsT,vT=types('T')

 return rows,lo,hi,var
def prop(rows,lo,hi):
 queue=list(rows); dep=defaultdict(list)
 for t in queue:
  for j,a in t:dep[j].append(t)
 while queue:
  t=queue.pop();L,U=rows[t]
  amin=sum(n*(lo[i]if n>=0 else hi[i])for i,n in t);amax=sum(n*(hi[i]if n>=0 else lo[i])for i,n in t)
  if amin>U or amax<L:return None
  for i,n in t:
   mn=lo[i];mx=hi[i]
   if mn==mx:continue
   if n>0:
    cl=max(mn,mx+-((amax-L)//n));ch=min(mx,mn+((U-amin)//n))
   else:
    nn=-n;cl=max(mn,mx-(U-amin)//nn);ch=min(mx,mn+(amax-L)//nn)
   if cl>ch:return None
   if cl!=mn or ch!=mx:lo[i]=cl;hi[i]=ch;queue.extend(dep[i])
 return lo,hi
def propg(rows,low,hi,var,D,T=6):
 C,F,U,s,col,yes,no,G=D;H=sorted(s);N=H+list(range(15,23));ed=lambda i,j:tuple(sorted((i,j)));E={tuple(i[1:]):j for j,i in enumerate(var)if i[0]=='E'}
 while True:
  if not prop(rows,low,hi):return
  Y=set(yes)|{z for z,j in E.items()if low[j]==1};NN=set(no)|{z for z,j in E.items()if hi[j]==0}
  G2={x:{y for y in N if x!=y and ed(x,y)in Y}for x in N}
  ban=set()
  for x,y in combinations(N,2):
   z=ed(x,y);nc=len(G2[x]&G2[y]);lim=2-int(z in Y)
   if nc>lim:return
   if nc==2:ban.add(z)
   if nc==lim:
    ban.update(ed(j,y)for j in G2[x]-G2[y]-{y})
    ban.update(ed(j,x)for j in G2[y]-G2[x]-{x})
  tris={tuple(sorted((i,j,k)))for i,j in combinations(H,2) if 14 not in(i,j)and ed(i,j)in Y for k in G2[i]&G2[j] if k in H and k!=14}
  if len(tris)>T-3:return
  if len(tris)==T-3:
   ban.update(ed(i,j)for i,j in combinations(H,2)if 14 not in(i,j)and ed(i,j)not in Y and(G2[i]&G2[j]&set(H))-{14})
  if ban&Y:return
  changed=[E[z]for z in ban-NN if z in E]
  if not changed:return C,F,U,s,col,Y,NN,G2
  for j in changed:hi[j]=0

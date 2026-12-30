from labels import *
import labels as O
from scipy.sparse import coo_matrix
# category = -2 I, 0 B, +/-1 E; role C/c,v/c,L/c, far=F/4; pair p=#E+ neighbor, P/M known.
def work(d):
 A,t,h,G,E,opts=O.model(d); C=d[1];gs=[];owners=[]
 for a,z in enumerate(G):
  n=0
  for k in ((),(1,1),(1,-1),(-1,-1)):
   inds=[j for j,(i,pr)in enumerate(opts)if i==a and len(pr)==len(k) and sum(E[y][2]for y in pr)==sum(k)]
   if not inds:continue
   c,m,w,s=z;gs.append(('v'if c<4 else 'F',c,m,w,k,s,indices:=inds));owners.append(a)
 for e,(c,m,w)in enumerate(E):gs.append(('v'if c<4 else 'F',c,m,w,(),1,[]));owners.append(-1)
 for c,(n,qs,ic,one,ov)in enumerate(C):gs.append(('C',c,1<<((c+2)%4),0,tuple(1 if m==0 else -1 for m in qs),1,[]));owners.append(-1)
 for c in cs:gs.append(('L',c,15,-2,(),1,[]));owners.append(-1)
 nb=sum(o>=0 for o in owners); assert len(gs)-nb==16
 # row indices across groups, 1 n,2 E signs, I, bright, 4b,4 twostep; E-neighborhood exact in x. All corner geometry edge caps, with valency force fixed.
 def b(g,h):r,c,m,w,k,s,js=g;return int(r=='C'and ((c-h)%2))-int(m>>h&1)
 def cn(g,h):r,c,m,w,k,s,js=g;return int(r=='C'and (c-h)%2 or r=='L'and h in (c,(c+1)%4)or r=='v'and h==c)
 def prop(g):
  r,c,m,w,k,s,js=g
  return [1,int(w==1),int(w==-1),int(w==-2),int(bool(k))]+[b(g,l)for l in cs]+[cn(g,l)for l in cs]
 def wants(g):
  r,c,m,w,k,s,js=g
  e=abs(w)==1
  di=(8+4*w+sum(k))//2
  return [14,k.count(1),k.count(-1),di,14 if e else 7 if k else 8]+[-4-4*b(g,l)for l in cs]+[14 if r=='C'and c==l else 2-cn(g,l)for l in cs]
 # E sites receive no E, 6 or2 I (formula applies); any I only PP allowed for a neighbor to I.
 T=len(gs);val=list(t);cols=[];I=[];J=[];V=[];B=list(h)
 rr=A.tocoo();I.extend(rr.row);J.extend(rr.col);V.extend(rr.data)
 def row(v):i=len(val);val.append(v);return i
 def ent(i,j,v):I.append(i);J.append(j);V.append(v)
 def var(ub):j=len(B);B.append(ub);return j
 R=[];rp=[];pr=[prop(g)for g in gs];WN=[wants(g)for g in gs];ED={}
 for u,g in enumerate(gs):
  r,c,m,w,k,s,js=g;rs=[]
  for n in WN[u]:
   ix=row(n*(not js))
   rs.append(ix)
   for j in js:
    if n:ent(ix,j,-n)
  R.append(rs)
  if js:
   for e in range(8):
    z=row(0);ED[u,nb+e]=z
    for j in js:
     if e in opts[j][1]:ent(z,j,-1)
 def iso(g,h):r,c,m,*_=g;return m>>h&1 and (r=='F'or r=='v'and c==h)
 for u,v in combinations_with_replacement(range(T),2):
  a,g=gs[u],gs[v];r,c,m,w,k,s,_=a;R2,d,n,f,l,y,_=g
  cap=s*(s-1)//2 if u==v else s*y
  if not cap or r=='C'and not cn(g,c)or R2=='C'and not cn(a,d):continue
  if any(iso(a,h)and b(g,h)<0 or iso(g,h)and b(a,h)<0 for h in cs):continue
  if any(WN[u][i]==0 and pr[v][i] or WN[v][i]==0 and pr[u][i] for i in (1,2,3,4)):continue
  if sum(cn(a,h)*cn(g,h)for h in cs)>1:continue
  if r=='L'and R2=='L':continue
  if r=='L'and R2!='C' or r!='C'and R2=='L':
   f0,g0=(a,g) if r=='L' else(g,a);c0=f0[1];r1,c1,m1,w1,k1,s1,_=g0
   if r1=='v':
    if c1 in (c0,(c0+1)%4)or m1!=1<<next(h for h in cs if (h-c1)%2 and c0 in(h,(h-1)%4)):continue
   if r1=='F'and m1!=0:continue
  j=var(cap)
  if (u,v)in ED:ent(ED[u,v],j,1)
  for x,y0 in [(u,v),(v,u)]:
   for z,value in zip(R[x],pr[y0]):
    if value:ent(z,j,value)
 X=coo_matrix((V,(I,J)),shape=(len(val),len(B))).tocsr()
 return X,np.array(val),B

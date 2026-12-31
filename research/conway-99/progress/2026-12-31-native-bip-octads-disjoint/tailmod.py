from printer import *
from functools import cache
def emit(s,fidx,I):
 ls,L,st,Q,K=make(s);comm=(st[0][0]|st[0][1])&(st[1][0]|st[1][1]);ids=[11,12]if s==(2,0)else[8]
 one,two=divmod(fidx,len(ids));Fraw,h=list(charts(s))[ids[one]];Traw,k=list(charts(s))[ids[two]];mp={}
 for v,w in zip(*st):
  a=[i for i in ls if v&~comm&(1<<i)];b=[i for i in ls if w&~comm&(1<<i)]
  mp.update(dict(zip(a,b)));mp.update(dict(zip(b,a)))
 def swap(z):return mask(mp.get(i,i)for i in ls if z>>i&1)
 F=[p|st[0][int(j>=3)]for j,p in enumerate(Fraw)];T=[swap(p|st[0][int(j>=3)])for j,p in enumerate(Traw)]
 S=F[:];pos=[]
 for j in I:
  if T[j] in F and T.count(T[j])==F.count(T[j])==1:pos.append(F.index(T[j]))
  else:pos.append(len(S));S.append(T[j])
 n=len(S);cut=[(a,b)for a in range(6)for b in range(6,n)if a not in pos and not S[a]&S[b]]
 assert all(i//3==I[0]//3 for i in I) # added roots belong to the same hand
 for u in range(1<<len(cut)):
  A=[[0]*n for i in range(n)]
  if h:
   a,b=divmod(h-1,3);A[a][3+b]=A[3+b][a]=1
  for j,(a,b) in enumerate(cut):
   if u>>j&1:A[a][b]=A[b][a]=1
  if any(dot(A[i],A[j])>2-A[i][j]for i,j in combinations(range(n),2)):continue
  if any(sum(aa*(m>>j&1)for aa,m in zip(row,S))+4*(S[i]>>j&1)>4 for i,row in enumerate(A)for j in ls):continue
  yield u,S,pos,T,A,k
@cache
def setup(s):
 K,rows,b,H,U,st,Q=build(s);return K,rows,b,H,U,st
def makecase(s,I,S,pos,T,A,k2):
 Ks,M,b,H,U,st=setup(s);n=len(H);nS=len(S);R=range(n);root=range(nS);size=list(map(len,[Ks]))[0]
 Y=[[m>>j&1 for j in R]for m in S]
 y=[[9*x-2 for x in rr]for rr in Y]
 G=[r+list(c)for r,c in zip(H,zip(*y))]+[y[i]+[27*(i==j)+1-9*A[i][j]for j in root]for i in root]
 gi=invert(G)
 if gi is None:return
 Yk=[[9*(m>>i&1)-2 for i in R]+[0]*nS for m in Ks];Tc=[[0]*n+[1-9*(t>>i&1)for i in root]for t in range(1<<nS)]
 PA=[prep(gi,z)for z in Yk];PB=[prep(gi,z)for z in Tc];col=[];l,r=st[0];v,w=st[1];pr=mask(pos)
 for j,m in enumerate(Ks):
  lo=m&(l|r);hi=m&(v|w)
  if lo in (l,r) or hi in (v,w)and T.count(m)<=S.count(m):continue
  forb=mask(i for i,f in enumerate(S)if m&f);allowed=((1<<nS)-1)^forb;t=allowed
  while True:
   if (lo or pc(t&63) in (2,3))and (hi or pc(t&pr)<=3)and compare(PA[j],Yk[j],PB[t],Tc[t],28*gi[0]):col.append((j,t))
   if t==0:break
   t=(t-1)&allowed
 idx=[Ks.index(f)for f in S];br=[d-sum(row[j]for j in idx)for row,d in zip(M,b)]
 rows=[[row[j]for j,t in col]for row in M];er=[];eb=[]
 def add(row,h):er.append(list(row));eb.append(h)
 for i in root:add((t>>i&1 for j,t in col),14-sum(A[i]))
 for i,j in combinations(root,2):add((int(t&(1<<i|1<<j)==(1<<i|1<<j))for k,t in col),2-A[i][j]-dot(A[i],A[j]))
 for i,j in product(root,R):add(((t>>i&1)*(Ks[k]>>j&1)for k,t in col),4*(1-Y[i][j])-sum(A[i][p]*Y[p][j]for p in root))
 for i in range(6):
  add(((t>>i&1)*int(Ks[j]&(l|r)==0)for j,t in col),6+sum(A[i][:6])-sum(A[i][p]for p,f in enumerate(S)if f&(l|r)==0))
 for ii,q in zip(pos,I):
  deg2=int(k2!=0 and q in (divmod(k2-1,3)[0],3+divmod(k2-1,3)[1]))
  add(((t>>ii&1)*int(Ks[j]&(v|w)==0)for j,t in col),6+deg2-sum(A[ii][p]for p,f in enumerate(S)if f&(v|w)==0))
 for k,m in enumerate(Ks):
  if m&(v|w) in (v,w):add((j==k for j,t in col),T.count(m)-S.count(m))
 return rows+er+[[-v for v in rr]for rr in er],br+eb+[-z for z in eb],col

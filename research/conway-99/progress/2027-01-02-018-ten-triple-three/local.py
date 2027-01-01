def sat(A,X,C,q,v):# for each local q chart, can its 8 ext q-values and old values fit the common h3 station?
 hi=[m for m in C if pc(m)>2]
 if any(pc(m&q)>2 for m in hi):return False
 # old common-neighbour residual among q/triple/twopair, when the three single vertices selected
 need={s((a,b)):2-(A[a]>>b&1)-pc(A[a]&A[b])-sum((h>>a&1)*(h>>b&1)for h in [q]+hi)for a,b in combinations(range(18),2)}
 if min(need.values())<0 or any(need[m]<v.count(m)for m in v):return False
 if any(need[m]<1 for m in C if pc(m)==2):return False
 P0=pc(q&X&P);M0=pc(q&X&N)
 w0=defaultdict(list)
 for i,x in enumerate(C):w0[x].append(1 if i<4 else -1)
 for g in product(*([0]+w0[m] for m in v)):
  if any(sum(g[i]!=0 for i in range(3) if v[i]==m)>len(w0[m])for m in set(v)):continue
  if any(len(w0[m]) and v.count(m)-sum(g[i]!=0 for i in range(3)if v[i]==m)+len(w0[m])>need[m]for m in set(v)):continue
  plus=g.count(1);minus=g.count(-1)
  if P0+plus!=M0+minus or P0+plus>2 or 3-P0+minus>3:continue
  return True
 return False

def feasible(A,X,F,g,T,B):
 S=A+[0]*9;F=tuple(F);S[26]=T
 for v,f in enumerate(F+(T,),18):
  S[v]=f
  for i in loc(f):S[i]|=1<<v
 for i,m in enumerate(g,18):
  S[i]|=m<<22
  for j in loc(m):S[22+j]|=1<<i
 os=[[h+18 for h,q in enumerate(F)if q==b]+[27+i]for i,b in enumerate(B)]
 h3pos=pc(T&X&P);h3neg=pc(T&X&N)
 for mapb in product(*os):
  if len(set(mapb))<3:continue
  E=S[:]+[0]*3
  for jj,b in enumerate(B):
   v=mapb[jj]
   if v>=27:
    E[v]=b
    for i in loc(b):E[i]|=1<<v
   E[v]|=1<<26;E[26]|=1<<v
  pp=sum(18<=p<22 for p in mapb)+h3pos;nn=sum(22<=p<26 for p in mapb)+h3neg
  if pp!=nn or pp>2 or 3-h3pos+nn-h3neg>3:continue
  if any(pc(E[i]&E[j])>2-((E[i]>>j)&1) for i in range(len(E))for j in range(i) if i>=26 or j<18 and i<18):continue
  if any(pc(E[i]&E[j])>2-((E[i]>>j)&1)for i in range(18,26)for j in range(i)):continue
  pos=X&P|15<<18;neg=X&N|15<<22;ys=P^(X&P)|15<<22;ym=N^(X&N)|15<<18
  ok=True
  for p,n,h in [(pos,neg,2),(ys,ym,3)]:
   hi=[]
   for j,f in enumerate(E):
    if (1<<j)&(p|n):continue
    a=pc(f&p);b=pc(f&n)
    if max(a,b)>h:ok=False;break
    if max(a,b)==h:hi.append(j)
   if h==3 and len(hi)>1 or h==2 and any(E[j]>>i&1 for j,i in combinations(hi,2)):ok=False
  if ok:return True
 return False

import itertools as it,sys,json
pc=int.bit_count
I=range(23); Q=30; C=0b111111<<5; one=1
D=[3,5,9,6,10,12]
def partitions(A):
 if not A:yield [];return
 for j in range(1,len(A)):
  for Y in partitions(A[1:j]+A[j+1:]):yield [[A[0],A[j]]]+Y
perm=list(it.permutations(range(4)))
def pmap(m,P):return sum((m>>i&1)<<P[i] for i in range(4))
def key(X):return min(tuple(sorted(tuple(sorted(pmap(x,p) for x in E)) for E in X)) for p in perm)
parts={}
for X in partitions(D):parts.setdefault(key(X),X)
T=list(parts.values())
def board(X,choices):
 G=[0]*23
 def add(x,y):G[x]|=1<<y;G[y]|=1<<x
 for q in range(4):add(0,1+q)
 for k in range(3):
  E=X[k];L=[s for m in E for s in range(4) if m>>s&1]
  for z,m in enumerate(E):
   for t in range(4):
    if m>>t&1:add(1+t,5+2*k+z)
  for t,q in enumerate(L):
   add(1+q,11+4*k+t);add(11+4*k+t,5+2*k+(0 if t in choices[k] else 1))
 return G
def ok(G):return all(pc(a&b)<=2-(a>>j&1) for i,a in enumerate(G) for j,b in enumerate(G[:i]))
xC=[3<<(5+2*k) for k in range(3)]; xP=[15<<(11+4*k) for k in range(3)]
P=[1+(C-xC[k])+xP[k] for k in range(3)]
pairs=list(it.combinations(range(3),2))
def rep(X,choices):
 def sig(p):
  L=[]
  for E,S in zip(X,choices):
   cols=[p[s] for m in E for s in range(4) if m>>s&1]
   L.append(tuple(sorted((pmap(m,p),tuple(sorted(cols[t] for t in range(4) if ((t in S)==(h==0))))) for h,m in enumerate(E))))
  return tuple(sorted(L))
 return min(sig(p) for p in perm)
def universe():
 for h,X in enumerate(T):
  seen=set();Y=[]
  for ch in it.product(it.combinations(range(4),2),repeat=3):
   G=board(X,ch)
   if not ok(G):continue
   k=rep(X,ch)
   if k not in seen:seen.add(k);Y.append(ch)
  yield h,X,Y

def decks(G,k):
 ids=[a for a in I if (P[k]-1)>>a&1]
 rows=[4-pc(G[i]&Q) for i in ids]
 forb={ (a,b) for a,b in it.combinations(I,2) if pc(G[a]&G[b])>=2-(G[a]>>b&1)}
 cand=[]
 for js in it.combinations(range(8),4):
  K=[ids[j] for j in js];m=sum(1<<t for t in K)
  if any((a,b) in forb for a,b in it.combinations(K,2)) or any(pc(m&g)>2-(m>>i&1) for i,g in enumerate(G)):continue
  cand.append((m,js))
 S=[]
 def rec(low,used,dem,cap):
  if len(used)==5:S.append(tuple(used));return
  for r in range(low,len(cand)):
   m,js=cand[r];nd=tuple(x-+(i in js) for i,x in enumerate(dem))
   if max(nd)>4-len(used) or min(nd)<0 or any(pc(m&q)>2 for q in used):continue
   ij=list(it.combinations(js,2))
   if any(cap.get((a,b),0)>=2-pc(G[ids[a]]&G[ids[b]]) for a,b in ij):continue
   nx=cap.copy()
   for ab in ij:nx[ab]=1+nx.get(ab,0)
   rec(r+1,used+[m],nd,nx)
 rec(0,[],rows,{})
 return S

def autos23(G,k=None):
 parent={i:tuple(z for z in range(4) if (G[i]>>(z+1))&1) for i in range(5,23)}
 center={parent[i]:i for i in range(5,11)}
 for p in perm:
  idx=list(range(23));idx[1:5]=[1+x for x in p]
  for i in range(5,11):idx[i]=center[tuple(sorted(p[z] for z in parent[i]))]
  if any((idx[i]-5)//2 !=(idx[i^0]-5)//2 for i in []):continue
  for i in range(11,23):
   par=p[parent[i][0]]; cc=idx[next(a for a in range(5,11) if G[i]>>a&1)]
   arr=[j for j in range(11,23) if parent[j]==(par,) and G[j]>>cc&1]
   if len(arr)!=1:break
   idx[i]=arr[0]
  else:
   if len(set(idx))!=23:continue
   if k is not None and any((idx[5+2*k+d]-5)//2!=k for d in [0,1]):continue
   if not all(((G[i]>>j&1)==(G[idx[i]]>>idx[j]&1)) for i in I for j in range(i)):continue
   yield idx
def dkey(d,idx):return tuple(sorted(sum((m>>j&1)<<i for j,i in enumerate(idx)) for m in d))
def orbitDeck(G,k):
 D=decks(G,k);a=list(autos23(G,k));s=set();reps=[]
 for j,d in enumerate(D):
  code=tuple(sorted(d))
  if code in s:continue
  s.update(dkey(d,p) for p in a);reps.append(j)
 assert s=={tuple(sorted(d)) for d in D}
 return D,reps

def extend28(G,X,k):
 L=list(range(23,28));Y=(31<<23);G=G[:]+list(X)
 for t,m in enumerate(X):
  for i in I:
   if (m>>i)&1:G[i]|=1<<(23+t)
 A=range(28);Fneg=[Q+(Y if i==k else 0) for i in range(3)];oth=[i for i in range(3) if i!=k]
 no=[sum(1<<j for j,v in enumerate(G) if i!=j and pc(u&v)==2-(u>>j&1)) for i,u in enumerate(G)]
 W=[];sh=[];reps={}
 def rec(m,rem):
  n=[pc(m&p) for p in P];q=pc(m&Q)
  if max(n)>=5 or q>=2:return
  s=0
  for j in oth:
   if n[j]==4 and not(m&~(P[j]-1)):s=j+1;break
  if s or q<=min(n) and max(n)<=3:
   d=n[k]-q
   pool=Y
   for i in range(23):
    if m>>i&1:pool&=~no[i]
   for B in it.combinations([y for y in L if pool>>y&1],d):
    Z=sum(1<<y for y in B);v=Z|m
    if all(not(no[y]&v) for y in B) and all(pc(v&g)<=2-(v>>j&1) for j,g in enumerate(G)):
     W.append((v,s,n,q))
  while rem:
   z=rem&-rem;t=z.bit_length()-1;rem-=z;m1=m|z
   if all(pc(m1&g)<=2-(m1>>i&1) for i,g in enumerate(G)):rec(m1,rem&~no[t])
 rec(0,(1<<23)-1)

 return G,Fneg,oth,W
def verify28(G,X,k,expected,D):
 G,Fneg,oth,W=extend28(G,X,k)
 assert len(W)==expected
 row=[];target=[]
 def push(a,b):row.append(a);target.append(b)
 for j in [0]+[a+1 for a in oth]:push(lambda m,s,n,q,j=j:int(s==j),61 if j==0 else 5)
 for i,g in enumerate(G):
  push(lambda m,s,n,q,i=i:(m>>i&1),14-pc(g))
  for j in oth:
   push(lambda m,s,n,q,i=i,j=j:(m>>i&1)*int(s==j+1),4*((P[j]>>i&1)-(Fneg[j]>>i&1))+pc(g&P[j])-pc(g&Fneg[j]))
  for j in range(i):push(lambda m,s,n,q,i=i,j=j:(m>>i&1)*(m>>j&1),2-(g>>j&1)-pc(g&G[j]))
 eq=len(target)
 for j,a in enumerate(P):push(lambda m,s,n,q,j=j:int(n[j]==3 and s!=j+1),1-sum(pc(g&a)==3 for i,g in enumerate(G) if not (a|Fneg[j])>>i&1))
 for i,j in pairs:
  l=3-i-j;pres=0
  for v,g in enumerate(G):
   if ((P[i]^P[j])|(Fneg[i]^Fneg[j]))>>v&1:continue
   h=pc(g&(P[i]&~P[j]))+4*((P[j]>>v&1)-(Fneg[j]>>v&1))+pc(g&P[j])-pc(g&Q);pres+=(h-1)*(h-2)//2
  def term(m,s,n,q,i=i,j=j,l=l):
   h=n[i]+n[j]-q-pc(m&(P[i]&P[j]))
   return (h-1)*(h-2)//2*int(s in (0,l+1))
  push(term,11-pres)
 if type(D[0])==int:D=[D]
 d=dict(D)
 assert len(d)==len(D) and all(0<=i<len(row) and type(a)==int and (i<eq or a>=0) for i,a in D)
 assert sum(target[i]*a for i,a in D)<0
 fee=[(row[i],a) for i,a in D]
 assert all(sum(a*h(*z) for h,a in fee)>=0 for z in W)

def go(data):
 for t,X,Y in universe():
  if t!=2:continue
  for tag in sorted({p[0] for p in data}):
   rows=[p for p in data if p[0]==tag];k=rows[0][1]
   assert all(p[1]==k for p in rows)
   G=board(X,Y[tag]);D,rep=orbitDeck(G,k)
   assert ok(G)
   prices={v[2]:v for v in rows}
   assert set(rep)<=prices.keys() and len(prices)==len(rows)
   for idx in (range(len(D)) if set(prices)==set(range(len(D))) and '--full' in sys.argv else rep):
    _,_,_,q,v=prices[idx];verify28(G,D[idx],k,q,v)
   print('PASS',tag,'source group',k,'labelled',len(D),'orbits',len(rep),'explicit',len(rows),flush=True)

if __name__=="__main__":go(json.load(open(sys.argv[1])))

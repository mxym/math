from itertools import product,combinations
import itertools,collections as co,sys,zlib,json,struct,base64,hashlib
def cells(t,k):
 out=[]
 for di,dj in itertools.product(range(2),repeat=2):
  for si,sj in itertools.product(range(3),repeat=2):
   if k!=di+dj+si+sj or si>2*di or sj>2*dj or (di,si)>(dj,sj):continue
   H=co.Counter(); C=co.Counter()
   def put(b,f,g,x,y,i,j,n):
    key=(b,f,g,x,y,i,j)
    if n: H[key]+=n
   put(-1,1,-dj,0,0,1,0,1);put(-1,-di,1,0,0,0,1,1)
   put(1,0,0,1,1,0,0,2)
   q=20-(8*t+k)//6;assert (8*t+k)%6==0
   both=9-t
   C[-1,-1,-1]=q
   C[-1,-1,0]=18-q-di;C[-1,0,-1]=18-q-dj
   C[-1,0,0]=33-sum(C.values())
   C[0,1,1]=both;C[0,-1,1]=sj;C[0,1,-1]=si
   C[0,-1,0]=2-sj;C[0,0,-1]=2-si
   C[0,1,0]=8-both-si;C[0,0,1]=8-both-sj;C[0,0,0]=95-sum(C.values())
   for side,(d,s) in enumerate([(dj,sj),(di,si)]):
    for b,f,g,n in [(-1,-1,-1,2-d),(-1,-1,0,2+d),(0,-1,1,s),(0,-1,0,2-s),(0,0,1,3*d-s),(0,0,0,6-3*d+s)]:
     if side:f,g=g,f
     C[b,f,g]-=n;put(b,f,g,1-side,side,0,0,n)
   for (b,f,g),n in C.items():put(b,f,g,0,0,0,0,n)
   if any(v<0 for v in H.values()):continue
   assert sum(H.values())==99 and all(sum(n for v,n in H.items()if v[p]==1)==9 for p in (1,2))
   out.append(((t,k,di,si,dj,sj),H))
 return out

def t7pos():
 for al,p1,p2 in product(range(2),repeat=3):
  C=4;B=10+al;S1=(6,7+p1);S2=(12,13+p2)
  R1=[C]+[h for h in range(6,10)if h not in S1];R2=[B]+[h for h in range(12,16)if h not in S2]
  for U in combinations(range(9),4):
   rm=[0]*3;cm=[0]*3
   for u in U:rm[u//3]+=1;cm[u%3]+=1
   if rm!=[2,1,1] or cm!=[2,1,1]:continue
   A=[0]*16
   def add(i,j):A[i]|=1<<j;A[j]|=1<<i
   for e in [(2,4),(3,5),(6,7),(8,9),(2,10),(3,11),(12,13),(14,15)]:add(*e)
   for h in (C,*S1):add(1,h)
   for h in (B,*S2):add(0,h)
   for u in U:add(R1[u//3],R2[u%3])
   if any((A[i]&A[j]).bit_count()>2-((A[i]>>j)&1)for i,j in combinations(range(16),2)):continue
   P=[1,0,1,1]+[1]*6+[0]*6;Q=[0,1,1,1]+[0]*6+[1]*6
   P[1]=P[B]=-1;Q[0]=Q[C]=-1
   S=[(-1 if i<2 else 0,P[i],Q[i],(A[0]>>i)&1,(A[1]>>i)&1,int(i==0),int(i==1))for i in range(16)]
   yield A,S

def leaves(A,S):
 for c,d in product(range(4,10),range(10,16)):
  H=A.copy()+[0,0];G=S+[(-1,-1,-1,1,0,0,0),(-1,-1,-1,0,1,0,0)]
  for j,nb in [(16,[0,2,3,d]),(17,[1,2,3,c])]:
   for a in nb:H[j]|=1<<a;H[a]|=1<<j
  if any((H[i]&H[j]).bit_count()>2-((H[i]>>j)&1)for i,j in combinations(range(18),2)):continue
  yield c,d,H,G

def run(A,S,price):
 W=len(S);H=cells(7,4)[1][1].copy()
 for vv in S:H[vv]-=1
 K=[s for s,n in H.items()if n];num=[H[s]for s in K]
 assert min(num)>0 and sum(num)+W==99
 sigs=lambda s:(1,int(s[0]==-1)-int(s[0]==1),int(s[1]==1),int(s[1]==-1),int(s[2]==1),int(s[2]==-1))
 rhs=list(num);ix=[];pair={};v=[[] for _ in range(W)]
 for a,ss in enumerate(S):
  b,f,g=ss[:3];r=[14,6+4*b,1+b+3*(f==-1),3+b+3*(f==-1)+4*f,1+b+3*(g==-1),3+b+3*(g==-1)+4*g]
  ix.append(len(rhs))
  for j in range(W):
   if (A[a]>>j)&1:r=[d-z for d,z in zip(r,sigs(S[j]))]
  rhs.extend(r)
  for j in range(a+1,W):
   val=2-((A[a]>>j)&1)-(A[a]&A[j]).bit_count()
   assert val>=0
   pair[a,j]=pair[j,a]=len(rhs);rhs.append(val)
   if val==0:v[a].append(j);v[j].append(a)
 assert len(rhs)==len(price)
 left=sum(x*y for x,y in zip(rhs,price));right=0
 ban=[sum(1<<j for j in vs)for vs in v]
 P1=sum(1<<j for j,s in enumerate(S)if s[0]==0 and s[1]==1);P2=sum(1<<j for j,s in enumerate(S)if s[0]==0 and s[2]==1)
 cols=0
 for cat,se in enumerate(K):
  b,f,g,x,y=se[:5];mu=None;sg=sigs(se)
  grad=[sum(price[ix[a]+i]*q for i,q in enumerate(sg))for a in range(W)]
  for zz in product(range(2),repeat=2):
   i1=1+b+3*(f==-1)-x-sum(zz);i2=1+b+3*(g==-1)-y-sum(zz)
   if not 0<=i1<=6 or not 0<=i2<=6:continue
   pre=tuple(j for j,bit in enumerate((x,y,*zz))if bit)
   ext=[(),(16,),(17,)]if W==18 else [()]
   for v1 in combinations(range(4,10),i1):
    for v2 in combinations(range(10,16),i2):
     for ext0 in ext:
      vs=pre+v1+v2+ext0;h=sum(1<<j for j in vs)
      if b==-1 and ((f!=-1 and h&P1)or(g!=-1 and h&P2)):continue
      if any(ban[j]&h for j in vs):continue
      if any((a&h).bit_count()>2-((h>>j)&1)for j,a in enumerate(A)):continue
      score=price[cat]+sum(grad[j]for j in vs)+sum(price[pair[j,k]]for j,k in combinations(vs,2))
      mu=score if mu is None else max(mu,score);cols+=1
  assert mu is not None
  right+=num[cat]*mu
 assert left>right,(left,right)
 return left,right,cols
def main(data):
 seen=set();stats=co.Counter()
 for i,(A,S) in enumerate(t7pos()):
  if str(i) in data:ls=[(str(i),A,S)]
  else:ls=[(f'{i}/{c}/{d}',H,G)for c,d,H,G in leaves(A,S)]
  assert len(ls) in (1,25)
  for lab,H,G in ls:
   L,R,p=data[lab]
   if type(p)is str:
    raw=zlib.decompress(base64.b64decode(p));p=struct.unpack('<'+'i'*(len(raw)//4),raw)
   l,r,k=run(H,G,p);assert (l,r)==(L,R)
   assert lab not in seen;seen.add(lab);stats[(len(H),'proof')]+=1;stats[(len(H),'columns')]+=k
 assert i==39 and set(data)==seen
 print('PASS',dict(stats))
if __name__=='__main__':main({k:v for name in sys.argv[1:] for k,v in json.load(open(name)).items()})

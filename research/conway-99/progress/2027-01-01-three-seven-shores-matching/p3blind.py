from p3deep import *
def bgraphs(deg):
 n=len(deg);r=list(deg);es=[]
 def step(i):
  if i==n:
   yield tuple(es);return
  choices=[j for j in range(i+1,n) if r[j]]
  for v in combinations(choices,r[i]):
   for j in v:r[j]-=1;es.append((i,j))
   if all(0<=r[j]<=sum(r[k]>0 for k in range(i+1,n) if k!=j) for j in range(i+1,n)):yield from step(i+1)
   for j in v:r[j]+=1;es.pop()
 yield from step(0)
def g39(f,prof):
 bl,l=prof;A=graph(f);x=int(np.argmax(A[21:,21:].sum(axis=1))); c=[i for i,m in enumerate(bl) if m==1<<x];assert len(c)==2
 R=[i for i in range(11) if i not in c];d=[bl[i].bit_count() for i in R];B=np.zeros((39,39),int);B[:28,:28]=A
 for j,w in enumerate(bl):
  for i in I:
   if w>>i&1:B[28+j,21+i]=B[21+i,28+j]=1
 p,q=c;B[28+p,28+q]=B[28+q,28+p]=1
 n=0
 for es in bgraphs(d):
  n+=1;K=B.copy()
  for a,b in es:i,j=28+R[a],28+R[b];K[i,j]=K[j,i]=1
  M=2+12*np.eye(39,dtype=int)-K-K@K
  if min(M.ravel())>=0:yield es,K,M
def picks(K,M,it):
 V=[]
 for a,b,c,m in it:
  q=[a,b,c]+[21+i for i in I if m>>i&1];cent=sum(i%7==0 for i in [a,b,c]);vb=[]
  for p in combinations(range(28,39),1+cent+m.bit_count()):
   v=np.zeros(39,dtype=int);v[list(q)+list(p)]=1
   if any(M[i,j]<=0 for i,j in combinations(q+list(p),2)) or (v+K@v>2).any():continue
   vb.append(v)
  V.append(vb)
 for v,w in product(*V):
  if v@w>2:continue
  H=np.zeros((41,41),dtype=int);H[:39,:39]=K;H[39,:39]=H[:39,39]=v;H[40,:39]=H[:39,40]=w
  if (H+H@H>2+12*np.eye(41,dtype=int)).any():continue
  yield tuple(np.flatnonzero(v)[4:]-28),tuple(np.flatnonzero(w)[4:]-28)

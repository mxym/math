from math import comb
INF=1000000
def table(aMax=7,delta=5):
 t=[[INF]*45 for i in range(aMax+1)];t[0][0]=0
 for a in range(1,aMax+1):
  t[a][0]=0
  for n in range(1,45):
   if n<=a:t[a][n]=0;continue
   weights=[(k,t[a-1][n-1-k]+k*k)for k in range(min(delta,n-1,a)+1)if t[a-1][n-1-k]<INF]
   if not weights:continue
   dp={0:0}
   for _ in range(n):
    nxt={}
    for s,v in dp.items():
     for k,w in weights:
      if v+w<nxt.get(s+k,INF):nxt[s+k]=v+w
    dp=nxt
   poss=[v//2 for v,b in dp.items()if v%2==0 and b<=n*v//2];t[a][n]=min(poss,default=INF)
 A=[]
 for n in range(45):
  low=min(t[7-i][n-3*i]+3*i for i in range(min(n//3,7)+1))
  if low<INF:A.append((n,low))
 return t,A
if __name__=='__main__':
 for k in (4,5):
  t,a=table(7,k)
  print('dmax',k,[max(n for n,v in enumerate(row)if v!=INF)for row in t],a)
A=[n//7*(n//7-1)//2*7+n//7*(n%7) for n in range(22)]
assert A==[v for n,v in table(7,4)[1] if n<=21]
assert A==[v for n,v in table(7,5)[1] if n<=21]
assert table(7,4)[1][22:]==[(22,35),(23,45)]
assert table(7,5)[1][22:]==[(22,35),(23,44),(24,51),(25,60)]
# Independent verification of squared norms and all dot products used.
for d in [3,5,6]:
 for M in range(1<<(d*(d-1)//2)) if d==3 else [0]:
  gr=[[11 if i==j else 3 if i==0 or j==0 else 0 for j in range(d+1)] for i in range(d+1)];q=ii=0
  for i in range(1,d+1):
   for j in range(1,i):
    ed=(M>>ii)&1;ii+=1;q+=ed;gr[i][j]=gr[j][i]=-1-2*ed
  def dd(v,u):return sum(v[i]*u[j]*gr[i][j] for i in range(d+1)for j in range(d+1))
  ss=[-(1 if d<6 else 2)]+[1]*d;fv=[[1]+[-int(i==j)for j in range(1,d+1)]for i in range(1,d+1)]
  assert all(dd(f,f)==16 for f in fv)
  assert dd(ss,ss)==({3:20,5:16,6:8}[d]-4*q)
  if d==3 and q==1:assert min(dd(ss,f)for f in fv)==-8
  if d==5:assert all(dd(ss,f)==0 for f in fv) and all(dd(fv[i],fv[j])==4 for i in range(5)for j in range(i))
print('PASS exact split products, all relevant signed 3-neighbor diagrams and both triangle-free degree tables')

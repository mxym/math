from collections import Counter
from itertools import combinations,product
def measure(data,key,price,colored,stocks):
 a,g,fs,Q,R=data;a=a[:]
 F0,F1=(sorted(i for i,y in enumerate(f)if y>0)+sorted(i for i,y in enumerate(f)if y<0)for f in fs)
 X=sorted(set(F0)-set(F1)-set(R));Y=sorted(set(F1)-set(F0)-set(R))
 for v,m in zip(Y,key):
  for j,i in enumerate(F0):
   if m>>j&1:a[v]|=1<<i;a[i]|=1<<v
 C=sorted(set(F0)|set(F1));cc=sum(1<<i for i in C);O=sorted(set(range(99))-set(C))
 ii={i:j for j,i in enumerate(C)}
 def cv(m,vs):return sum(1<<ii[v]for j,v in enumerate(vs)if m>>j&1)
 ca={i:sum(1<<ii[j]for j in C if a[i]>>j&1)for i in C}
 def tuples(a):return [k for k in C if a>>ii[k]&1]
 profilesets=[]
 for ff in (F0,F1):
  Fs=fs[0] if ff==F0 else fs[1]
  L=range(8);Ri=range(8,16); dd=[]
  for shore in (L,Ri):
   dd.append([p for p in combinations(shore,2)if (a[ff[p[0]]]&a[ff[p[1]]]&sum(1<<i for i in ff)).bit_count()==1])
  sets=[0]+[2**x+2**y for x,y in product(L,Ri)]+[sum(2**z for z in l+r)for l,r in product(*dd)]
  P={cv(m,ff) for m in sets};profilesets.append(P)
 cf=[sum(1<<ii[i]for i in ff)for ff in (F0,F1)]
 both=cf[0]&cf[1]; rset=sum(1<<ii[i]for i in R)
 pot={n|m for n,m in product(*profilesets)if ((n^m)&both)==0}
 ps=set()
 for m in pot:
  if any((m&ca[i]).bit_count()>2-((m>>ii[i])&1)for i in C):continue
  ps.add(m)
 # Each actual 016 has a single complete external height-two matching.
 allowed=[{cv(m,ff) for m in stock}for ff,stock in zip((F0,F1),stocks)]
 ps={m for m in ps if all((m&cf[t]) in allowed[t] for t in range(2))}
 att=[]
 for v in range(99):
  q=Q[v];ep=(g[v]!=0);t0=(v>=8 and (a[v]&195).bit_count()==2);t1=(v>=8 and (a[v]&60).bit_count()==2)
  att.append(((1,q,q-g[v]) if colored else (1,g[v]))+(int(ep)+2*t0,int(ep)+2*t1))
 target=Counter((sum(1<<ii[i]for i in C if a[v]>>i&1),att[v])for v in O)
 rows={};B=[];I=[];J=[];V=[];cols=[]
 def new(kk,n):rows[kk]=len(B);B.append(n)
 for v in C:
  for ai,b in enumerate(((14,8-4*Q[v],8-4*(Q[v]-g[v]))if colored else (14,-4*g[v]))+(8+12*(v<8 and (195>>v)&1),8+12*(v<8 and(60>>v)&1))):
   new(('one',v,ai),b-sum(att[u][ai] for u in C if a[v]>>u&1))
 for v,w in combinations(C,2):new(('pair',v,w),2-((a[v]>>w)&1)-(a[v]&a[w]&cc).bit_count())
 for pos,((base,att0),n) in enumerate(target.items()):
  aks=base&rset;new(('amt',pos),n)
  for m in sorted(ps):
   if m&base!=base or m&rset!=aks:continue
   vs=tuples(m);j=len(cols);cols.append((pos,m))
   def e(kk,k=1):
    if k:I.append(rows[kk]);J.append(j);V.append(k)
   e(('amt',pos))
   for v in vs:
    for ai,k in enumerate(att0):e(('one',v,ai),k)
   for v,w in combinations(vs,2):e(('pair',v,w))
 assert len(B)>0 and price[0]==-1
 (ncol,neg),sparse=price[1]
 assert len(cols)==ncol and len({i for i,v in sparse})==len(sparse)
 Y=[0]*len(B)
 for i,v in sparse:
  assert type(i)==type(v)==int and 0<=i<len(B) and v
  Y[i]=v
 assert sum(v*y for v,y in zip(B,Y))==neg<0
 z=[0]*len(cols)
 for i,j,v in zip(I,J,V):z[j]+=Y[i]*v
 assert min(z)>=0
 return ncol

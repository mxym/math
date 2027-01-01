from itertools import combinations
def bits(a):
 while a:
  b=a&-a;yield b.bit_length()-1;a^=b
def frames(path):
 f=open(path)
 for l in f:
  if not l.startswith('FRAME '):continue
  tag=l.strip();X=[];R=[];M=[];H=[]
  for t in f:
   z=t.split()
   if z[0]=='END':break
   if z[0]=='V':a,b=[int(x,16)for x in z[1:]];M.append(a);H.append(b)
   if z[0]=='S':X.append(tuple(int(x,16)for x in z[2:]))
   if z[0]=='R':R.append(tuple(int(x,16)for x in z[3:]))
  if len(M)==99:yield (tag,X,R,M,H)

class Form:
 def __init__(self):self.n=1;self.c=[[1]];self.both={};self.seen=set()
 def var(self):self.n+=1;return self.n
 def AND(self,a,b):
  if a==1 or a==b:return b
  if b==1:return a
  if a==-1 or b==-1 or a==-b:return -1
  k=tuple(sorted([a,b]))
  if k not in self.both:
   v=self.var();self.both[k]=v;self.c.extend([[-v,a],[-v,b],[v,-a,-b]])
  return self.both[k]
 def clause(self,*vv):
  if 1 in vv:return
  a=set(vv)-{-1}
  if len(a|{-k for k in a})==2*len(a):self.c.append(sorted(a,key=abs))
 def num(self,vs,lo,hi):
  ip=vs.count(1);lo-=ip;hi-=ip;vs=[v for v in vs if abs(v)!=1];n=len(vs);lo=max(0,lo);hi=min(n,hi)
  if lo>hi:self.c.append([]);return
  if lo==0 and hi==n:return
  if n-lo<hi:vs=[-a for a in vs];lo,hi=n-hi,n-lo
  key=tuple(sorted(vs)),lo,hi
  if key in self.seen:return
  self.seen.add(key)
  if hi==0:self.c.extend([[-v]for v in vs]);return
  if n<=7:
   for c in combinations(vs,hi+1):self.c.append([-v for v in c])
   for c in combinations(vs,n-lo+1):self.c.append(list(c))
   return
  last=[];K=min(n,hi+1)
  for i,v in enumerate(vs):
   nex=[]
   for j in range(min(len(last)+1,K)):
    a=last[j] if j<len(last)else -1;b=last[j-1]if j else 1
    if a==-1:y=self.AND(b,v)
    else:
     y=self.var();self.clause(-a,y);self.clause(-b,-v,y);self.clause(-y,a,b);self.clause(-y,a,v)
    nex.append(y)
   last=nex
  if lo:self.clause(last[lo-1])
  if hi<n:self.clause(-last[hi])
def model(X,R,M,H,mode):
 f=Form();e=[[-1]*99 for i in range(99)]
 for i in range(99):
  for j in range(i):
   e[i][j]=e[j][i]=1 if M[i]>>j&1 else f.var()if H[i]>>j&1 else -1
 def card(v,k,l=None):f.num(v,k,k if l is None else l)
 dim=lambda i,s:[e[i][j]for j in bits(s)]
 p0=sum(1<<v for v in range(83,91));n0=sum(1<<v for v in range(91,99))
 bl=sum(1<<i for i in range(83)if not M[i]&p0);hh=sum(1<<i for i in range(83)if (M[i]&p0).bit_count()==2)
 for i in range(99):
  card(e[i],14)
  for p,n in X+R:
   q=int((p,n)in R);v=(p>>i&1)-(n>>i&1);pvs=dim(i,p);nvs=dim(i,n)
   card(nvs+[-s for s in pvs],len(pvs)+2*q+4*v)
   card(pvs,0,1 if q and v>0 else 3 if q else 0 if v>0 else 4 if v<0 else 2)
  val=2 if i>=83 or bl>>i&1 else -4 if hh>>i&1 else -1
  card(dim(i,hh)+[-v for v in dim(i,bl)],11+val)
 seen=set()
 def cc(i,j):
  z=tuple(sorted([i,j]))
  if z in seen:return
  seen.add(z);card([f.AND(a,b)for a,b in zip(e[i],e[j])]+[e[i][j]],2)
 for j in range(99):
  if M[j]==H[j]:
   for i in range(99):
    if i!=j:cc(i,j)
 if mode>=1:
  for p,n in X+R:
   pr=p if (p,n)in R else p|n
   for i,j in combinations(bits(pr),2):cc(i,j)
 if mode>=2:
  for i,j in combinations(range(83),2):
   if ((M[i]&M[j]).bit_count() or M[i]>>j&1)and (H[i]&H[j]).bit_count()<=18:cc(i,j)
 return f,e,cc

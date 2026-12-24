from itertools import combinations
from itertools import product
from collections import Counter
g=(1,1,1);F=list(product(range(7),repeat=3))
def dot(x,y):return sum(a*b*c for a,b,c in zip(x,y,g))%7
O=[x for x in F if next((i for i in x if i),0)==1 and not dot(x,x)]
V=[i for i,x in enumerate(F)if all(dot(x,y)for y in O)];assert len(O)==8
def diff(x,y):return tuple((a-b)%7 for a,b in zip(x,y))
Z={F[i]for i in V};G=[sum(1<<j for j,x in enumerate(F)if diff(x,y)in Z)for y in F];print("deg",len(V),flush=True)
def rank(t):
 a=[list(F[i])for i in t];d=0
 for j in range(3):
  i=next((i for i in range(d,len(a))if a[i][j]%7),None)
  if i is None:continue
  a[i],a[d]=a[d],a[i];u=pow(a[d][j],-1,7);a[d]=[(z*u)%7 for z in a[d]]
  for i in range(d+1,len(a)):
   f=a[i][j];a[i]=[(x-y*f)%7 for x,y in zip(a[i],a[d])]
  d+=1
 return d

def econfig(S,P,r):
 if not r:yield tuple(S);return
 while P.bit_count()>=r:
  b=P&-P;P^=b;i=b.bit_length()-1
  yield from econfig(S+[i],P&G[i],r-1)
rep=V[0];sets=list(econfig([0,rep],G[0]&G[rep],5))
assert len(sets)==15 and Counter(rank(s) for s in sets)=={1:1,3:14}
assert len(V)==126 and {dot(F[i],F[i]) for i in V}=={1,2,4}
def scalar(x,y):return (x[0]*y[0]+x[1]*y[2]+x[2]*y[1]+3*sum(x[i]*y[i]for i in (3,4,5)))%7
def ray(x):return min(tuple(x),tuple((-u)%7 for u in x))
def orb(x0):return sorted(set(ray(x)for x in x0))
def classify(x):return ('t' if x*x%7==1 else 'z' if x*x%7==2 else 'g')
X=(1,0,0,0,0,0)
U=orb(x for x in product(range(7),repeat=6)if scalar(x,x)==1)
def test(C):
 E=[(0,1,0,0,0,0)]+[(0,-3*dot(F[i],F[i])*4%7,1,*F[i])for i in C]
 assert all(scalar(e,e)==0 for e in E)and all(scalar(e,f)!=0 for e,f in combinations(E,2))
 assert all(not scalar(e,X)for e in E)
 def zget():
  # all outside good partners of X must avoid all K_i, otherwise 2 common flags through K_i are saturated
  return [z for z in U if classify(scalar(X,z))=='g' and all(scalar(z,e)for e in E)]
 Z=zget();b8=[]
 for e in E:
  b8.append([tuple((x+t*y)%7 for x,y in zip(X,e))for t in range(1,7)])
 count=Counter();maximum=[0]
 def triple(x,y,z):
  a=scalar(x,y);b=scalar(x,z);c=scalar(y,z)
  if not any(classify(v)=='g'for v in (a,b,c)):return True
  return (1-a*a-b*b-c*c+2*a*b*c)%7!=0
 def rec(B,opt):
  if len(B)==8:
   count['finished']+=1;maximum[0]=max(maximum[0],len(opt))
   if len(opt)>=21:
    count['pool21']+=1
    if all(sum(classify(scalar(y,z))=='t'for z in [X,*B,*opt]if z!=y)>=8 for y in B):count['sat8']+=1
    else:return
    # allow arbitrary pair type, enforce triple saturated across core
    K=[X,*B];G=[0]*len(opt)
    for i,j in combinations(range(len(opt)),2):
     if all(triple(z,opt[i],opt[j])for z in K):
      G[i]|=1<<j;G[j]|=1<<i
    def testq(S,P,r):
     if not r:return S
     if len(S)==0 and P.bit_count()<r:return None
     R=P;q=0;ord=[]
     while R:
      Y=R;q+=1
      while Y:
       bit=Y&-Y;R^=bit;Y^=bit;u=bit.bit_length()-1;Y&=~G[u];ord.append((u,q))
     for u,ncol in reversed(ord):
      if ncol<r:return None
      bit=1<<u;P^=bit
      if (f:=testq(S+[u],P&G[u],r-1)):return f
    if testq([],(1<<len(opt))-1,21):count['completion']+=1
   return
  for y in b8[len(B)]:
   if any(classify(scalar(z,y))=='z'for z in B)or any(not triple(y,z,w)for z,w in combinations(B,2)):continue
   cc=[z for z in opt if classify(scalar(y,z))!='z'and all(triple(y,z,w)for w in B)]
   rec(B+[y],cc)
 rec([],Z)
 assert count['completion']==0
 if rank(C)==1:assert count['finished']==maximum[0]==0
 else:assert (count['finished'],count['pool21'],maximum[0])==(298,2,27)
 print('PASS',C,dict(count),maximum[0],flush=True)
for C in sets:test(C)

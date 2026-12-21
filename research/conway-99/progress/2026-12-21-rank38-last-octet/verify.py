"""Last rank-38 octet. Python >=3.8 and NumPy; integer verification only."""
from itertools import combinations,permutations
from fractions import Fraction as F
from collections import Counter
import numpy as np
c=(0,3,5,6,12,15,17,18)
S=np.array([[1-2*((w>>(x//2)^x)&1)for x in range(12)]for w in c],dtype=np.int64)
def val(wing,i,x):
 # An X parent on line j has sign -s_j(x), a Y parent has sign +s_j(x).
 return int((-1 if wing==0 else 1)*S[i//2,x]==1-2*(i%2))
A=np.zeros((43,43),dtype=np.int64)
def edge(i,j,w=1):A[i,j]=A[j,i]=w
for i,j in combinations(range(3),2):edge(i,j)
for x in range(12):
 edge(0,3+x);edge(1,15+x);edge(3+x,3+(x^1));edge(15+x,15+(x^1));edge(3+x,15+x)
 for wing in (0,1):
  for i in range(16):
   if val(wing,i,x):edge(27+i,3+12*wing+x)
for i,j in combinations(range(16),2):
 u,h=divmod(i,2);v,k=divmod(j,2)
 edge(27+i,27+j,6 if u==v else 2 if int(S[u]@S[v])*(1-2*h)*(1-2*k)>0 else 0)
N=np.array([1]*27+[3]*16,dtype=np.int64)
G=27*np.diag(N)-9*A+np.outer(N,N)
ids=[i for i in range(43)if i not in (2,25)];I=G[np.ix_(ids,ids)];den=449820;n=len(ids)
def inverse_scaled(K):
 a=[[F(int(v))for v in row]+[F(i==j)for j in range(n)]for i,row in enumerate(K)]
 for i in range(n):
  r=next(k for k in range(i,n)if a[k][i]);a[i],a[r]=a[r],a[i];p=a[i][i];a[i]=[v/p for v in a[i]]
  for j in range(n):
   if j!=i and (t:=a[j][i]):a[j]=[v-t*w for v,w in zip(a[j],a[i])]
 return np.array([[int(v*den)for v in row[n:]]for row in a],dtype=np.int64)
R=inverse_scaled(I);assert np.array_equal(R@I,den*np.eye(n,dtype=np.int64))
# A certificate on 12 orbits of first/second walk counts, lifted to every
# labeled row of the orbit. No station-column orbit compression is used.
seeds=[(('F',0),-66),(('H',0,0),38),(('H',0,3),4),(('H',0,4),-2),(('H',0,5),6),(('H',0,8),2),(('H',0,9),2),(('L',0,0,0),3),(('L',0,0,1),1),(('L',0,4,0),2),(('L',0,4,1),2),(('L',0,4,8),4)]
weights={}
for pp in permutations(range(6)):
 base=[sum((w>>j&1)<<pp[j]for j in range(6))for w in c]
 for f in range(64):
  raw=[w^f for w in base];im=[w^(63 if w&32 else 0)for w in raw]
  if set(im)!=set(c):continue
  pp2=[2*pp[x//2]+((x&1)^(f>>pp[x//2]&1))for x in range(12)]
  for sw in range(2):
   ij=[2*c.index(im[i//2])+((i&1)^((raw[i//2]>>5)&1)^sw)for i in range(16)]
   for r,z in seeds:
    nm=r[0]
    k=('F',ij[r[1]])if nm=='F'else ('H',*sorted([ij[r[1]],ij[r[2]]]))if nm=='H'else ('L',r[1]^sw,pp2[r[2]],ij[r[3]])
    assert weights.setdefault(k,z)==z
lf=np.zeros(16,dtype=np.int64);qh=np.zeros((16,16),dtype=np.int64);lm=np.zeros((2,12,16),dtype=np.int64);rhs=0
for r,z in weights.items():
 if r[0]=='F':lf[r[1]]=z;rhs+=30*z
 if r[0]=='H':
  _,i,j=r;qh[i,j]=z
  rhs+=z*(36*int(i==j)+18-int(A[27+i,27+j])-sum(val(t,i,x)*val(t,j,x) for t in (0,1)for x in range(12)))
 if r[0]=='L':
  _,t,x,i=r;lm[t,x,i]=z;rhs+=z*(4+val(t,i,x))
assert rhs==704
# All arithmetic below fits signed 64-bit: 41² * 30² * max|R| < 2^51.
assert n*n*30*30*int(np.abs(R).max())<2**51
ab=[v for v in combinations(range(12),2)if v[1]!=(v[0]^1)];tag={};kept=Counter();before=Counter();best=-10**9
def make(need,cap):
 key=(need,cap)
 if key in tag:return tag[key]
 op=[(max(0,t),max(0,-t))for t in need];out=[];budget=(cap-sum(map(abs,need)))//2
 def rec(v,rem):
  if len(v)==16:out.append(v);return
  x,y=op[len(v)//2]
  for n2 in range(min(rem,3-max(x,y))+1):rec(v+[x+n2,y+n2],rem-n2)
 if budget>=0:rec([],budget)
 tab=np.array(out,dtype=np.int64).reshape((-1,16));tag[key]=tab;return tab
for j in range(-2,8):
 pairs=[(x,)for x in range(12)]if j==-2 else ab
 for a in pairs:
  for b in pairs:
   if any((u^1)in b for u in a):continue
   needs=tuple(int(v)for v in ((sum(S[:,y]for y in b)-sum(S[:,x]for x in a))//2))
   if j>=0:
    if len({-int(S[j,x])for x in a}|{int(S[j,y])for y in b})>1:continue
    sig=-int(S[j,a[0]])
    if sum(abs(q)for i,q in enumerate(needs)if i!=j)>6:continue
    # All i-j crossings have the sign selected by the word dot product.
    if any(needs[i] and int(S[i]@S[j])*needs[i]*sig<0 for i in range(8)if i!=j):continue
    kk=2*j+int(sig<0);ds=np.array([[2*int(i==(kk^1)) if i//2==j else max(0,(1-2*(i%2))*needs[i//2]) for i in range(16)]],dtype=np.int64)
   else:ds=make(needs,10 if j==-2 else 8)
   if not len(ds):continue
   who='marked'if j>=0 else 'Z'if j==-2 else 'unmarked'
   before[who]+=len(ds)
   pre=[1,1,(-8 if j==-2 else 1)]+[1-9*int(x in a)for x in range(12)]+[1-9*int(y in b)for y in range(12)]
   g=np.empty((len(ds),43),dtype=np.int64);g[:,:27]=pre;g[:,27:]=3-9*ds
   if j>=0:g[:,27+kk]+=27
   g=g[:,ids];keep=np.sum((g@R)*g,axis=1)<=28*den;w=ds[keep];kept[who]+=len(w)
   if not len(w):continue
   lin=lf+sum(lm[0,x]for x in a)+sum(lm[1,y]for y in b)
   best=max(best,int(np.max(w@lin+np.sum((w@qh)*w,axis=1))))
assert best==0 and kept==Counter(marked=672,Z=10080,unmarked=13532)
print('all labeled candidates before projection',dict(before))
print('passing individual projection',dict(kept),'maximum station score',best,'required total',rhs)


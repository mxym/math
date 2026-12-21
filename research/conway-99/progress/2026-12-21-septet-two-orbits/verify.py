"""Two septet orbit exclusions. Python >=3.8 and NumPy; integer verification only."""
from itertools import combinations,permutations
from fractions import Fraction as F
from collections import Counter
import numpy as np
import sys
c=((0,3,5,6,9,10,12),(0,3,5,6,9,10,17))[int(sys.argv[1])];m=len(c);dims=2*m
S=np.array([[1-2*((w>>(x//2)^x)&1)for x in range(12)]for w in c],dtype=np.int64)
def val(wing,i,x):
 # An X parent on line j has sign -s_j(x), a Y parent has sign +s_j(x).
 return int((-1 if wing==0 else 1)*S[i//2,x]==1-2*(i%2))
A=np.zeros((27+dims,27+dims),dtype=np.int64)
def edge(i,j,w=1):A[i,j]=A[j,i]=w
for i,j in combinations(range(3),2):edge(i,j)
for x in range(12):
 edge(0,3+x);edge(1,15+x);edge(3+x,3+(x^1));edge(15+x,15+(x^1));edge(3+x,15+x)
 for wing in (0,1):
  for i in range(dims):
   if val(wing,i,x):edge(27+i,3+12*wing+x)
for i,j in combinations(range(dims),2):
 u,h=divmod(i,2);v,k=divmod(j,2)
 edge(27+i,27+j,6 if u==v else 2 if int(S[u]@S[v])*(1-2*h)*(1-2*k)>0 else 0)
N=np.array([1]*27+[3]*dims,dtype=np.int64)
G=27*np.diag(N)-9*A+np.outer(N,N)
ids=[i for i in range(27+dims)if i not in (2,25)];I=G[np.ix_(ids,ids)];den=(39690,5384610)[int(sys.argv[1])];n=len(ids)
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
seeds=([(('Xa',0,0),-8),(('H',0,2),-2),(('H',0,3),2),(('L',0,0,2),-1),(('L',0,0,3),1),(('L',0,0,6),-1),(('L',0,0,7),1),(('L',0,8,2),-1),(('L',0,8,3),1)],[(('Xa', -1, 0), -41650), (('A', (0, 4)), -156315), (('XY', 0, 4), 199866), (('XY', 0, 5), -156315), (('A', (0, 5)), 199866), (('A', (0, 8)), 41650), (('XY', 0, 9), 41650), (('A', (0, 10)), -251137), (('Xa', -1, 10), 237999), (('XY', 0, 10), -52280), (('XY', 0, 11), -303417), (('A', (4, 8)), 1901), (('A', (4, 10)), 52280), (('A', (4, 11)), -336871), (('A', (8, 10)), 5494), (('A', (8, 11)), -347243), (('XY', 4, 4), -3803), (('XY', 4, 9), 1901), (('XY', 4, 10), -389151), (('XY', 8, 10), -399522), (('XY', 8, 11), -46786), (('Xa', 0, 4), 446355), (('Xa', 6, 0), 60756), (('gp', 0), -294970), (('gp', 4), -329606), (('gp', 8), -364704), (('gp', 10), -643795), (('F', 0), -1592761), (('H', 0, 0), 1121882), (('H', 0, 1), -697382), (('H', 0, 3), 159921), (('H', 0, 5), 138492), (('H', 0, 6), -26315), (('H', 0, 7), 466), (('H', 0, 12), 32165), (('H', 0, 13), 114498), (('L', 0, 0, 0), -954856), (('L', 0, 0, 1), -29799), (('L', 0, 0, 2), 169582), (('L', 0, 4, 0), -137672), (('L', 0, 4, 1), 336879), (('L', 0, 8, 0), 1709), (('L', 0, 8, 1), 215998), (('L', 0, 10, 0), -329880), (('L', 0, 10, 1), 688084), (('F', 4), -1680507), (('H', 4, 4), 1191518), (('H', 4, 5), -784236), (('H', 4, 6), 13436), (('H', 4, 7), -37383), (('H', 4, 8), 10816), (('H', 4, 9), 227935), (('H', 4, 10), -23947), (('H', 4, 13), 138492), (('L', 0, 0, 4), 216269), (('L', 0, 4, 4), -86677), (('L', 0, 4, 5), -890425), (('L', 0, 4, 9), 142449), (('L', 0, 8, 4), 17050), (('L', 0, 8, 5), 234085), (('L', 0, 10, 4), -337583), (('L', 0, 10, 5), 741188), (('F', 6), 88568), (('H', 6, 6), 63033), (('H', 6, 7), -627), (('H', 6, 10), -45367), (('H', 6, 11), 19519), (('H', 6, 13), -25848), (('L', 0, 0, 6), -77545), (('L', 0, 4, 7), -73743), (('L', 0, 4, 10), -16855), (('L', 0, 4, 11), -56888), (('L', 0, 8, 7), -77545), (('L', 0, 10, 6), 59500), (('L', 0, 10, 7), -162894), (('F', 12), -1490061), (('H', 12, 12), 914697), (('H', 12, 13), -350844), (('L', 0, 0, 12), 137901), (('L', 0, 4, 13), 164340), (('L', 0, 8, 12), 79848), (('L', 0, 8, 13), -978788), (('L', 0, 10, 12), -308593), (('L', 0, 10, 13), 643903)])[int(sys.argv[1])]
weights={}
for pp in permutations(range(6)):
 base=[sum((w>>j&1)<<pp[j]for j in range(6))for w in c]
 for f in range(64):
  raw=[w^f for w in base];im=[w^(63 if w&32 else 0)for w in raw]
  if set(im)!=set(c):continue
  pp2=[2*pp[x//2]+((x&1)^(f>>pp[x//2]&1))for x in range(12)]
  for sw in range(2):
   ij=[2*c.index(im[i//2])+((i&1)^((raw[i//2]>>5)&1)^sw)for i in range(dims)]
   for r,z in seeds:
    nm=r[0]
    if nm=='F':k=('F',ij[r[1]])
    elif nm=='H':k=('H',*sorted([ij[r[1]],ij[r[2]]]))
    elif nm=='L':k=('L',r[1]^sw,pp2[r[2]],ij[r[3]])
    elif nm=='Xa':k=(('Xa','Yb')[sw],c.index(im[r[1]])if r[1]>=0 else -1,pp2[r[2]])
    elif nm=='gp':k=(('gp','gq')[sw],pp2[r[1]])
    elif nm=='A':k=(('A','B')[sw],tuple(sorted(pp2[x]for x in r[1])))
    else:
     assert nm=='XY';k=('XY',pp2[r[1+sw]],pp2[r[2-sw]])
    assert weights.setdefault(k,z)==z
lf=np.zeros(dims,dtype=np.int64);qh=np.zeros((dims,dims),dtype=np.int64);lm=np.zeros((2,12,dims),dtype=np.int64);rhs=0
for r,z in weights.items():
 if r[0]=='F':lf[r[1]]=z;rhs+=30*z
 if r[0]=='H':
  _,i,j=r;qh[i,j]=z
  rhs+=z*(36*int(i==j)+18-int(A[27+i,27+j])-sum(val(t,i,x)*val(t,j,x) for t in (0,1)for x in range(12)))
 if r[0]=='L':
  _,t,x,i=r;lm[t,x,i]=z;rhs+=z*(4+val(t,i,x))
 if r[0]not in ('F','H','L'):
  nm=r[0];rhs+=z*(2 if nm=='XY' and r[1]!=r[2] else 10-m if nm in ('Xa','Yb')and r[1]==-1 else 1)
assert rhs in (64,9999800)
# All arithmetic below fits signed 64-bit: 41² * 30² * max|R| < 2^51.
assert n*n*30*30*int(np.abs(R).max())<2**51
ab=[v for v in combinations(range(12),2)if v[1]!=(v[0]^1)];tag={};kept=Counter();before=Counter();best=-10**9
def make(need,cap):
 key=(need,cap)
 if key in tag:return tag[key]
 op=[(max(0,t),max(0,-t))for t in need];out=[];budget=(cap-sum(map(abs,need)))//2
 def rec(v,rem):
  if len(v)==dims:out.append(v);return
  x,y=op[len(v)//2]
  for n2 in range(min(rem,3-max(x,y))+1):rec(v+[x+n2,y+n2],rem-n2)
 if budget>=0:rec([],budget)
 tab=np.array(out,dtype=np.int64).reshape((-1,dims));tag[key]=tab;return tab
for j in range(-2,m):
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
    if any(needs[i] and int(S[i]@S[j])*needs[i]*sig<0 for i in range(m)if i!=j):continue
    kk=2*j+int(sig<0);ds=np.array([[2*int(i==(kk^1)) if i//2==j else max(0,(1-2*(i%2))*needs[i//2]) for i in range(dims)]],dtype=np.int64)
   else:ds=make(needs,10 if j==-2 else 8)
   if not len(ds):continue
   who='marked'if j>=0 else 'Z'if j==-2 else 'unmarked'
   before[who]+=len(ds)
   pre=[1,1,(-8 if j==-2 else 1)]+[1-9*int(x in a)for x in range(12)]+[1-9*int(y in b)for y in range(12)]
   g=np.empty((len(ds),27+dims),dtype=np.int64);g[:,:27]=pre;g[:,27:]=3-9*ds
   if j>=0:g[:,27+kk]+=27
   g=g[:,ids];keep=np.sum((g@R)*g,axis=1)<=28*den;w=ds[keep];kept[who]+=len(w)
   if not len(w):continue
   lin=lf+sum(lm[0,x]for x in a)+sum(lm[1,y]for y in b)
   if j==-2:rawkeys=[('gp',a[0]),('gq',b[0]),('XY',a[0],b[0])]
   else:rawkeys=[('A',a),('B',b)]+[('Xa',j,x)for x in a]+[('Yb',j,y)for y in b]+[('XY',x,y)for x in a for y in b]
   const=sum(weights.get(k,0)for k in rawkeys)
   best=max(best,const+int(np.max(w@lin+np.sum((w@qh)*w,axis=1))))
assert rhs>72*max(0,best)
print('all labeled candidates before projection',dict(before))
print('passing individual projection',dict(kept),'maximum station score',best,'required total',rhs)


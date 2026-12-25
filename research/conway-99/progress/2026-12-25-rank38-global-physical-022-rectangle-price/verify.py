from itertools import combinations,product
from functools import lru_cache
from fractions import Fraction as F
def lowj(W,T):
 q=T-7*len(W);s=7*sum(W)
 for ww in sorted(W):
  z=min(14,max(0,q));s+=z*ww;q-=z
 return s
@lru_cache(None)
def ways(k,have):
 if not have:return [()]
 if k<4:return [tuple(range(k))]+list(combinations(range(k),k-1))
 return list(combinations(range(k),3))+list(combinations(range(k),2))
@lru_cache(None)
def pairs(k):return tuple(combinations(range(k),2))
def score(x,have):
 k=len(x);N=sum(x);ss=sum(z*z for z in x);W=[x[i]*x[j]for i,j in pairs(k)];Q=sum(W)
 base=11*N*N-22*ss+sum(min(0,2*y*(N-2*y))for y in x)
 ans=0
 for active in ways(k,have):
  T=7 if k==2 else (36 if len(active)==3 else 33) if k==3 else 92
  J=max(base,lowj(W,T));st=set(active)
  if k==4:
   for triple in combinations(range(4),3):
    ids=[h for h,p in enumerate(pairs(k))if set(p)<=set(triple)]
    J=max(J,lowj([W[h]for h in ids],37)+7*sum(W[h]for h in range(6)if h not in ids))
  a=[x[i]for i in active]
  cap=sum(a)
  Z=14*max((t*(cap-t)for r in range(len(a)+1)for v in combinations(a,r)for t in [sum(v)]),default=0)
  B=min(2*(330*Q-4*J+Z),748*Q-18*J+4*Z,660*Q-10*J+4*Z,12*sum((52 if set(p)<=st else 49)*w for p,w in zip(pairs(k),W)))
  ans=max(ans,B)
 return ans
def check(N,d):
 best=0;win=None
 for a in range(N//4+1):
  for b in range(a,(N-a)//3+1):
   for c in range(b,(N-a-b)//2+1):
    x=tuple(i for i in (a,b,c,N-a-b-c)if i)
    if len(x)<=1:continue
    v=score(x,d)
    if v>best:best=v;win=x
 return best,win,F(best,12*N*(N-1))

def square_min(n,s):
 q,r=divmod(s,n);return n*q*q+(2*q+1)*r
def identities():
 for k in range(8):
  p=(0,1,1,1,2,0,0,0)[k]
  assert 3*p<=k+2-2*(k==3)
  assert 6*p<=8-3*k+k*k-2*(k==3)
 caps=[[],[]]
 for j in range(7,56):
  S=220-4*j;Q=880-18*j-square_min(44,4*j)
  if 55*Q<S*S:continue
  assert j<=21
  for d in (0,1):caps[d].append(min((330-4*j+14*d)//6,(440-3*S+Q+56*d)//12))
 assert list(map(max,caps))==[49,52]
 for e in (33,37,41):
  z=2*e-66
  assert square_min(14,36)+square_min(19,36-z)+z>7*z
 assert all(square_min(11,e)-e>(33-e)//2 for e in range(17,34,4))
 assert [(33+99)//4,(45+99)//4,(5+363)//4]==[33,36,92]
 assert 18*22**2//99==88 and 4*22==88
if __name__=='__main__':
 identities()
 results=[check(144,d)for d in (0,1)]
 assert results==[(3801600,(48,48,48),F(200,13)),(4073540,(3,37,44,60),F(1018385,61776))],results
 for z in results:print(*z)
 costs=[[(n*n*r[2]).numerator//(n*n*r[2]).denominator for r in results]for n in (334,223)]
 assert costs==[[1716246,1839014],[765061,819788]],costs
 print("PASS width22 all-P 49/52 per U; joint all-graph R11,11 ceilings",costs)

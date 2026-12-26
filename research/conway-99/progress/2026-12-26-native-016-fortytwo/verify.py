"""Zhang, Yongxian. Exact rank-one-complement test; Python standard library."""
from collections import Counter
from math import isqrt, prod, lcm, gcd, comb
from itertools import permutations, combinations, combinations_with_replacement, product
from fractions import Fraction as F
from functools import reduce
from pathlib import Path
from json import loads
C=((2,0,4,4),(0,2,4,-4),(4,4,2,0),(4,-4,0,2))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def det(m,I):
 M=[[14*(i==j)+C[i][j]*m[j] for j in I]for i in I];k=len(I)
 return sum((-1)**sum(p[i]>p[j]for i,j in combinations(range(k),2))*prod(M[i][p[i]]for i in range(k)) for p in permutations(range(k)))
def inv(M):
 n=len(M);B=[[F(M[i][j])for j in range(n)]+[F(i==j) for j in range(n)] for i in range(n)]
 for i in range(n):
  r=next(r for r in range(i,n)if B[r][i]);B[r],B[i]=B[i],B[r]
  v=B[i][i];B[i]=[t/v for t in B[i]]
  for j in range(n):
   if i!=j:
    f=B[j][i];B[j]=[x-f*y for x,y in zip(B[j],B[i])]
 return [b[n:]for b in B]
def pop():
 autom=[p for p in permutations(range(4)) if any(all(C[i][j]==e[i]*e[j]*C[p[i]][p[j]] for i,j in combinations(range(4),2))for e in product((1,-1),repeat=4))]
 assert len(autom)==8
 pats=set();total=0
 for a in range(44):
  for b in range(44-a):
   for c in range(44-a-b):
    m=(a,b,c,43-a-b-c);total+=1
    # Sort within each orthogonal pair and put the more populated pair first;
    # decide ties by the larger first bucket.
    h=sorted((tuple(sorted(m[:2],reverse=True)),tuple(sorted(m[2:],reverse=True))),key=lambda v:(sum(v),v),reverse=True)
    canon=tuple(h[0]+h[1]);assert any(canon==tuple(m[i]for i in p) for p in autom);pats.add(canon)
 assert total==comb(46,3)
 psd=[]
 for m in sorted(pats):
  I=tuple(i for i in range(4)if m[i]);k=len(I)
  if any(det(m,J)<0 for l in range(1,k+1)for J in combinations(I,l)): continue
  assert det(m,I)>0;psd.append(m)
 assert len(psd)==68
 return psd
def cand(m):
 I=tuple(i for i in range(4) if m[i]);k=len(I);M=[m[i]for i in I]
 Q=inv([[C[i][j]+(F(14,m[i]) if i==j else 0)for j in I]for i in I])
 co=[[F(i==j,M[i])-14*Q[i][j]/(M[i]*M[j])for j in range(k)]for i in range(k)]
 den=lcm(9,*[z.denominator for r in co for z in r]);B=[[int(den*z)for z in r]for r in co]
 mu=14**((43-k)%2)*det(m,I)
 rows=[]
 for s in product(*[range(-w,w+1)for w in M]):
  if next((x for x in s if x),0)<0:continue
  u=56*den//9+sum(s[i]*s[j]*B[i][j]for i in range(k)for j in range(k))
  lo=sum(map(abs,s));hi=min(u//den,sum(w-(w-z)%2 for w,z in zip(M,s)))
  for h in range(lo,hi+1,2):
   z=mu*(u-den*h)*14*den
   if isqrt(z)**2==z:rows.append((h,s))
 return rows
def reduce1(m,L):
 I=tuple(i for i in range(4) if m[i]); pairs=list(combinations_with_replacement(range(len(I)),2))
 R=[99,16*43]+[m[i]*(14+2*m[i]) if i==j else C[i][j]*m[i]*m[j]for a,b in pairs for i,j in [(I[a],I[b])]]
 X=[[1,h]+[s[i]*s[j]for i,j in pairs]for h,s in L]
 return X,R
def maximal(N):
 def bk(R,P,X):
  if not P and not X:yield tuple(sorted(R));return
  pivot=min(P|X,key=lambda i:(-len(P&N[i]),i))
  for i in sorted(P-N[pivot]):
   yield from bk(R+[i],P&N[i],X&N[i]);P.remove(i);X.add(i)
 return sorted(bk([],set(range(len(N))),set()))
def reduce2(m,L):
 a,b=m[:2];A,B=a+7,b+7;rows=[]
 for h,(s,t) in L:
  q=F(4,9)-(h-F(s*s,A)-F(t*t,B))/14
  rows.append((h,s,t,q))
 scale=lcm(*[q.denominator for _,_,_,q in rows])
 g=reduce(gcd,[int(q*scale)for _,_,_,q in rows]);assert scale%g==0;N=scale//g
 v=sorted(set((h,u*s,u*t,z*isqrt(int(q*N)))for h,s,t,q in rows for u in(-1,1)for z in(-1,1)))
 assert all(F(y*y,N)==F(4,9)-(h-F(s*s,A)-F(t*t,B))/14 for h,s,t,y in v)
 k=len(v); neigh=[set()for _ in v];den=lcm(9,A,B,N)
 def match(p,q):
  _,s,t,y=p;_,S,T,Y=q
  return (2*(den//9)+s*S*(den//A)+t*T*(den//B)-14*y*Y*(den//N))%den==0
 assert all(match(e,e)for e in v)
 for i,j in combinations(range(k),2):
  if match(v[i],v[j]):neigh[i].add(j);neigh[j].add(i)
 cells=maximal(neigh)
 assert (N,k,sum(map(len,neigh))//2,len(cells))=={25:(4032,58,332,10),29:(1176,188,2166,48),34:(82656,80,360,16)}[a]
 X=[[1,h,s,t,y,s*s,t*t,y*y,s*t,s*y,t*y]for h,s,t,y in v]
 R=[99,688,0,0,0,a*(14+2*a),b*(14+2*b),N,0,0,0]
 return [([X[i]for i in c],R)for c in cells]
def tests():
 split={(25,18,0,0),(29,14,0,0),(34,9,0,0)};w=Counter()
 for m in pop():
  L=cand(m)
  if not L:w['empty']+=1;continue
  xs=reduce2(m,L) if m in split else [reduce1(m,L)]
  for i,(X,R)in enumerate(xs):
   w['pair' if m in split else 'one']+=1
   yield ','.join(map(str,(*m,i))),X,R
 assert w=={'empty':35,'one':30,'pair':74}, w
if __name__=='__main__':
 prices=loads(Path(__file__).with_name('prices.json').read_text());used=set()
 for key,X,R in tests():
  p=prices[key]; assert len(p)==len(R) and all(isinstance(i,int)for i in p)
  assert all(dot(row,p)>=0 for row in X) and dot(R,p)<0,key;used.add(key)
 assert used==set(prices)
 print('PASS: 15180 labelled charts; 68 PSD orbits, all full rank; 35 empty, 30 single-station and 74 multi-station exact separations; no 43.')

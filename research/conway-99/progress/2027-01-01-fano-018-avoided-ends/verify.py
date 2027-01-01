from itertools import combinations,combinations_with_replacement,product
from collections import Counter
def comp(n,c):
 if len(c)==0:
  if n==0:yield ()
  return
 for a in range(max(0,n-sum(c[1:])),1+min(n,c[0])):
  for r in comp(n-a,c[1:]):yield (a,)+r
def multiple(g,k):
 # S18, Hgrouped, Hleft,T, Yselected,Yother,Z
 tags=('S','H','H','T','Y','Y','Z');pop=(18,(4-g)*k,18-3*g-(4-g)*k,g,(8+g)*k,54+3*g-(8+g)*k,9-g)
 if min(pop)<0:return
 inc=[0,k-1,k,k,1,0,0];ht={'S':0,'H':2,'T':3,'Y':1,'Z':0}
 pool=[];rhs=[];cols=[]
 for i,(z,sz)in enumerate(zip(tags,pop)):
  if not sz:continue
  h=ht[z];ds=4 if z=='S'else 2*h
  for vv in comp(14-ds,[b-(j==i) for j,b in enumerate(pop)if j]):
   v=(ds,)+vv
   if ds>pop[0]-(i==0):continue
   if sum(q*ht[t]for t,q in zip(tags,v))!=(14 if z=='S'else 18-5*h):continue
   if sum(x*y for x,y in zip(inc,v))!=4*k-4*inc[i]:continue
   if z in ('H','T') and sum(v[1:4]):continue
   if i==1 and v[4]!=4:continue
   if i in (2,3) and v[4]!=0:continue
   if i==4 and v[2]+v[3]:continue
   pool.append((i,v))
 p=len(tags);qq=list(combinations(range(p),2));zz=list(combinations_with_replacement(range(p),2))
 for t,v in pool:cols.append([int(x==t)for x in range(p)]+[v[j]if t==i else -v[i]if t==j else 0 for i,j in qq]+[v[i]*(v[j]-(i==j))+(v[j]if t==i else 0)for i,j in zz])
 b=list(pop)+[0]*len(qq)+[2*pop[i]*(pop[j]-(i==j))for i,j in zz]
 return b,cols
def comps(t,bs):
 if len(bs)==0:
  if t==0:yield ()
  return
 for a in range(max(0,t-sum(bs[1:])),1+min(bs[0],t)):
  for r in comps(t-a,bs[1:]):yield (a,)+r
def same(gamma,signedF=False,signedN=False):
 # G short indices S+, S-, W, L. N indices S+,S-,H,Y,Z,T.
 F= ('P','M','W','L') if signedF else ('S','W','L')
 N= ('P','M','H','Y','Z','T') if signedN else ('S','H','Y','Z','T')
 G0={'P':{'H':2,'Y':5},'M':{'H':2,'Y':5},'S':{'H':4,'Y':10},'W':{'H':12-2*gamma,'Y':3+gamma,'T':gamma},'L':{'P':9,'M':9,'S':18,'H':2-gamma,'Y':41+2*gamma,'Z':9-gamma}}
 C=[(f,n)for f in F for n in N if G0[f].get(n,0)]
 K=tuple(G0[f][n]for f,n in C);p=len(C);assert sum(K)==99
 by={f:[i for i,(g,n)in enumerate(C)if g==f]for f in F}
 FD={'P':dict(P=0,M=4,W=0,L=10),'M':dict(P=4,M=0,W=0,L=10),'S':dict(S=4,W=0,L=10),'W':dict(P=0,M=0,S=0,W=0,L=14),'L':dict(P=1,M=1,S=2,W=3,L=9)}
 h=dict(P=0,M=0,S=0,H=2,Y=1,Z=0,T=3)
 def ok(n,v):
  d=Counter()
  for i,(g,k) in enumerate(C):d[k]+=v[i]
  fsign=n in ('P','M','S')
  if sum(h[k]*d[k]for k in N)!=(14 if fsign else 18-5*h[n]):return False
  if signedN:
   if (d['P'],d['M'])!=((0,4)if n=='P'else(4,0)if n=='M'else(h[n],h[n])):return False
  elif d['S']!=(4 if fsign else 2*h[n]):return False
  return True
 def cols():
  for k,(f,n) in enumerate(C):
   B=[list(comps(FD[f][g],[K[i]-(i==k)for i in by[g]]))for g in F]
   for l in product(*B):
    v=sum(l,())
    if ok(n,v):yield k,v
 labels=[('n',i)for i in range(p)]+[('a',i,j)for i,j in combinations(range(p),2)]+[('b',i,j)for i,j in combinations_with_replacement(range(p),2)]
 def lin(k,v):
  return [int(k==i)for i in range(p)]+[(v[j]if k==i else -v[i]if k==j else 0)for i,j in combinations(range(p),2)]+[v[i]*(v[j]-(i==j))+(v[j]if k==i else 0)for i,j in combinations_with_replacement(range(p),2)]
 V=list(cols());b=list(K)+[0]*(p*(p-1)//2)+[2*K[i]*(K[j]-(j==i))for i,j in combinations_with_replacement(range(p),2)]
 return b,[lin(k,v)for k,v in V]

prices={(0, 4): [(16, 17), (20, -50), (29, -6), (30, 23), (32, 7), (35, -15), (39, 37), (41, 155), (43, -70), (44, 29), (50, 13), (51, -36), (52, 2), (54, 11)], (1, 3): [(0, 7), (1, 7), (2, 7), (3, 7), (4, 7), (5, 7), (6, 7), (16, 18), (17, 42), (25, -1), (28, -1), (29, 2), (30, 1), (31, 19), (32, -9), (36, -10), (38, 7), (39, 7), (40, 2), (44, 8), (45, 9), (47, 3), (48, 2), (50, 5), (51, -3), (52, -9), (53, -2), (54, 3)], 'both': [(26, 891), (28, 145), (29, 196), (35, -617), (43, 84), (44, -126), (46, -99), (47, -146), (49, 68), (50, -135), (52, 296), (53, -162), (54, 126), (59, -724), (60, 51), (61, -36), (65, 573), (66, -515), (69, -371), (70, 382), (71, -90), (72, -174), (73, 224), (77, -137), (78, 136), (80, -52), (82, -126), (83, 342), (85, 504), (87, -43), (88, -190)]}
def check(B,sp,N,want):
 b,C=B;assert len(C)==N and all(len(c)==len(b)for c in C)
 assert len(dict(sp))==len(sp) and all(0<=i<len(b)for i,v in sp)
 dot=lambda x:sum(x[i]*v for i,v in sp)
 assert dot(b)==want<0 and min(map(dot,C))>=0
 print(N,len(sp),dot(b),min(map(dot,C)))
if __name__=='__main__':
 check(multiple(0,4),prices[0,4],26,-64)
 check(multiple(1,3),prices[1,3],73,-471)
 check(same(1),prices['both'],120,-7550)
 print('PASS: 3/2 distinct axes; no double avoidance with a triple-height site')

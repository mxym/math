#!/usr/bin/env python3
"""Exact marked + isolate replay: e=5, two P3 on each shore, D=10, H=29."""
from itertools import product
from collections import Counter
# P: A,a,b,B,c,d,u,v ; N: C,e,f,D,g,h,x,y.
left=[(0,1),(0,2),(3,4),(3,5),(6,7)];right=left
adj0=[0]*16
for ss in(0,8):
 for i,j in left:adj0[ss+i]|=1<<(ss+j);adj0[ss+j]|=1<<(ss+i)
base=[[0]*8 for i in range(8)]
for i,j in ((0,2),(1,2),(2,0),(2,1), (0,5),(2,5),(1,3),(1,4), (3,1),(4,1),(5,0),(5,2)):
 base[i][j]=1
# good orientations: clean cap is at center/leaf1/leaf2;
# bad r1 sharing end must be second leaf because first one's old cap consumed.
def good():
 for i in range(3):yield tuple((int(i==j),)*2 for j in range(3))
def bad():
 yield ((0,0),)*3
 for i in range(2):
  yield tuple(tuple(int(j==(i if k in(0,2)else 1-i))for j in range(2))for k in range(3))
grid=(((0,0),(0,0)),((1,0),(0,1)),((0,1),(1,0)))
stats=Counter();alive=[]
weights=(2,1,1,2,1,1,1,1)
# u-vectors in sign of original f at a marked vertex.
ownbase=(4,1,1,4,1,1,2,2)
def flags_cross(C):
 return [C[a][c]+C[a][d]+C[b][c]+C[b][d] for a,b in left for c,d in right]
for x in product((0,1),repeat=9):
 cor=[x[3*i:3*i+3]for i in range(3)]
 fs=[cor[a][c]+cor[a][d]+cor[b][c]+cor[b][d]for a,b in ((0,1),(0,2))for c,d in((0,1),(0,2))]
 if max(fs)>2 or fs.count(1)!=1:continue
 for A,B,C,D,E in product(good(),bad(),good(),bad(),grid):
  M=[r[:]for r in base]
  for a,Y in ((0,A),(3,B),(6,E)):
   for i,row in enumerate(Y):M[a+i][6:]=row
  for a,Y in ((0,C),(3,D)):
   for i,row in enumerate(Y):
    for j,v in enumerate(row):M[6+j][a+i]=v
  for i,row in enumerate(cor):M[3+i][3:6]=row
  ci=flags_cross(M)
  if ci.count(0)!=10 or ci.count(1)!=1 or max(ci)>2:continue
  q=tuple(sum(row)for row in M)
  qq=tuple(sum(M[i][j]for i in range(8))for j in range(8))
  if any(h>6-(i%3!=0 or i==6) for i,h in enumerate(q)) or any(h>6-(i%3!=0 or i==6) for i,h in enumerate(qq)):continue
  # exact old opposite quotas are 6 at i=0,3 and 5 else.
  if any(v>(6 if i in(0,3)else 5)for i,v in enumerate(q))or any(v>(6 if i in(0,3)else 5)for i,v in enumerate(qq)):continue
  stats['grids']+=1
  A0=adj0[:]
  for i,row in enumerate(M):
   for j,v in enumerate(row):
    if v:A0[i]|=1<<(8+j);A0[8+j]|=1<<i
  if any((A0[i]&A0[j]).bit_count()>2-(A0[i]>>j&1)for i in range(16)for j in range(i+1,16)):continue
  stats['codegrees']+=1
  u=[ownbase[i]+sum(M[i][j]*weights[j]for j in range(8))-5 for i in range(8)]
  v=[ownbase[j]+sum(M[i][j]*weights[i]for i in range(8))-5 for j in range(8)]
  if sum(t*t for t in u+v)>42 or max(map(abs,u+v))>3:continue
  stats['energy']+=1
  alive.append((M,u,v,A0))
print(stats)


from itertools import combinations
def viable(w,A0,only_H0=False):
 ids=[i for i,x in enumerate(w)if abs(x)>=2]
 for width in range(1,min(4,len(ids))+1):
  for U in combinations(ids,width):
   n=tuple(-1 if w[i]>0 else 1 for i in U)
   C=sum(n)
   T=42+23*len(U)+2*sum(n[k]*7*w[i]for k,i in enumerate(U))+2*sum(n[k]*n[j]*(2-7*(A0[i]>>U[j]&1))for k,i in enumerate(U)for j in range(k+1,len(U)))
   d=[x+sum(n[k]*(3*(i==j)-(A0[i]>>j&1))for k,i in enumerate(U))for j,x in enumerate(w)]
   m=(C+4)//9
   T=T-22*C*m+99*m*m; C-=9*m
   d=[x+m for x in d]
   if C<0:C=-C;d=[-x for x in d]
   if T<11*C or sum(x*(x+1) for x in d)>T-11*C:return ("defect",U,C,T,d)
   if (C,T)==(0,14):return ("native014",U,C,T,d)
   if (C,T)==(0,28)and(max(map(abs,d))>2 or d.count(-2)>1 or d.count(2)>1):return ("native028-double",U,C,T,d)
   if (C,T)==(1,23)and(any(x in(-2,2)for x in d)or max(d)>3 or min(d)<-1 or d.count(3)>1 or(3 in d and 1 in d)):return ("native123",U,C,T,d)
   if (C,T)==(2,22)and only_H0:return ("H0",U,C,T,d)
 return None
rejs=Counter();sur=[]
for M,u,v,A0 in alive:
 w=u+[-x for x in v];bad=viable(w,A0)
 if bad:rejs[bad[0]]+=1
 else:sur.append((M,u,v,A0))
print(rejs,"survive",len(sur))


from itertools import combinations
pairs=list(combinations(range(8),2))
def one_side(B,As,At,max_out=1000):
 # B known 8x8 from marked points of the opposite sign (rows)
 # to marked points of the desired isolate's sign (columns).
 need=tuple((6 if i in (0,3)else 5)-sum(row)for i,row in enumerate(B))
 cp=[2-(As[i]>>j&1)-(As[i]&As[j]).bit_count()-sum(B[i][k]*B[j][k]for k in range(8))for i,j in pairs]
 cand=[]
 for b in range(256):
  n=b.bit_count()
  if n>4:continue
  if any(not need[i] and b>>i&1 for i in range(8)):continue
  if any((As[i]&b).bit_count()>2-(b>>i&1)for i in range(8)):continue
  if any(sum(B[i][j]*(b>>i&1) for i in range(8))>2 for j in range(8)):continue
  pp=tuple(k for k,(i,j)in enumerate(pairs) if b>>i&1 and b>>j&1)
  if any(cp[k]<=0 for k in pp):continue
  inds=tuple(i for i in range(8)if b>>i&1)
  cand.append((b,inds,pp))
 req0=sum(need)
 res=[]
 def go(t,lo,n,c,used):
  if len(res)>=max_out:return
  if not t:
   if not any(n):res.append(used)
   return
  for k in range(lo,len(cand)):
   b,inds,pp=cand[k]
   if any(n[i]<=0 for i in inds) or any(c[i]<=0 for i in pp):continue
   if any((b&x).bit_count()>2 for x in used):continue
   rem=tuple(x-(b>>i&1) for i,x in enumerate(n))
   if max(rem)>t-1 or sum(rem)>(t-1)*4:continue
   for i in pp:c[i]-=1
   go(t-1,k,rem,c,used+(b,))
   for i in pp:c[i]+=1
 go(6,0,need,cp,())
 return cand,res
marked=(6,5,5,6,5,5,5,5)
for j,(M,u,v,A0) in enumerate(sur):
 B=tuple(zip(*M)); internal=tuple(x&255 for x in A0[:8])
 a,b=one_side(M,internal,internal)
 c,d=one_side(B,internal,internal)
 print(j,len(a),len(b),len(c),len(d),b[:2],d[:2])

assert stats == {'grids':720,'codegrees':204,'energy':186}
assert rejs == {'defect':174,'native028-double':4}
assert len(sur)==8
for M,u,v,A0 in sur:
    internal=tuple(x&255 for x in A0[:8])
    assert one_side(M,internal,internal)[1]==[]
    assert one_side(tuple(zip(*M)),internal,internal)[1]==[]
print('H29 PASS: 720 -> 204 -> 186 -> 8 -> 0')

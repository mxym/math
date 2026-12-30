"""Complete eight-split four-core and one-station certificates, standard library only."""
from itertools import combinations,product
from math import lcm,comb
from fractions import Fraction as F
from collections import Counter

def bits(a):return (i for i in range(a.bit_length())if a>>i&1)
def inv(mat):
 n=len(mat);a=[[F(y)for y in row]+[F(i==j)for j in range(n)]for i,row in enumerate(mat)]
 for i in range(n):
  t=a[i][i];assert t>0
  a[i]=[v/t for v in a[i]]
  for j in range(n):
   if j!=i:
    t=a[j][i];a[j]=[v-t*w for v,w in zip(a[j],a[i])]
 return [r[n:]for r in a]
cols=(43,86,89,101,149,172,178,202)
G=[sum(1<<(8+j)for j,c in enumerate(cols)if c>>i&1)for i in range(8)]+list(cols)
S=[]
for a,b in product(range(256),repeat=2):
 if a.bit_count()!=4 or b.bit_count()!=4:continue
 q=a|b<<8
 if q>(q^65535):continue
 d=[(g&(q if q>>v&1 else q^65535)).bit_count()for v,g in enumerate(G)]
 if 4 not in d and sum(d[i]for i in bits(a))>=11:S.append((a^255)|b<<8)
assert len(S)==9
V=[[1-2*(s>>i&1)for i in range(16)]for s in S]
K=[[27*(i==j)+1-9*(g>>j&1)for j in range(16)]for i,g in enumerate(G)]
I=inv(K);d=lcm(*(x.denominator for row in I for x in row));B=[[int(v*d)for v in row]for row in I];assert d==14805
native=[[63*sum(V[i][v]*I[v][w]*V[j][w]for v,w in product(range(16),repeat=2))/4 for j in range(9)]for i in range(9)]

assert all((235*v).denominator==1 for row in native for v in row)
L=[[int(v*235)for v in row]for row in native]

def psd(G):
 m=[r[:]for r in G];d=1;n=len(m)
 for i in range(n):
  p=m[i][i]
  if p<0:return False
  if p==0:
   if any(m[j][i]for j in range(i+1,n)):return False
   continue
  for j in range(i+1,n):
   for k in range(i+1,n):
    t=p*m[j][k]-m[j][i]*m[i][k];assert t%d==0;m[j][k]=t//d
  d=p
 return True

T=Counter();M=Counter();log=[]
def rec(used,signs,mat,last=0):
 # L is native Gram x235. mat uses actual oriented midpoint units, diag14, cross normalized +3.
 n=len(used);M[n]+=1
 if n==8:
  log.append((tuple(used),tuple(signs),tuple(mat[j][i]for j in range(4,n)for i in range(4,j))));return
 for k in range(last,9):
  if k in used:continue
  us=[*used,k]
  for sg in (1,-1):
   sgs=signs+[sg]
   for ed in product((0,-3,3),repeat=n-4):
    r=[3]*4+list(ed);new=[q+[z]for q,z in zip(mat,r)]+[r+[14]]
    zq=[[235*new[i][j]-sgs[i]*sgs[j]*L[us[i]][us[j]]for j in range(n+1)]for i in range(n+1)]
    T[n+1]+=1
    if psd(zq):rec(us,sgs,new,k+1)
for a in combinations(range(9),4):
 for sig in product((1,-1),repeat=3):
  ss=[1,*sig];q=[[235*14*(i==j)-ss[i]*ss[j]*L[a[i]][a[j]]for j in range(4)]for i in range(4)]
  T[4]+=1
  if psd(q):rec(list(a),ss,[[14*int(i==j)for j in range(4)]for i in range(4)])

assert [T[i]for i in range(4,9)]==[1008,8160,25476,44442,30780]
assert [M[i]for i in range(4,9)]==[816,2008,2296,992,16]
assert len(log)==16;print('exact native 16-site forms:',[T[i]for i in range(4,9)],'remain',[M[i]for i in range(4,9)],flush=True)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def action(mat,v):return [dot(row,v)for row in mat]
for sel,ss,tail in log:
 d8=[[14 if i==j else 3 if (i<4)!=(j<4) else 0 for j in range(8)]for i in range(8)]
 for p,(i,j)in enumerate((i,j)for i in range(4,8)for j in range(4,i)):d8[i][j]=d8[j][i]=tail[p]
 A=[V[k]for k in sel]
 full=[K[i]+[w[i]for w in A]for i in range(16)]+[A[i]+[F(4,63)*d8[i][j]*ss[i]*ss[j]for j in range(8)]for i in range(8)]
 B=inv(full);dn=lcm(*(v.denominator for row in B for v in row));ib=[[int(v*dn)for v in rr]for rr in B]
 need=[0]*16;nh=0
 for i,j in product(range(8),range(8,16)):
  m=1<<i|1<<j
  b=[1-9*(m>>k&1)for k in range(16)]
  dom=[[0,2] if m&S[v]==m else [0,-2]if m&S[v]==0 else [0]for v in sel]
  bvec=b+[0]*8;ibv=action(ib,bvec);p0=dot(bvec,ibv);h=False
  for z in product(*dom):
   val=p0+2*dot(z,ibv[16:])+sum(z[p]*z[q]*ib[16+p][16+q]for p in range(8)for q in range(8))
   if val<=28*dn:h=True;break
  if not h:
   d=2-((G[i]>>j)&1);need[i]+=d;need[j]+=d;nh+=1
 assert max(need)==6>4
 print('forbidden H1 pairs',nh,'maximum incidence',max(need),'available',4)
print('PASS: no eight-split configuration with a common four-row rectangle as specified.')

C=Counter();T=Counter();save={7:[],8:[]}
def tryg(ids,ss,mat):
 n=len(ids);C[n]+=1
 g=[[235*mat[i][j]-ss[i]*ss[j]*L[ids[i]][ids[j]]for j in range(n)]for i in range(n)]
 if not psd(g):return False
 T[n]+=1;return True
for cp in combinations(range(9),6):
 for a in combinations(cp,3):
  if cp[0] not in a:continue
  b=tuple(v for v in cp if v not in a);v=list(a+b);m=[[14 if i==j else 3 if (i<3)!=(j<3) else 0 for j in range(6)]for i in range(6)]
  rem=tuple(i for i in range(9)if i not in cp)
  for sp in product((1,-1),repeat=5):
   ss=[1,*sp]
   if not tryg(v,ss,m):continue
   def fill(ids,ss,mat,bw):
    n=len(ids)
    if n>=7:
     save[n].append([ids,ss,[mat[i][:i] for i in range(6,n)]])
    if n==8:return
    for k in rem:
     if k<bw:continue
     for ch1,ch2 in product((0,3,-3),repeat=2):
      # If the new point is not orthogonal to A, orient it toward A; otherwise orient toward B.
      if ch1<0 or ch1==0 and ch2<0:continue
      for s0 in (1,-1):
       for tail in product((0,-3,3),repeat=n-6):
        line=[ch1]*3+[ch2]*3+list(tail)
        new=[row+[z]for row,z in zip(mat,line)]+[line+[14]]
        if tryg(ids+[k],ss+[s0],new):fill(ids+[k],ss+[s0],new,k+1)
   fill(v,ss,m,0)
print('two repeated triples exact native',C,T,flush=True)
assert [C[i]for i in (6,7,8)]==[26880,18240,21600] and [T[i]for i in (6,7,8)]==[608,672,0]
print('PASS: no two repeated triples in a sparse ordinary pencil of size eight; Z1<=5.')

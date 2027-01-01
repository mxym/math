"""Recreate the 5 physical 18-point frames and check exact signed rows; no numerical solver."""
import sys,json,hashlib
from pathlib import Path
from itertools import combinations,product
import numpy as np
D=Path(__file__).resolve().parent
lib=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else D.parent/'2027-01-02-native339-five-matched-fork'
assert hashlib.sha256((lib/'boards.py').read_bytes()).hexdigest()=='c436729c20d20687ecbfc4d4c9848b3cd16b1ab33b4748f6372b431788ff7f62'
assert hashlib.sha256((lib/'rows.py').read_bytes()).hexdigest()=='a6448251a3911b400950c183e4a2c2da8463b98315ac354d82573eb0ef324ab5'
sys.path.insert(0,str(lib));import boards, rows as E
X=(1,0,0,-1,-1,-1,0,-1);Y=(-1,2,-1,0,-1,0,-1,-1)
u=(1,-1,0,0,0,0,1,0);v=(1,-1,1,0,0,0,0,0)
def det(G):
 a=[list(map(int,r))for r in G];q=1
 for k in range(len(a)-1):
  z=a[k][k];assert z>0
  for i in range(k+1,len(a)):
   for j in range(k+1,len(a)):
    n=a[i][j]*z-a[i][k]*a[k][j];assert n%q==0;a[i][j]=n//q
  q=z
 return a[-1][-1]
db=json.loads((D/'coverprices.json').read_text());ids=[390,391,394,395,396];assert set(map(int,db))==set(ids)
Lc=list(boards.rec([],list(range(64))));assert len(Lc)==778
total=[0,0,0,0,0]
for i in ids:
 L,g=Lc[i];S=E.start(g);M,b,A,n=E.span(S);ms=np.array(M,dtype=np.int64);G=[(c,x,z)for typ,c,x,z in E.fields(S,M)if typ==(3,39)];ts=[(1<<i)|(3<<(6+2*i))for i in range(1,6)];f=[4,25,4,25,4];h=[29-k for k in f]
 Gram=[[39,18,*f,-33],[18,39,*h,-33]]+[[f[j],h[j],*[39 if j==k else 18-7*sum((g[t]&s).bit_count()for t in range(18)if r>>t&1)for k,s in enumerate(ts)],-33]for j,r in enumerate(ts)]+[[-33]*7+[99]];assert det(Gram)==46961716032
 assert len(set(c for c,x,z in G))==25 and {X,Y}<=set(c for c,x,z in G)
 G=[(c,x,z)for c,x,z in G if c not in (X,Y)]
 mm=[]
 for c,ab in ((u,(2,6)),(v,(4,7))):
  j=next(j for j,t in enumerate(G)if t[0]==c);_,x,z=G[j];a,d=ab
  assert x[a]==x[d]==1 and not(g[a]>>d&1)and not any(g[a]>>t&g[d]>>t&1 and x[t]==0 for t in range(18))
  row=((ms>>a)&(ms>>d)&1)&(z==0);vals=[int(ms[k])for k in np.flatnonzero(row)]
  assert set(vals)==({76,204}if c==u else {152,216});rs={m&63 for m in vals};assert len(rs)==1 and S[2][next(iter(rs))]==1
  mm.append((j,row))
 bb=np.r_[b[:n],0,0,b[n:]].astype(np.int64);AA=np.vstack([A[:n],mm[0][1],mm[1][1],A[n:]]).astype(np.int64);ne=n+2;bank=[]
 for zh in db[str(i)]:
  y=np.zeros(len(bb),dtype=np.int64);assert len(set(k for k,val in zh))==len(zh)
  for k,val in zh:assert 0<=k<len(y)and type(val)is int;y[k]=val
  assert min(y[ne:],default=0)>=0
  assert (max(1,int(np.abs(AA).max()),int(np.abs(bb).max()))+1)*sum(abs(int(t))for t in y)<2**61
  bank.append((y,y@AA))
 # Independently identify the other three physical labels in the dual cuts.
 c4=(-1,1,0,0,0,1,0,0);c2=(-1,1,0,1,0,0,0,0);J=(0,-1,1,1,1,1,1,1)
 assert G[3][0]==c4 and G[4][0]==c2 and G[5][0]==J and G[19][0]==u and G[21][0]==v
 def ip(a,b):return sum(a[i]*Gram[i][j]*b[j]for i in range(8)for j in range(8))
 assert [ip(J,X),ip(J,Y),ip(J,J)]==[-3,-3,39]and ip(X,Y)==11
 U=tuple(int(k==7)+X[k]+Y[k]+J[k]for k in range(8))
 assert U==(0,1,0,0,-1,0,0,0)and ip(U,U)==28
 assert [ip(a,b)for a in (c4,u)for b in (c2,v)]==[18,4,4,18]
 Uval=[y[1]-3*int(t in (3,12,13))+(g[t]&ts[2]).bit_count()for t,y in enumerate(S[3])]
 assert [t for t,vv in enumerate(Uval)if vv<0]==[12,13]and g[12]>>13&1
 cases=[([3,5,19],(1,0)),([3,5,19],(1,1)),([4,5,21],(0,1)),([4,5,21],(1,1)),([3,4,19,21],(1,1))]
 gaps=[]
 for ban,flags in cases:
  allow=np.ones(len(ms),dtype=bool)
  for j in ban:
   assert -2 not in G[j][1]
   allow&=G[j][2]!=-2
  bb[n:n+2]=flags
  margins=[-int(y@bb)for y,cols in bank if min(cols[allow],default=0)>=0 and int(y@bb)<0]
  assert margins,(i,ban,flags)
  gaps.append(max(margins))
 total[0]+=len(cases);total[1]+=len(bank);total[2]+=len(ms)
 total[4]=min(min(gaps),total[4]or min(gaps))
 print(i,len(ms),len(bank),gaps)
print('TOTAL',total)
assert total[:3]==[25,15,1458]and total[4]>=1

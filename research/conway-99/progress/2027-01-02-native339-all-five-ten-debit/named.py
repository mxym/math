"""Rebuild the published 18-site atlas. Check exactly the complete rim and matched-tip degrees."""
from pathlib import Path
from hashlib import sha256
import numpy as np,json,sys,itertools,collections,base64,gzip
here=Path(__file__).resolve().parent
if '--fork' in sys.argv:
 k=sys.argv.index('--fork');src=Path(sys.argv[k+1]).resolve();del sys.argv[k:k+2]
else:src=here.parent/'2027-01-02-native339-five-matched-fork'
def pin(name,h):
 b=(src/name).read_bytes();assert sha256(b).hexdigest()==h;return b
pin('boards.py','c436729c20d20687ecbfc4d4c9848b3cd16b1ab33b4748f6372b431788ff7f62')
pin('rows.py','a6448251a3911b400950c183e4a2c2da8463b98315ac354d82573eb0ef324ab5')
pf=json.loads(gzip.decompress(base64.b64decode(pin('proof00.txt','91763a7e80c9692d88d4d1f9026bbc6025cb4c8c3cc7fec72eb4d0478bd372c3'),validate=False)))
sys.path.insert(0,str(src));import boards,rows
M=[0]+[1<<i for i in range(6)]+[(1<<i)|(1<<j)for i,j in itertools.combinations(range(6),2)]
cnt=[39]+[4]*6+[1+int(j-i==3) for i,j in itertools.combinations(range(6),2)]
Y=np.array([(1-i%2,i%2)for i in range(6)]+[(0,-1)if i%2==0 else(-1,0)for i in range(6)for _ in range(2)],int)
def C(a):
 if not a:return (0,0)
 if a.bit_count()==2:return (-1,-1)
 return(0,-1)if (a.bit_length()-1)%2 else(-1,0)
A0=np.array([[(a>>i)&1 for i in range(6)]for a in M],int)
C0=np.array([C(a)for a in M],int);R0=C0[:,0]+A0[:,::2].sum(1)
def calc(idx,g,rec=False):
 A=(np.array(g)[:,None]>>np.arange(18))&1;D=3*np.eye(18,dtype=int)-A;old=Y[:,0]-D[:,[0,2,4]].sum(1)
 N2=A@A
 negpr=[]
 for k in range(6,18):
  own=(k-6)//2;side=1-own%2;P=np.where(Y[:6,side]==1)[0];nl=2-A[k,Y[:,side]==-1].sum();opts=[]
  for js in itertools.combinations_with_replacement(np.where(C0[:,side]==-1)[0],nl):
   if any(js.count(j)>cnt[j]for j in js):continue
   if np.array_equal(A0[list(js)][:,P].sum(0),2-A[k,P]-N2[k,P]):opts.append(js)
  assert opts
  negpr.append(opts)
 row=[]
 for p in (1,3,5):
  m=(p+3)%6;U=old-D[:,p]+D[:,m];ue=R0+A0[:,p]-A0[:,m]
  c=(ue==1)-A0[:,p];assert not (c[C0.min(1)!=-1]).any()
  assert np.all(c[A0.sum(1)!=2]==0)
  b=2+12*(np.arange(18)==p)-A[:,p]+A@((U==1)-A[:,p]);rdeg=A0.T@(np.array(cnt)*c)+b[:6]; ds=[]
  for k in range(18):
   if k<6:q=[rdeg[k]]
   else:q=[b[k]+int(c[list(js)].sum())for js in negpr[k-6]]
   ds.append(sorted(set(max(-999,int(x+(4*U[k]if U[k]==-1 else 0)))for x in q)))
  ids={s:np.flatnonzero(U==s)for s in [-1,1]};elo={};emax=5;minw=0;maxw=0; ext2={}
  for s,z in ids.items():
   ind=int(A[np.ix_(z,z)].sum()//2)
   elo[s]=sum(ds[k][0]for k in z)-ind
   minw+=sum(ds[k][0]*(ds[k][0]-1)//2 for k in z)
   maxw+=sum(ds[k][-1]*(ds[k][-1]-1)//2 for k in z)
  emax=min(emax,(29-minw)//5)
  assert all(0<=ds[k][0]for z in ids.values()for k in z)
  assert max(elo.values())<=emax
  for t,s in [(p,-1),(m,1)]:
   assert [ds[(t-1)%6],ds[t],ds[(t+1)%6]]==[[1],[2],[1]]
  spend=[];true=[]
  zz=0
  for t in ((p-1)%6,(p+1)%6,(m-1)%6,(m+1)%6):
   x,y=6+2*t,7+2*t
   if not A[x,y]:continue
   s=U[x];assert U[y]==s and U[t]==-s
   sure=all(max(ds[j])==1 for j in [x,y])
   Z=D[:,x]+D[:,y]-s*U
   assert sure and max(abs(Z))<=1 and Z[t]==-1
   F=next((i,j)for i,j in itertools.combinations(range(6),2)if A[i,j] and Z[i]==Z[j]==1)
   i,j=F; assert U[i]==U[j]==-s and A[t,i]+A[t,j]==1 and s*(int(p in F)-int(m in F))==1
   assert (D[:,i]+D[:,j]-Z)[t]==0
   zz+=1
  assert zz==(4 if p==3 else 3)
  row.append(zz)
 return row

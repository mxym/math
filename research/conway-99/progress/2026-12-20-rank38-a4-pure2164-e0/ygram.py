from farprofiles2164 import *
import itertools as I,sys
def piv(A):
 A=A.copy()%7;m,n0=A.shape;r=0;ids=[]
 for j in range(n0):
  ii=next((i for i in range(r,m)if A[i,j]),None)
  if ii is None:continue
  A[[ii,r]]=A[[r,ii]];A[r]=(A[r]*pow(int(A[r,j]),-1,7))%7
  for i in range(m):
   if i!=r:A[i]=(A[i]-A[i,j]*A[r])%7
  ids.append(j);r+=1
 return ids,A
def go(k):
 l=list(map(int,open('weak4_%d.in'%k).read().split()));sm=np.array(l[577:721]).reshape(12,12);G=np.zeros((39,39),int);G[:3,:3]=1-np.eye(3,dtype=int);G[3:27,3:27]=A;G[27:,27:]=sm
 for j in range(24):G[3+j,j//8]=G[j//8,3+j]=1
 for j in range(12):G[27+j,j//4]=G[j//4,27+j]=1
 idold=np.arange(39);M=(3*np.eye(39,dtype=int)-G+4)%7;K,V=piv(M);assert len(K)==30;N=[]
 for a in idold:
  if a in K:continue
  vec=np.zeros(39,int);vec[a]=1;vec[K]=-V[:,a][:len(K)];N.append(vec%7)
 N=np.array(N);assert not np.any(M@N.T%7)
 xi=np.c_[M[np.ix_(K,K)],np.eye(30,dtype=int)];iv=piv(xi)[1][:,30:];assert np.array_equal(M[np.ix_(K,K)]@iv%7,np.eye(30,dtype=int))
 p=np.arange(12)//4;qb=2-sm-sm@sm-(p[:,None]==p[None,:]);np.fill_diagonal(qb,10)
 ss=[];xs=[]
 for w,(t,*wi) in enumerate(R):
  if t not in(19,21):continue
  missing=tuple(k for k in range(3)for z in range(2-sum(a//8==k for a in wi)))
  for a,b in I.combinations(range(12),2):
   if (a//4,b//4)!=missing or not qb[a,b]:continue
   vc=np.zeros(39,int);vc[3+np.array(wi)]=1;vc[27+a]=1;vc[27+b]=1
   if max(vc+G@vc)>2:continue
   row=4-vc;ss.append((w,a,b));xs.append(row)
 xs=np.array(xs);cur=xs@N.T%7;ix,V0=piv(cur);print('ALTS',k,len(ss),'current rank',len(ix),flush=True);assert len(ix)==4;H=cur[:,ix];bare=(4-xs[:,K]@iv@xs[:,K].T)%7
 with open('ygram-%d.in'%k,'w')as o:
  def pr(a):print(*map(int,a),file=o)
  print(len(ss),file=o)
  for i,(w,a,b)in enumerate(ss):pr([w,a,b,*H[i]])
  for a in bare:pr(a)
  for a in qb:pr(a)
if __name__=='__main__':go(int(sys.argv[1]))


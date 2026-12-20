# Scoped local C7-equivariant enumeration. No global automorphism is assumed.
import itertools,collections,numpy as np
tt=[t for i,t in enumerate(itertools.combinations(range(7),3))if 2908840579>>i&1];T=np.array([[int(j in t)for t in tt]for j in range(7)],np.int64);B=np.array([[(i&j).bit_count()%2 for j in range(1,8)]for i in range(1,8)],np.int64)
def orbit(p,a):
 z=[a];x=p[a]
 while x!=a:z.append(x);x=p[x]
 return z
def red(A):
 A=A.copy()%3;k=0;I=[]
 for j in range(A.shape[1]):
  w=np.flatnonzero(A[k:,j])
  if not len(w):continue
  i=k+w[0];A[[k,i]]=A[[i,k]];A[k]=A[k]*A[k,j]%3
  for t in range(len(A)):
   if t!=k:A[t]=(A[t]-A[t,j]*A[k])%3
  k+=1;I.append(j)
 return A,I
TT=[]
for tp in itertools.permutations(range(7)):
 u=[tuple(sorted(tp[a]for a in t))for t in tt]
 if set(u)==set(tt):TT.append(tp)
assert len(TT)==42 and sum(len(orbit(tp,0))==7 for tp in TT)==6
tperm=next(tp for tp in TT if len(orbit(tp,0))==7);u=[tuple(sorted(tperm[a]for a in t))for t in tt]
act=[tt.index(x)for x in u];rk0=orbit(act,0);rk1=orbit(act,min(set(range(14))-set(rk0)));assert len(rk0)==len(rk1)==7
S=[]
for v in itertools.permutations(range(1,8)):
 if not all((v[i-1]^v[j-1])==v[(i^j)-1]for i,j in itertools.combinations(range(1,8),2)):continue
 p=[x-1 for x in v]
 if len(orbit(p,0))!=7:continue
 n=[next(b for b in range(7)if all(B[p[i],b]==B[i,j]for i in range(7)))for j in range(7)]
 pair=(tuple(orbit(p,0)),tuple(orbit(n,0)));S.append(pair)
# Normalize under simultaneous changes of the signed-label coordinates.
O=collections.defaultdict(list)
for pa in S:
 ps,ns=pa;ty=0 if (ps[3]+1)==((ps[1]+1)^1) else 1;O[ty].append(pa)
assert sorted(map(len,O.values()))==[24,24];S=[O[i][0] for i in (0,1)]
M0,I=red(T);J=[i for i in range(14)if i not in I];X=np.zeros((14,8),np.int64);X[J,np.arange(8)]=1;X[I]=-M0[:len(I),J];geos=[];passes=[];ct=collections.Counter();ex=set()
for m in range(7):
 ma=np.zeros(14,np.int64)
 for i in range(7):u,v=rk0[i],rk1[(i+m)%7];ma[u]=v;ma[v]=u
 Am=np.eye(14,dtype=np.int64)[ma]
 if np.max(Am+(T.T@T)-3*np.eye(14,dtype=np.int64))>2:continue
 for pi in range(7):
  ppair=[(rk0[i],rk1[(i+pi)%7])for i in range(7)];g=len(geos);geos.append([1,*[v for pair in ppair for v in pair],*ma]);k=int(m==pi)*7
  # Include both k=0 and k=7.
  for nop in range(7):
   # Include every negative matching, including equality.
   for ps,ns in S:
    for no in range(7):
     p=np.zeros(14,dtype=np.int64);n=np.zeros(14,dtype=np.int64)
     for i in range(7):p[rk0[i]]=p[rk1[(i+pi)%7]]=ps[i];n[rk0[i]]=n[rk1[(i+nop)%7]]=ns[(i+no)%7]
     key=(m,tuple(p),tuple(n))
     if key in ex:continue
     ex.add(key);ct['labeled']+=1
     P=np.eye(7,dtype=np.int64)[p].T;N=np.eye(7,dtype=np.int64)[n].T
     A=np.zeros((35,35),np.int64)
     for i,j,z in [(0,7,B),(0,21,P),(7,21,N),(14,21,T)]:A[i:i+z.shape[0],j:j+z.shape[1]]=z;A[j:j+z.shape[1],i:i+z.shape[0]]=z.T
     A[21:,21:]=Am;w=2-np.triu(A+A@A,1);w[np.tril_indices(35)]=2
     if np.min(w)<0:continue
     ct['physical']+=1;L=63*np.eye(14,dtype=np.int64)-21*Am+12-7*T.T@T-9*(P.T@P+N.T@N)-3*(P.T@B@N+N.T@B.T@P);Z=X.T@L@X;assert not (Z%3).any();G=Z//3%3;_,ids=red(G);rank=len(ids);ct[(int(m==pi),int(m==nop),rank)]+=1
     if rank>3:continue
     disc=round(np.linalg.det(G[np.ix_(ids,ids)]))%3 if ids else 1
     if rank==3 and disc==2:continue
     line=f'PASS {g} 0 {rank} {disc} p '+' '.join(map(str,p+1))+' n '+' '.join(map(str,n+1));passes.append(line)
print('Aut(T)',len(TT),'T action',tperm,'Y two cycles',rk0,rk1,'Singer actions',len(S),'states',ct,'pass',len(passes),flush=True)

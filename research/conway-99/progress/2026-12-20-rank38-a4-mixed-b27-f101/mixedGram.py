import itertools as I,numpy as np,sys
from collections import Counter
def elim(m):
 m=m.copy()%7;i=0;out=[]
 for j in range(m.shape[1]):
  r=next((r for r in range(i,len(m))if m[r,j]),None)
  if r is None:continue
  m[[i,r]]=m[[r,i]];m[i]=m[i]*pow(int(m[i,j]),-1,7)%7
  h=m[:,j].copy();h[i]=0;m=(m-np.outer(h,m[i]))%7;out.append(j);i+=1
  if i==len(m):break
 return out,m
def main(j,f,output):
 l=list(map(int,open('weak4_%d.in'%j).read().split()));W=np.zeros((36,36),int);W[:24,:24]=np.array(l[1:577]).reshape(24,24);W[24:,24:]=np.array(l[577:721]).reshape(12,12);H=np.array(l[721:817]).reshape(4,24);g=np.array(l[817:829]);h=np.array([f//7**i%7 for i in range(4)])@H%7;c=np.r_[np.arange(24)//8,np.arange(12)//4]
 G=np.zeros((39,39),int);G[:3,:3]=1-np.eye(3,dtype=int);G[3:,3:]=W
 for i in range(36):G[c[i],i+3]=G[i+3,c[i]]=1
 M=(3*np.eye(39,dtype=int)-G+4)%7;K,V=elim(M);assert len(K)==30;N=[]
 for a in range(39):
  if a in K:continue
  v=np.zeros(39,int);v[a]=1;v[K]=-V[:30,a];N.append(v%7)
 N=np.array(N);iv=elim(np.c_[M[np.ix_(K,K)],np.eye(30,dtype=int)])[1][:,30:];Q=2-W-W@W-(c[:,None]==c[None,:]);np.fill_diagonal(Q,10)
 xx=[];lab=[];dups=[];sh={}
 for a,b in I.combinations(range(24,36),2):
  if Q[a,b]>0:sh.setdefault((a//4,b//4,int((-g[a-24]-g[b-24])%7)),[]).append((a,b))
 for w in I.combinations(range(24),4):
  missing=tuple(6+z for z in range(3)for _ in range(2-sum(v//8==z for v in w)))
  if len(missing)!=2:continue
  if not all(Q[a,b]>0 for a,b in I.combinations(w,2)):continue
  for a,b in sh.get((missing[0],missing[1],int(sum(h[list(w)])%7)),[]):
   u=np.zeros(39,int);v=tuple(w)+(a,b);u[3+np.array(v)]=1
   if np.max(u+G@u)>2:continue
   xx.append(4-u);lab.append(v)
 D=np.array(xx);cur=D@N.T%7;k1=elim(cur)[0];assert len(k1)<=4;curs=cur[:,k1];dc=D[:,K]@iv%7;rep=np.zeros((len(D),36),int);
 for i,k in enumerate(K):
  if k>=3:rep[:,k-3]=dc[:,i]
 with open(output,'w') as o:
  def P(a):print(*map(int,a),file=o)
  print(len(D),len(k1),file=o)
  for z,v in enumerate(lab):P([*v,*curs[z],*([0]*(4-len(k1))),int((4-4*sum(dc[z]))%7),*rep[z]])
  for a in W:P(a)
  for a in Q:P(a)
 print('six-words',len(D),'visible universal rank',len(k1));return lab
if __name__=='__main__':main(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])


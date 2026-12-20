"""Independent Schur-square replay of the negative one-site test (all roots by default)."""
import sys,itertools as I,numpy as np
def elim(m):
 m=m.copy()%7;i=0;out=[]
 for j in range(m.shape[1]):
  r=next((r for r in range(i,len(m))if m[r,j]),None)
  if r is None:continue
  m[[i,r]]=m[[r,i]];m[i]=m[i]*pow(int(m[i,j]),-1,7)%7
  h=m[:,j].copy();h[i]=0;m=(m-np.outer(h,m[i]))%7;out.append(j);i+=1
  if i==len(m):break
 return out,m
def main(fn,rows,limit):
 it=iter(map(int,open(fn).read().split()));N=next(it);opts=np.array([[next(it)for _ in range(7)]for _ in range(N)],int);Y,B,H=opts[:,0],opts[:,1:3],opts[:,3:];K=np.array([[next(it)for _ in range(N)]for _ in range(N)],int);cap=np.array([[next(it)for _ in range(12)]for _ in range(12)],int)
 gg=open('global4-2164.in').read().splitlines();q=int(gg[0]);words=np.array([list(map(int,s.split()))for s in gg[26:26+q]],int);src=np.flatnonzero(words[Y,0]==21);S=np.zeros((N,12),int);S[np.arange(N)[:,None],B]=1;X=np.zeros((N,24),int);X[np.arange(N)[:,None],words[Y,1:]]=1
 pt=[list(map(int,t.split()[2:]))for t in open('pat2164.tbl')if t.startswith('P 21 ')];checks=surv=groups=0;select=[]
 for ln in open(rows):
  if not ln.startswith('ROW '):continue
  data=list(map(int,ln.split()[1:]));ii=data[:6];assert data[6]==4;T=H[ii]
  jac=np.block([[K[np.ix_(ii,ii)]+3*np.eye(6,dtype=int),T],[T.T,np.zeros((4,4),int)]])%7
  use,_=elim(jac);assert len(use)==8
  reg=jac[np.ix_(use,use)];v=elim(np.c_[reg,np.eye(8,dtype=int)])[1][:,8:];assert np.array_equal(reg@v%7,np.eye(8,dtype=int))
  occ=S[ii].sum(axis=0);P=S[ii].T@S[ii];poss=src[(occ[B[src]]>0).all(axis=1)&(P[B[src,0],B[src,1]]<cap[B[src,0],B[src,1]])]
  cm=X[ii]@X[poss].T+S[ii]@S[poss].T;can=set()
  for mate in range(6):
   k=np.vstack((K[np.ix_(ii,poss)],H[poss].T));k[mate]-=1
   c=v@k[use]%7;ok=((jac[:,use]@c-k)%7==0).all(axis=0)&(((k[use]*c).sum(axis=0)-K[poss,poss]-3)%7==0)
   ok&=(cm.max(axis=0)<=2)&(cm[mate]<2);ids=poss[ok];surv+=len(ids);can.update(Y[ids])
  groups+=sum(all(w in can for w in pp)for pp in pt);checks+=1
  if limit and checks>=limit:break
 print('independent 10x10 Schur replay:',checks,surv,groups,flush=True);return checks,surv,groups
if __name__=='__main__':main(sys.argv[1],sys.argv[2],int(sys.argv[3])if len(sys.argv)>3 else 0)


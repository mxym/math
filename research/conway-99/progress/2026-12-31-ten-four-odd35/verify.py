import os,sys,shutil,tempfile
from pathlib import Path
home=Path(__file__).resolve().parent
os.environ['OPENBLAS_NUM_THREADS']='1'
from domain import *
def base_masks(j):
 h=Local(j);q=np.r_[Q,np.ones(11,int)];keep=[]
 for i,ids in enumerate(h.gs):
  a=h.T[ids];g=np.block([[h.g,h.bx],[h.bx.T,21*np.eye(11,dtype=int)+2-7*a]])
  M=9*g-11*np.outer(q,q);_,V=np.linalg.eigh(M.astype(float));p=primitive(V[:,0],1400)
  assert int(np.max(abs(M)))*len(M)**2*1400**2<2**62
  if p@M@p>=0:keep.append(i)
 return keep
def strict(a):
 w,V=np.linalg.eigh(a.astype(float));p=V[:,0]/max(abs(V[:,0]))
 assert len(a)**2*int(np.max(abs(a)))*65536**2<2**62
 if w[0]>=0:return False
 for z in (1,2,3,4,8,16,32,64,128,256,1024,8192,65536):
  b=np.rint(p*z).astype(np.int64)
  if int(b@a@b)<0:return True
 return False
def real(j,keep):
 h=TSite(j);live=[];ct=Counter()
 for i in keep:
  A=h.T[h.gs[i]]
  for t,(B,T) in enumerate(zip(h.tv,h.tx)):
   C=np.zeros((27,27),int);C[:8,:]=h.fn[:,h.an].T<0;C[:,:8]=C[:8,:].T.copy();C[8:19,8:19]=A;C[8:19,19:]=B;C[19:,8:19]=B.T;C[19:,19:]=T
   q=np.r_[Q,np.ones(19,int)];a=7*h.fn[8:].T+2*Q[:,None]
   D=9*np.block([[h.g,a],[a.T,21*np.eye(19,dtype=int)+2-7*C[8:,8:]]])-11*np.outer(q,q)
   if strict(D):ct['minus']+=1;continue
   if strict(44*np.eye(27,dtype=int)+11*C-2):ct['plus']+=1;continue
   live.append((i,t))
 np.savetxt(f'surv-{j}.tab',np.array(live),fmt='%d');print('GRAM',j,'F',len(h.gs),len(keep),'T',len(h.tv),'excluded',dict(ct),'live',len(live),flush=True)
 return live
def main():
 from search import run
 j=int(sys.argv[1]) if len(sys.argv)>1 else 2665;assert j in (2665,3253)
 with tempfile.TemporaryDirectory() as tm:
  os.chdir(tm)
  for s in home.glob('*.cc'):shutil.copy(s,tm)
  shutil.copy(home/'bipsd4.inc',tm)
  comp('bipsd4');build(j);extras(j);initrows(j);p=base_masks(j);u=real(j,p);count=run(j,0,len(u),64)
  if j==2665:
   assert (len(p),len(u))==(146,423) and count[0]==count[1] and count[0]==11740 and count[2]==0 and count[3]==0
   allb=np.loadtxt(f'bgsp-{j}-0-64.log',dtype=np.int64)
   assert len(allb)==154 and sum(allb[:,2])==178112
   print('PASS 2665: all topologies and leaf multiplicities, no open nodes.')
if __name__=='__main__':main()

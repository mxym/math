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
def part(args):
 from search import run
 j,st,nu=args;u,p=run(j,st,nu,512,1);t=[0]*5
 if p:t,op=run(j,st,nu,200000,2,p);assert not op,("unresolved",st,op)
 print("SHARD",st,nu,u,"tail",t,flush=True)
 assert u[2]+u[3]==t[0] or (u[2]+u[3]>=t[0] and sum(t[2:4])==0)
 return u,t
def main():
 from concurrent.futures import ProcessPoolExecutor
 j=3253;jobs=int(sys.argv[1])if len(sys.argv)>1 else 1
 assert 1<=jobs<=16
 with tempfile.TemporaryDirectory() as tm:
  os.chdir(tm)
  for s in [*home.glob('*.cc'),*home.glob('*.inc')]:shutil.copy(s,tm)
  comp('jointflow4');build(j);extras(j);initrows(j)
  p=base_masks(j);s=real(j,p);assert len(p)==364 and len(s)==4034
  runs=[(j,i,min(100,len(s)-i))for i in range(0,len(s),100)]
  if len(sys.argv)>2:runs=runs[:int(sys.argv[2])]
  with ProcessPoolExecutor(jobs)as ex:rs=list(ex.map(part,runs))
  print("TOTAL",np.array(rs).sum(0).tolist(),flush=True)
  if sum(r[2]for r in runs)==len(s):
   D=[list(map(int,ln.split()))for f in Path('.').glob('s1-*.ledger')for ln in f.read_text().splitlines()]
   assert len(set(tuple(r[:2])for r in D))==len(D) and sum(r[2]for r in D)==5927594
   print("PASS 3253 all four-positive ten-word populations closed.",flush=True)
if __name__=='__main__':main()

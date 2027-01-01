"""Replay the two one-isolated-private-site obstruction. Integer arithmetic; no solver."""
from pathlib import Path
import sys,os,subprocess,tempfile,argparse,json,itertools,collections
import numpy as np
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
import allports
def strict(F,K,raw,C):
 m=np.array(raw,dtype=np.int64);offs=np.arange(26);D=(m[:,None]>>offs)&1;A=(np.array(K,dtype=np.int64)[:,None]>>offs)&1
 eq=[];le=[];cap=np.array([1 if x.bit_count()>=3 else 73 for x in raw],dtype=np.int64)
 def E(w,n):eq.append((w,int(n)))
 def L(w,n):le.append((w,int(n)))
 E(np.ones(len(raw),dtype=np.int64),73)
 for i in range(26):
  d=14-int(A[i].sum());E(D[:,i],d);s=D[:,i]>0;cap[s]=np.minimum(cap[s],d)
  for j in range(i):
   n=2-int(A[i,j])-(K[i]&K[j]).bit_count();assert n>=0
   w=D[:,i]*D[:,j];E(w,n);s=w>0;cap[s]=np.minimum(cap[s],n)
 for f in F:
  f=np.array(f);ht=A[:,f>0].sum(1);ht[f!=0]=-1;he=D[:,f>0].sum(1);assert np.array_equal(he,D[:,f<0].sum(1))
  E(he==2,8-int(sum(ht==2)));E(he==0,11-int(sum(ht==0)))
  for i in range(26):
   H=D[:,i]*(he==2);B=D[:,i]*(he==0);a=int(A[i,ht==2].sum());b=int(A[i,ht==0].sum());t=ht[i]
   if t<0:E(H,2-a)
   else:L(H,(5,3,0)[t]-a);L(B,(3,4,4)[t]-b);E(H-B,(2,-1,-4)[t]-a+b)
 q=np.zeros(len(raw),dtype=np.int64);v=0;y,gap=C
 assert sum(abs(k)for _,k in y)<10**9 and len(y)==len({i for i,k in y})
 for i,k in y:
  assert 0<=i<len(eq)+len(le)and(i<len(eq)or k>=0);row,n=(eq+le)[i];q+=k*row;v+=k*n
 assert int(np.minimum(q,0)@cap)-v==gap>0
 return gap
def main(up):
 sys.path.insert(0,str(up));import core
 prices={int(k):v for k,v in json.loads((here/'prices.json').read_text()).items()}
 def role(q):
  xx,_,priv=q;s=sum(1<<i for i in xx);return sum(not(core.A[j]&s)for j in priv)
 roles=[role(z)for z in core.D.values()];assert roles==[1,0,1,2,2,2]
 core.make();cc=os.environ.get('CXX','g++')
 for name in ('near26save','near26mask'):
  subprocess.run([cc,'-O3','-std=c++17',str(up/(name+'.cpp')),'-o',name],check=True)
 def gen(app,inp,out):
  with open(inp,'rb')as fi,open(out,'wb')as fo:subprocess.run(['./'+app],stdin=fi,stdout=fo,stderr=subprocess.PIPE,check=True)
 gen('near26save','near26hosts.raw','near26.complete');gen('near26mask','/dev/null','near26masks.raw')
 hist=collections.Counter();calls=collections.Counter();special=collections.Counter();used=set();gaps=[]
 for i,h,j,K,ms,F in core.blocks():
  if roles[h//24]!=1 or roles[h//4%6]!=1:continue
  hist['graphs']+=1;ports=list(allports.meet(K,ms));calls[len(ports)]+=1
  if not ports:continue
  rare=[]
  for p in ports:
   hh=p[0]
   v=all(sum(1 for j in range(26)if hh>>j&1 and f[j]==1)==2 for f in F)
   v=v and any(hh>>j&1 and F[0][j]+F[1][j]==1 for j in range(2,26))
   rare.append(v)
  hist['plans']+=len(rare);hist['cap theorem']+=sum(rare)
  if all(rare):special[i]=len(rare);continue
  gaps.append(strict(F,K,ms,prices[i]));used.add(i)
 assert hist=={'graphs':86,'plans':120,'cap theorem':64}
 assert special=={49:16,57:16,234:16,238:16} and used==set(prices)and len(gaps)==10 and min(gaps)>0
 print('Physical 48 slots / six roles',roles,'; included indexed K26 boards',hist['graphs'],'plans per board',dict(sorted(calls.items())))
 print('120 complete neighbourhood-mask plans: 64 ruled out by cap theorem; 56 others on ten directly priced boards, cost terms',sum(len(x[0])for x in prices.values()),'min strict gap',min(gaps))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--upstream',type=Path,default=here.parent/'2027-01-02-ordinary-near-cap-split');args=p.parse_args();up=args.upstream.resolve()
 with tempfile.TemporaryDirectory()as tmp:os.chdir(tmp);main(up)

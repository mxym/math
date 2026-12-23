# Run: OPENBLAS_NUM_THREADS=1 python verify-k1.py --k3 /path/to/pinned/K3
import argparse,importlib.util,base64,lzma,json
from pathlib import Path
import numpy as np
p=argparse.ArgumentParser();p.add_argument('--k3',type=Path,required=True);p.add_argument('--stage',choices=('all','base','gates'),default='all');opt=p.parse_args()
here=Path(__file__).resolve().parent
def module(n,path):
 sp=importlib.util.spec_from_file_location(n,str(path));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def pick(path,names):
 return next(path/n for n in names if(path/n).exists())
B=module('refbase',pick(opt.k3,['verify.py','conway99-121-AA-12-K3-9224-46-verify.py']))
G=module('refgate',pick(opt.k3,['verify-gates.py','conway99-121-AA-12-K3-9224-46-verify-gates.py']))
def payload(kind,count):
 return ''.join(pick(here,[kind+'.'+str(j),'conway99-121-AA-12-K1-49381-'+kind+'.'+str(j)]).read_text().strip() for j in range(count))
LIVE={"290":[134,391],"530":[1260],"558":[387,391,1260],"638":[1481],"843":[391],"870":[1481],"1030":[508,1267],"1038":[447,452,505,506,508,512,1260,1263],"1048":[987,1488],"1049":[691,987,1488],"1054":[987,1488],"1078":[1207,1266,1267,1590],"1079":[1151,1207,1267],"1080":[394],"1102":[987],"1118":[290,452,453,1479,1481,1487,1488,1567,1592],"1149":[391,452,453,508,512,1193,1260,1263],"1150":[447,452,453,501,505,506,512,1192,1193,1205],"1190":[453,508],"1198":[1267]}
LIVE={int(k):v for k,v in LIVE.items()}
def base():
 bank=B.readbank(B.packed())+B.readbank(payload('extra',12));assert len(bank)==1948;s,p,z,A,BB,cases=B.catalog2(1)
 assert len(cases)==871 and sum(map(len,cases.values()))==49381
 E,Q,var,_,_=B.mat_init(s,p,z);assert max(abs(int(u))for u in E.data)<=64
 prices=[];claim={};n=0
 for row in bank:
  q=np.zeros(E.shape[0],np.int64)
  for i,v in row:
   assert 0<=i<len(q)and q[i]==0 and v;q[i]=v
  assert min(q[Q:],default=0)>=0
  assert sum(abs(int(v))for v in q)*100*72<2**62
  c=q@E;k=np.flatnonzero(c<0);prices.append((q,k,c[k]))
 for ci,di in cases.items():
  vs,b=zip(*(var(A[ci][1]+BB[k][1],False)for k in di));vs=np.asarray(vs);b=np.asarray(b);assert abs(b).max()<100
  ix=np.arange(len(di))
  for q,k,v in reversed(prices):
   r=b[ix]@q;z=r<0
   if z.any()and len(k):
    it=ix[z];cmin=np.min(np.where(vs[np.ix_(it,k)],v[None,:],0),axis=1,initial=0);z[z]=r[z]<72*cmin
   ix=ix[~z]
   if not len(ix):break
  if len(ix):claim[ci]=[di[k]for k in ix]
  n+=len(di)
 assert n==49381 and claim==LIVE
 print('PASS K1 entire parent catalogue, 49381 -> 65; 1948 integer prices',flush=True)
def gates():
 data=json.loads(lzma.decompress(base64.b85decode(payload('terminal',4))))
 s,p,z=B.Ks(2)[1];A=B.assign(s,p,z,2,0);BB=B.assign(s,p,z,2,1)
 valid={str(i)+'x'+str(k)for i,ks in LIVE.items()for k in ks};assert valid==set(data)and len(valid)==65
 counts=[0,0,0,0]
 for ci,ks in LIVE.items():
  for k in ks:
   key,row=data[str(ci)+'x'+str(k)];assert key in ('mom','gates')
   n,b=G.replay(A[ci][1]+BB[k][1],s,p,z,key,row);counts[key=='gates']+=1;counts[2]+=n;counts[3]+=b
 print('PASS K1 all 65, [direct,physical tree,price leaves,impossible cores]:',counts,flush=True)
ss=B.Ks(2);assert [[j for j,(t,_,_)in enumerate(ss)if B.repk(t)==B.repk(s)]for s,_,_ in ss]==[[0],[1,2],[1,2],[3],[4,5],[4,5]]
if opt.stage!='gates':base()
if opt.stage!='base':gates()

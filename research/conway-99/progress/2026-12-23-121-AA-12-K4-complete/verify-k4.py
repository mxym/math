# Run: OPENBLAS_NUM_THREADS=1 python verify-k4.py --k3 /path/to/pinned/K3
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
 return ''.join(pick(here,[kind+'.'+str(j),'conway99-121-AA-12-K4-18123-'+kind+'.'+str(j)]).read_text().strip() for j in range(count))
LIVE={"119":[1123,1141],"122":[568,570,582],"142":[1141],"164":[582],"176":[1473],"192":[1407,1473],"196":[1473],"198":[1473],"229":[1404,1473],"230":[1473],"232":[1264],"246":[504,508,522,1257,1264],"248":[504,1097,1137,1264],"277":[1027],"290":[429,1188],"291":[1123],"292":[495,1281],"379":[1145],"391":[1125,1145],"394":[391,1147],"396":[512],"397":[391],"411":[391],"413":[1403,1427,1588],"435":[1403,1424,1427,1429,1567],"436":[533,1196,1215,1264,1266,1286],"437":[453,509,513,1196,1206,1264,1266],"450":[1124,1137,1142,1147,1284],"452":[449,453,504,505,508,509,513,1196,1206,1264,1266],"453":[449,505,508,509,513,533,1124,1144,1196,1206,1264,1284,1286],"456":[1028,1036,1041],"457":[1028,1041],"461":[512,1041,1403,1427,1429],"469":[391],"472":[512],"473":[391,512],"483":[512,1403,1407,1427,1588],"485":[512,1427,1588],"497":[512,1206,1591],"504":[513,1196,1215],"508":[509,513,1184,1196,1205,1206,1284],"509":[513,526,1124,1137,1142,1144,1277],"512":[513,1206],"519":[1124],"910":[457,465],"913":[457],"964":[1210],"982":[527],"983":[387],"984":[1276],"987":[454,457,465,1136],"1042":[1276],"1045":[464]}
LIVE={int(k):v for k,v in LIVE.items()}
def base():
 bank=B.readbank(B.packed())+B.readbank(payload('extra',14));assert len(bank)==2011;s,p,z,A,BB,cases=B.catalog2(4)
 assert len(cases)==686 and sum(map(len,cases.values()))==18123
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
 assert n==18123 and claim==LIVE
 print('PASS K4 entire parent catalogue, 18123 -> 147; 2011 integer prices',flush=True)
def gates():
 data=json.loads(lzma.decompress(base64.b85decode(payload('terminal',9))))
 s,p,z=B.Ks(2)[4];A=B.assign(s,p,z,2,0);BB=B.assign(s,p,z,2,1)
 valid={str(i)+'x'+str(k)for i,ks in LIVE.items()for k in ks};assert valid==set(data)and len(valid)==147
 counts=[0,0,0,0]
 for ci,ks in LIVE.items():
  for k in ks:
   key,row=data[str(ci)+'x'+str(k)];assert key in ('mom','gates')
   n,b=G.replay(A[ci][1]+BB[k][1],s,p,z,key,row);counts[key=='gates']+=1;counts[2]+=n;counts[3]+=b
 print('PASS K4 all 147, [direct,physical tree,price leaves,impossible cores]:',counts,flush=True)
ss=B.Ks(2);assert [[j for j,(t,_,_)in enumerate(ss)if B.repk(t)==B.repk(s)]for s,_,_ in ss]==[[0],[1,2],[1,2],[3],[4,5],[4,5]]
if opt.stage!='gates':base()
if opt.stage!='base':gates()

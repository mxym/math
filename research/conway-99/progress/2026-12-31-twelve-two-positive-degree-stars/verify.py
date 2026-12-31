from pathlib import Path
import base64,hashlib,gzip,json,sys,tempfile,subprocess,collections,importlib.util
import numpy as np
H=Path(__file__).resolve().parent
def load(n,f):
 s=importlib.util.spec_from_file_location(n,f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def audit(M,w):
 if w=='empty':assert M is None;return
 M,b,lo,hi=M;gap,sp=w;assert gap>0 and len(sp)==len(dict(sp))and all(0<=j<len(b)and type(v)is int and v!=0 for j,v in sp);y=dict(sp)
 gross=sum(v*int(b[j])for j,v in sp)
 col=M.tocsc();cap=0
 for j in range(col.shape[1]):
  ab=col.indptr[j:j+2];sc=sum(int(v)*y.get(int(i),0)for i,v in zip(col.indices[ab[0]:ab[1]],col.data[ab[0]:ab[1]]));cap+=max(sc*int(lo[j]),sc*int(hi[j]))
 assert gross-cap==gap
def run(tmp,common,one,atlas,old):
 sys.path.insert(0,str(common));g=load('transfer',common/'transfer.py');sys.modules['transfer']=g;g.atlas=load('atlas',atlas/'atlas.py');pr=list(g.prof(2));core=load('core',common/'verify.py');parents=load('upstream_prices',common/'prices.py').get();src=load('src',one/'verify.py');star=load('stars',H/'stars.py');n,c=(H/'price-hash').read_text().split();s=base64.b64decode(b''.join((H/f'p{i:02d}.b64').read_bytes().strip()for i in range(int(n))),validate=True);assert hashlib.sha256(s).hexdigest()==c;bank=json.loads(gzip.decompress(s));build=core.buildexe
 build(tmp,old,'extstage','65de63368c63bbde9f8e38936f9222c1dc93384e402f9ae232dbed22a24d0a84');build(tmp,old,'third','f6afcc4edb2b989ae9812d7b345cf1652c1fde2cef23f93aeaeeed839525f5a7');core.proc(['c++','-std=c++17','-O3',H/'filter.cc','-o',tmp/'filter'])
 K=[];killed=set();Ps=collections.defaultdict(list);B={int(j):[k for k,y in enumerate(v)if y is None]for j,(s,v)in parents.items()if s=='open'};assert len(B)==36 and sum(map(len,B.values()))==123
 for j,arg in enumerate(src.gen(2)):
  if not B or j>max(B):break
  if j not in B:continue
  d=src.board(*arg);F=np.array(list(d));ns=np.array(list(d.values()));G=(F.T*ns)@F;tail=' '.join(map(str,[*G.flat,*(v for n,f in zip(ns,F)for v in(n,*f))]));ext=core.proc([tmp/'extstage'],input=f'{len(ns)} 8 '+tail+'\n',text=True,capture_output=True).stdout.strip();r=core.proc([tmp/'third'],input=f'{len(ns)} '+tail+'\n',text=True,capture_output=True).stdout.split();assert r[0]=='LIVE';mm=core.both(ext,r[-1])
  for ip in B[j]:
   e,u,a,k=pr[ip]
   for ta in range(4):
    tb=u+a//2-ta
    if not 0<=tb<=3 or(u and min(ta,tb)==0):continue
    ky='_'.join(map(str,(j,ip,ta,tb)));K.append(ky)
    if ky not in bank:Ps[j].append((ip,ta,tb));continue
    row=star.packet(j,F,ns,mm,ip,[ta,tb],pr);inp=' '.join(map(str,row))+'\n';ans=core.proc([tmp/'filter'],input=inp,text=True,capture_output=True).stdout.split();assert tuple(map(int,ans[:4]))==(j,ip,ta,tb)and len(ans)==9 and set(ans[-1])<=set('01');data=star.prep(row);assert len(ans[-1])==len(data[-1]);model=star.model(data,None if ky in ['10186_2_0_1', '10186_3_1_2', '10186_4_1_1', '19562_2_0_1', '19562_4_1_1', '19674_3_1_2', '19674_3_2_1', '37018_2_0_1', '37018_2_1_0', '37018_4_1_1', '43818_1_1_1', '43818_3_2_1', '43912_1_1_1', '43912_3_2_1'] else np.array(list(ans[-1]),int));audit(model,bank[ky]);killed.add(ky)
 assert set(K)>=killed==set(bank) and len(K)==236
 dead=sorted(set(B)-set(Ps));assert dead==[1327,1336,1445,10186,19466,19578,37018] and len(Ps)==29 and sum(len({p[0]for p in l})for l in Ps.values())==101
 print('END 36 -> 29 unreduced ->29 square-dihedral; 123 ->101 profiles; 236 ->',len(K)-len(killed),'ordered heights. Strict prices',sum(isinstance(y,list)for y in bank.values()),'empty masks',sum(y=='empty'for y in bank.values()),'minimum',min(y[0]for y in bank.values()if isinstance(y,list)),'removed',dead,flush=True)
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as t:run(Path(t),*map(lambda p:Path(p).resolve(),sys.argv[1:5]))

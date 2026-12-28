"""Standard-library replay of the actual dark-neighborhood atom moments, on regenerated integer columns only."""
import runpy,itertools,json,base64,hashlib,lzma,os,sys,argparse,tempfile,subprocess,shutil
from pathlib import Path
from collections import Counter
P=Path(__file__).resolve().parent
def attest(k,h,t,D,F,out,G,e,proof,ef=4):
 l,sz,da,fa,gen=runpy.run_path(str(P/'roles.py'))['rows'](k[0],h,t,D,F,out,G,e,ef)
 # C(v) row labels: atom populations; reciprocity i<j; unordered A²+A for i>=j; twice charged minority edges and twice positive 026 edges; 125 P degree-2 bound.
 tags=[('s',i)for i in range(l)]+[('r',i,j)for i,j in itertools.combinations(range(l),2)]+[('m',i,j)for i in range(l)for j in range(i+1)]+[('E',),('F',),('b',)]
 req=sz+[0]*(l*(l-1)//2)+[2*sz[i]*sz[j]+12*int(i==j)*sz[i]for i in range(l)for j in range(i+1)]+[2*e,2*ef,1+int(e>0)]
 nc,p=proof;gap,sparse=p;assert len(tags)==len(req)and len({j for j,v in sparse})==len(sparse);w=[0]*len(tags)
 for j,v in sparse:assert type(j)is type(v)is int and 0<=j<len(w)and v!=0;w[j]=v
 assert w[-1]>=0 and -sum(a*b for a,b in zip(w,req))==gap>0
 z=dict(zip(tags,w));f1=z['F',];e1=z['E',];b1=z['b',];s1=[z['s',i]for i in range(l)];rq=[[0]*l for _ in range(l)];mq=[[0]*l for _ in range(l)]
 for i,j in itertools.combinations(range(l),2):rq[i][j]=z['r',i,j];rq[j][i]=-rq[i][j]
 for i in range(l):
  for j in range(i+1):mq[i][j]=z['m',i,j]
 count=0;small=None
 for a,row,(dp,dn,fp,fn)in gen():
  ci=s1[a]+(dn*e1 if da[a]<0 else b1 if da[a]>0 and dp==2 else 0)+(fp*f1 if fa[a]>0 else 0);ls=list(row.items());assert sum(v for k,v in ls)==14
  for i,v in ls:
   ci+=v*(rq[a][i]+(mq[a][i]if i<=a else 0)+sum(mq[i][j]*u for j,u in ls if j<=i))
  assert ci>=0,(k,e,gap,ci);count+=1
 assert count==nc,(k,count,nc)
 return count,gap
class Exterior:
 def __init__(self,exe,ops):
  self.p=subprocess.Popen([str(exe)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
  for i,tt in enumerate(ops):
   for j,ms in enumerate(tt):print('C',i,j,len(ms),*ms,file=self.p.stdin)
 def get(self,tb):
  k,h,t,d,f,*_=tb;n=len(h);print('H',k[0],n,*t,*d,*f,*h,file=self.p.stdin,flush=True);return [tuple(map(int,v.split(',')))for v in self.p.stdout.readline().split()]
def native16(G):
 for cid,(h,t,ff,opts)in enumerate(zip(G['H0'],G['Bs'],G['fs'],G['opts'])):
  d=[];f=[];Z=G['Z']
  for i in range(16):
   ds=(3 if i==0 else -(h[i]&1))-(3 if i==1 else -(h[i]>>1&1));dx=3 if i==2 else -(h[i]>>2&1);d.append((ds-Z[t[i]])//2-ff[i]-dx);f.append((ds+Z[t[i]])//2-ff[i])
  out=[]
  for k,L in enumerate(opts):
   if k<2:continue
   for m in L:
    ds=-int(m&1)+int(m>>1&1);dd=(ds-Z[k])//2+int(m>>2&1);fc=(ds+Z[k])//2
    if abs(dd)<=1 and abs(fc)<=1:out.append((m,k,dd,fc))
  yield ((cid,),h,t,d,f),out
def main():
 a=argparse.ArgumentParser();a.add_argument('--cores',type=Path,default=P.parent/'2026-12-28-single121-one-dark-125-receipt-cap'/'cores.py');a.add_argument('--native',type=Path,default=P.parent/'2026-12-28-single121-occupied-dark-026-125-invoice'/'native.py');a.add_argument('--books',type=Path,default=P);a.add_argument('--only-prefix',action='store_true');z=a.parse_args();native=z.native.resolve();cores=z.cores.resolve();B=z.books.resolve()
 manifest=json.loads((B/'manifest.json').read_text());compr=b''.join(base64.b64decode((B/file).read_text())for file in manifest['shards']);data=lzma.decompress(compr);assert hashlib.sha256(data).hexdigest()==manifest['sha'];vals=runpy.run_path(str(P/'unpack.py'))['read'](data);prices={tuple(k):(n,pr)for k,n,pr in vals};assert len(prices)==len(vals);used=set();openkeys=set();col=Counter();ng=Counter();gaps=[]
 with tempfile.TemporaryDirectory()as td:
  work=Path(td);facts=runpy.run_path(str(cores))['generate'](native,work/'which.hpp');(work/'facts.json').write_text(json.dumps(facts));shutil.copyfile(P/'classify19.py',work/'classify19.py');os.chdir(work)
  G=runpy.run_path(str(work/'classify19.py'));G2=runpy.run_path(str(P/'classify23.py'));subprocess.run([os.environ.get('CXX','g++'),'-std=c++17','-O3',str(P/'outside.cpp'),'-o',str(work/'outside')],check=True);ex=Exterior(work/'outside',G['opts'])
  def go(tb,ed,out=None):
   k,h,t,d,f,*_=tb;key=(len(h),ed,*k)
   if key not in prices:return False
   assert key not in used;used.add(key)
   if out is None:out=ex.get(tb)
   v,g=attest(k,h,t,d,f,out,G,ed,prices[key]);ng[len(h)]+=1;col[len(h)]+=v;gaps.append(g);return True
  need16=set()
  for tb,oo in native16(G):
   for e in range(2):
    k,h,t,d,f=tb;dq=sum((h[1]>>i&1)for i,v in enumerate(d)if v<0);assert dq in(0,1)
    if not e or not dq:
     register=(16,e,k[0],2);assert register in prices and register not in used;used.add(register)
     n0,g=attest(k,h,t,d,f,oo,G,e,prices[register],2);ng['extra e26=2']+=1;col['extra e26=2']+=n0;gaps.append(g)
    if not go(tb,e,oo):need16.add((tb[0][0],e))
  total=Counter();for19=[];for23=[]
  for tb in G['tabs']():
   k,e=tb[0],tb[-1];total['19raw']+=1
   if e==2:total['known2']+=1;continue
   if (k[0],e)not in need16:total['16pre']+=1;continue
   if not go(tb,e):for19.append(tb)
  print('19raw/categories',dict(total),'verified n16,19',dict(ng),'remaining19',len(for19),flush=True)
  for tb in for19:
   for tt in G2['ext'](tb):
    total['23raw']+=1
    if not go(tt,tt[-1]):openkeys.add(tt[0])
  print('signed rows checked',dict(col),'per stage prices',dict(ng),'minimum gap',min(gaps),'unclosed literal 23-keys',len(openkeys),'total',dict(total))
  if z.only_prefix:print('PARTIAL ONLY');return
  assert used==set(prices) and total=={'19raw':427,'16pre':155,'known2':90,'23raw':474} and ng=={16:12,19:175,23:474,'extra e26=2':12} and not openkeys
  print('PASS: no one-dark product-one through at four-edge 026. If its shore-edge count is two then the charged 125 has exactly one minority edge incident to q.')
if __name__=='__main__':main()

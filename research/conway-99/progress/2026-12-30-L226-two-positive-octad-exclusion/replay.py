from pathlib import Path
import sys,subprocess,os,contextlib,hashlib,tempfile,concurrent.futures
D=Path(__file__).resolve().parent
default=D.parent/'2026-12-30-L226-three-positive-octad-exclusion'
B=Path(os.environ.get('OCTAD_BASE',str(default))).resolve()
for l in (D/'source.sha256').read_text().splitlines():
 h,f=l.split();assert hashlib.sha256((B/f).read_bytes()).hexdigest()==h,(B,f)
sys.path.insert(0,str(B));import prune
def main():
 jobs=int(sys.argv[1])if len(sys.argv)>1 else 1
 part=list(map(int,sys.argv[2:]))if len(sys.argv)>2 else list(range(32))
 assert 1<=jobs<=32 and part and len(set(part))==len(part) and min(part)>=0 and max(part)<32
 with tempfile.TemporaryDirectory()as w:
  t=Path(w)
  def call(cmd,inp=None,out=None,err=None,env=None):
   with contextlib.ExitStack()as s:
    ff=lambda n,m:s.enter_context((t/n).open(m))if n else None
    subprocess.run(cmd,cwd=t,stdin=ff(inp,'rb'),stdout=ff(out,'wb'),stderr=ff(err,'wb'),env=env,check=True)
  (t/'indices').write_text(' '.join(map(str,prune.prune()[2])))
  call([sys.executable,'-B',str(B/'orient.py')],'indices','oriented')
  assert len((t/'oriented').read_text().splitlines())==438
  call([sys.executable,'-IB',str(B/'parents.py')],out='shapes');call([sys.executable,'-IB',str(B/'symmetry.py')],out='autos')
  assert len((t/'shapes').read_text().splitlines())==59
  for x in ('frames','base','plus','one','last'):
   call([os.environ.get('CXX','g++'),'-O3','-std=c++17',str((B if x=='frames' else D)/(x+'.cpp')),'-o',str(t/x)])
  call(['./frames'],'shapes','boards','parents.log')
  raw=(t/'boards').read_bytes();assert len(raw.splitlines())==54700;print('parents 59 / boards 54700 / profiles 438',hashlib.sha256(raw).hexdigest(),flush=True)
  def run(r):
   env={k:v for k,v in os.environ.items()if k not in ('N8','ROWMOD','ROWRES','D8','O8F','BUDGET8','TRACK8','KEEPP','NS','STOP','CASES')};env.update(O8F='oriented',ROWMOD='32',ROWRES=str(r),BUDGET8='100000000',TRACK8='1')
   names=['base','plus','one','last'];ct=[];op=[];prevcount=0
   for j,x in enumerate(names):
    out=x+str(r)+'.out'
    if j:env.update(CASES=names[j-1]+str(r)+'.out')
    if j==1:env.update(KEEPP='1')
    if j==3:env.update(NS='1',STOP='0',D8='2')
    call(['./'+x],'boards',out,x+str(r)+'.err',env)
    ll=[l.split()for l in (t/out).read_text().splitlines()]
    get=lambda k:next(v for v in ll if v[0]==k)
    a=get('END');dfs=get('DFS');assert dfs[-2:]==['TIME','0'] and int(a[1])==54700
    assert all(v[0]!='OPEN'for v in ll)
    if j:assert all(int(v)==0 for v in a[5:14]) and a[16:18]==['live','0']
    mark=('CASE','LIVEP','LIVEN','NONE')[j]
    v=[tuple(row[1:])for row in ll if row[0]==mark];assert len(set(v))==len(v)
    if j==0:assert int(get('EXACT')[3])==len(v)
    if j==1:assert int(get('TAILROOT')[1])==prevcount and int(get('PART')[3])==len(v)
    if j==2:assert int(get('NAMEDP')[1])==prevcount and int(get('PART')[3])==len(v)
    if j==3:assert int(get('NAMEDP')[1])==prevcount
    prevcount=len(v);ct.append(len(v))
    if j==0:op.extend((int(get('BASE')[1]),int(get('BASE')[5]),int(get('EXACT')[1]),int(get('EXACT')[5])))
    else:op.extend((int(get('PART')[1]),int(get('PART')[5])))
    if j==3:op.extend((int(a[15]),int(a[19]),int(dfs[1])))
   print('shard',r,'case/plus/one/end',*ct,'unresolved 0 timeout 0',flush=True)
   return ct+op
  with concurrent.futures.ThreadPoolExecutor(max_workers=jobs)as ex:result=list(ex.map(run,part))
  vals=[sum(c)for c in zip(*result)];print('TOTAL',*vals,'shards',len(part),'unresolved 0')
  if len(part)==32:assert vals==[1474,4019,1906,0,74079,354903187,7605,42287318,59887,307828994,32404,283970956,32850,337802316,0,0,4257]
if __name__=='__main__':main()

from pathlib import Path as P
import sys,itertools,subprocess,os,json,base64,gzip,hashlib,tempfile,collections
import numpy as np
D=P(__file__).resolve().parent;sys.path.insert(0,str(D));import general
def go(tmp,three,pole,chart,opp,core,seven,pp):
 sys.path.insert(0,str(three));import sources,columns,rows
 sources.IDS=tuple(sorted(expected))
 sources.make(tmp,pole,chart,opp,core,seven,pp)
 import cores
 for i in sources.IDS:general.write(tmp,i,rows.prepare(i,cores),rows.deck)
 for name,p in [('enum',D/'enumerate.cc'),('signs',three/'signs.cc'),('outside',three/'outside.cc')]:
  subprocess.run(['g++','-std=c++17','-O3','-march=native','-I',str(three),str(p),'-lgmpxx','-lgmp','-o',str(tmp/name)],check=True)
 os.chdir(tmp)
 for i in sources.IDS:
  digest,size,count=(D/f'prices-{i}.sha256').read_text().split();bin=base64.b64decode(''.join((D/f'prices-{i}-{j:02}.b64').read_text().strip()for j in range(int(count))),validate=True);assert len(bin)==int(size)and hashlib.sha256(bin).hexdigest()==digest;prices=json.loads(gzip.decompress(bin))
  cl=f'e2class-{i}.in';total=collections.Counter();gapmin=None
  for e,(n0,n1)in zip((4,5,6),expected[i]):
   a=subprocess.run(['./enum',f'general-o-{i}.in',f'uk-{i}.in',cl,str(e)],capture_output=True,check=True)
   assert len(a.stdout.splitlines())==n0 and b'budget 0 ' in a.stderr.splitlines()[-1]
   b=subprocess.run(['./signs',cl],input=a.stdout,capture_output=True,check=True).stdout;s=b.splitlines();assert len(s)==n1
   c=subprocess.run(['./outside',cl,str(e)],input=b,check=True,stdout=subprocess.PIPE).stdout.splitlines();l=iter(c);st=collections.Counter()
   for j,board in enumerate(s):
    tag,idx,size=next(l).split();assert int(idx)==j+1 and tag in(b'CUT',b'LIVE');st[tag.decode()]+=1
    if tag==b'CUT':continue
    n=int(size);pts=np.array([list(map(int,next(l).split()))for v in range(n)]);g=np.fromstring(board.decode(),sep=' ',dtype=int);A,b,h=columns.matrix(i,g,pts,e);y=np.zeros(len(b),dtype=np.int64)
    for k,v in prices[str(e)][str(j)]:assert 0<=k<len(y)and abs(v)<10**7;y[k]=v
    assert len(b)<2000 and len(h)<50000
    delta=sum(int(x)*int(a)for x,a in zip(b,y))-sum(max(0,int(x))*int(a)for x,a in zip(y@A,h));assert delta>0,(i,e,j);gapmin=min(delta,gapmin)if gapmin is not None else delta
    st['terms']+=int(np.count_nonzero(y));st['columns']+=len(h)
   assert next(l,None)is None;total+=st;print('physical 26-site cases',i,e,n0,n1,dict(st),flush=True)
  exact={2675:(584,700,323271,1751299,1),2693:(721,946,384316,2606656,1)}
  assert (total['CUT'],total['LIVE'],total['terms'],total['columns'],gapmin)==exact[i]
  print('EXCLUDED',i,dict(total),'min',gapmin,flush=True)
if __name__=='__main__':
 expected={2675:((236,52),(3240,952),(871,280)),2693:((963,217),(4821,975),(1818,475))}
 which=os.environ.get('CONWAY12_SELECT','all');assert which in ('all','2675','2693')
 if which!='all':expected={int(which):expected[int(which)]}
 assert len(sys.argv)in(7,8);args=[P(z).resolve()for z in sys.argv[1:]]
 if len(args)==6:args.append(None)
 with tempfile.TemporaryDirectory() as t:go(P(t),*args)

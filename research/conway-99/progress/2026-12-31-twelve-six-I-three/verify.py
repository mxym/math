from pathlib import Path
from collections import Counter
import os,subprocess,sys,tempfile,json,hashlib,base64,gzip
import numpy as np
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE))
import sources,columns
def go(tmp,dirs,pp):
 for name in ['enumerate','outside','signs']:
  subprocess.run(['g++','-O3','-std=c++17','-march=native',str(HERE/(name+'.cc')),'-lgmpxx','-lgmp','-o',str(tmp/name)],check=True)
 sources.make(tmp,*dirs,pp)
 tag,ident,pieces=(HERE/'prices.sha256').read_text().split();B=base64.b64decode(''.join((HERE/('prices-%02d.b64'%k)).read_text().strip()for k in range(int(pieces))),validate=True);assert len(B)==int(ident) and hashlib.sha256(B).hexdigest()==tag;pro=json.loads(gzip.decompress(B))
 os.chdir(tmp);total=Counter();mingap=None
 for i,(nc,ns)in zip(sources.IDS,[(1978,715),(0,0),(0,0),(0,0),(0,0),(0,0),(172,20),(45,4),(45,4),(4,0),(8,1)]):
  src=f'e2class-{i}.in'
  cmd=['./enumerate',f'word-{i}',f'uk-{i}.in',src,'3']
  p=subprocess.run(cmd,check=True,capture_output=True,text=True);assert 'budget 0 ' in p.stderr.splitlines()[-1]
  assert len(p.stdout.splitlines())==nc,(i,'graph',len(p.stdout.splitlines()),nc)
  q=subprocess.run(['./signs',src],input=p.stdout,check=True,capture_output=True,text=True);s=q.stdout.splitlines();assert len(s)==ns,(i,'signs',len(s),ns)
  p=subprocess.run(['./outside',src,'3'],input=q.stdout,check=True,capture_output=True,text=True);lines=iter(p.stdout.splitlines())
  ct=Counter()
  for j,board in enumerate(s):
   tag,num,n=next(lines).split();assert int(num)==j+1 and tag in ('CUT','LIVE');ct[tag]+=1;n=int(n)
   if tag=='CUT':continue
   pts=np.array([list(map(int,next(lines).split()))for x in range(n)]);G=np.fromstring(board,sep=' ',dtype=int)
   A,b,h=columns.matrix(i,G,pts,3);row=pro.get(str(i),{}).get(str(j));assert row is not None,(i,j,'price missing')
   yy=np.zeros(len(b),np.int64)
   for t,v in row:assert 0<=t<len(b) and abs(v)<10**7;yy[t]=v
   assert len(b)<2000 and len(h)<50000
   # These values are deliberately computed as Python integers at the final contraction.
   T=yy@A;gap=sum(int(x)*int(v)for x,v in zip(yy,b))-sum(max(0,int(x))*int(v)for x,v in zip(T,h))
   assert gap>0,(i,j,gap);mingap=gap if mingap is None else min(mingap,gap);ct['prices']+=1;ct['columns']+=len(h);ct['terms']+=len(row)
  assert next(lines,None)is None;print('exact',i,nc,ns,dict(ct),flush=True);total+=ct
 assert (total['CUT'],total['LIVE'],total['prices'],total['columns'],total['terms'],mingap)==(499,245,245,744786,147011,1)
 print('PASS e(I)=3 excluded for all 11 physical parents:',dict(total),'minimum gap',mingap,flush=True)
if __name__=='__main__':
 assert 6<=len(sys.argv)<=7
 dirs=[Path(p).resolve() for p in sys.argv[1:6]];p=Path(sys.argv[6]).resolve()if len(sys.argv)>6 else None
 with tempfile.TemporaryDirectory() as t:go(Path(t),dirs,p)
